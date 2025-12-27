import os
import asyncio
import json
from dotenv import load_dotenv
from backend.langgraph.graph import agent
from langchain.messages import HumanMessage
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from langgraph.types import Command

# 获取项目根目录的绝对路径
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
env_path = os.path.join(project_root, '.env')
load_dotenv(env_path)
thread_id = os.environ.get("THREAD_ID")

router = APIRouter(prefix="/api/chat")

class ChatRequest(BaseModel):
    user_input: str


# 发现必须使用带有中断的工具，才能将ai的“回应+工具调用”中的回应部分及时发送到前端，否则只有等到graph走完一个循环才会返回“回应+工具结果”。具体原因未知，可能源于langgraph特性
@router.post("/message")
async def chat_with_agent(request: ChatRequest):
    async def generate_response():
        config = {"configurable": {"thread_id": thread_id}}
        messages = [HumanMessage(content=request.user_input)]
        for message_chunk, metadata in agent.stream({"messages": messages}, config, stream_mode="messages"):
            # 在控制台打印流式传输信息
            if message_chunk.content:
                print(message_chunk.content, end="|", flush=True)
                yield message_chunk.content
                await asyncio.sleep(0)
        # 获取工具中断（如有），然后直接解除中断
        # 错误，不应该在这里处理工具状态，否则“回应”还是会等到执行完毕才会一并发送。具体原因未知。
        tool_interrupt = agent.get_state(config)
        if tool_interrupt.interrupts:
            interrupt_message = {
                "type" : "interrupt",
                "tool" : "phone_agent" # 暂时只有一个工具
            }
            yield json.dumps(interrupt_message)
    return StreamingResponse(generate_response(), media_type="text/event-stream")


@router.post("/state/interrupt")
async def remove_interrupt():
    async def remove_interrupt_response():
        config = {"configurable":{"thread_id":thread_id}}
        remove_interrupt = Command(
            resume= {
                "choice_action":"approve"
            }
        )
        for message_chunk,metadata in agent.stream(remove_interrupt,config,stream_mode="messages"):
            if message_chunk.content:
                print(message_chunk.content,end="/",flush=True)
                yield message_chunk.content
                await asyncio.sleep(0)
        # 再次检查有无工具中断
        tool_interrupt = agent.get_state(config)
        if tool_interrupt.interrupts:
            interrupt_message = {
                "type" : "interrupt",
                "tool" : "phone_agent"
            }
            yield json.dumps(interrupt_message)
    return StreamingResponse(remove_interrupt_response(),media_type="text/event-stream")