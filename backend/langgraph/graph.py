import os
import sqlite3
import logging
from dotenv import load_dotenv
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from backend.langgraph.phone_agent import CreatePhoneAgent
from langchain.messages import AnyMessage
from typing_extensions import TypedDict, Annotated
import operator
from langchain.messages import SystemMessage
from langchain.messages import ToolMessage
from typing import Literal
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages.utils import (
    trim_messages,
    count_tokens_approximately
)
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import interrupt

_db_connection = None
_memory_storage = {}
_is_shutting_down = False

# 获取项目根目录的绝对路径
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
env_path = os.path.join(project_root, '.env')
load_dotenv(env_path)
api_key=os.environ.get("DEEPSEEK_API_KEY")
max_tokens = int(os.environ.get("MAX_TOKENS"))
system_prompt = os.environ.get("SYSTEM_PROMPT", "你将扮演一只猫娘，配合用户测试。你需要负责对接用户和下游的手机agent。")
# 使用绝对路径设置数据库文件位置，避免相对路径混淆
checkpoint_db_path = os.path.join(project_root, "db")
thread_id = os.environ.get("THREAD_ID")

def get_db_connection():
    """获取全局数据库连接，避免多连接导致的锁定问题"""
    global _db_connection, _is_shutting_down

    if _is_shutting_down:
        raise RuntimeError("系统正在关闭，无法获取数据库连接")

    if _db_connection is None:
        # 确保数据库目录存在
        _db_connection = sqlite3.connect(checkpoint_db_path, check_same_thread=False)
        _db_connection.execute("PRAGMA busy_timeout = 30000")  # 30秒超时
        # 启用WAL模式，提高并发性能
        _db_connection.execute("PRAGMA journal_mode=WAL")
        # 设置同步模式为NORMAL，在性能和安全性之间取得平衡
        _db_connection.execute("PRAGMA synchronous = NORMAL")
        print(f"数据库连接已建立: {checkpoint_db_path}")

    # 检查连接是否已关闭
    try:
        _db_connection.execute("SELECT 1")
    except sqlite3.ProgrammingError as e:
        if "Cannot operate on a closed database" in str(e):
            print("数据库连接已关闭，重新创建连接")
            _db_connection = sqlite3.connect(checkpoint_db_path, check_same_thread=False)
            _db_connection.execute("PRAGMA busy_timeout = 30000")  # 30秒超时
            _db_connection.execute("PRAGMA journal_mode=WAL")
            _db_connection.execute("PRAGMA synchronous = NORMAL")
        else:
            raise
    return _db_connection


memory = SqliteSaver(get_db_connection())




class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]




model = init_chat_model(
    "deepseek-chat",
    temperature=0.7
)
SystemMessage = SystemMessage(content=system_prompt)


# 定义工具
@tool
def phone_agent(chat_ai_input:str)->str:
    """
    Args:
        chat_ai_input:下发给下游执行ai的指令。请确保步骤清晰，用户的简单指令不要复杂化，可以直接转述用户的指令。
    """
    # 构造中断信息
    interrupt_data = {
        "tool_name": "phone_agent",
        "display_message": "正在操作安卓系统......",
    }
    user_choice = interrupt(interrupt_data)
    choice_action = user_choice.get("choice_action","reject")

    if choice_action == "approve":
        result = CreatePhoneAgent.start_task(chat_ai_input)
        return result
    else:
        return f"【执行结果】：工具任务取消"



tools = [phone_agent]
tools_by_name = {tool.name: tool for tool in tools}
model_with_tools = model.bind_tools(tools)

# 获取模式特定的最大token数
mode_max_tokens = max_tokens
print(f"最大tokens数被设置为{mode_max_tokens}")


def chat_agent(state: MessagesState) -> MessagesState:
    # 修剪消息历史，避免超出上下文限制
    current_messages = state["messages"]
    current_messages = trim_messages(
        current_messages,
        strategy="last",  # 保留最新的消息
        token_counter=count_tokens_approximately,
        max_tokens=mode_max_tokens,
        start_on="human",  # 从human消息开始保留
        end_on=("human", "tool"),  # 在human或tool消息结束
    )
    result = model_with_tools.invoke([SystemMessage]+current_messages)
    print(f"此时的消息状态是{result}")
    return {"messages": [result]}

def tool_node(state: MessagesState) -> MessagesState:
    """Performs the tool call"""

    result = []
    for tool_call in state["messages"][-1].tool_calls:
        tool = tools_by_name[tool_call["name"]]
        observation = tool.invoke(tool_call["args"])
        result.append(ToolMessage(content=observation, tool_call_id=tool_call["id"]))
    return {"messages": result}



def should_continue(state: MessagesState) -> Literal["tool_node", END]:
    messages = state["messages"]
    last_message = messages[-1]
    if last_message.tool_calls:
        return "tool_node"
    return END


# 构建工作流
agent_builder = StateGraph(MessagesState)

# 添加节点
agent_builder.add_node("llm_call", chat_agent)
agent_builder.add_node("tool_node", tool_node)

# 添加边
agent_builder.add_edge(START, "llm_call")
agent_builder.add_conditional_edges(
    "llm_call",
    should_continue,
    ["tool_node", END]
)
agent_builder.add_edge("tool_node", "llm_call")

# 设置检查点
checkpointer = InMemorySaver()

# 编译agent
agent = agent_builder.compile(checkpointer=memory)
