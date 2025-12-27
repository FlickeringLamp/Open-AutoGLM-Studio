import os
from dotenv import load_dotenv
from backend.autoglm.phone_agent.agent import PhoneAgent
from backend.autoglm.phone_agent.agent import AgentConfig
from backend.autoglm.phone_agent.config.i18n import get_messages
from backend.autoglm.phone_agent.model.client import ModelConfig

load_dotenv()
api_key=os.environ.get("GLM_API_KEY")
print(api_key)

class CreatePhoneAgent(PhoneAgent):
    def __init__(self):
        PhoneAgent.__init__(self)

    @staticmethod
    def start_task(user_input):
        model_config = ModelConfig(
            base_url="https://open.bigmodel.cn/api/paas/v4",
            api_key=api_key,
            model_name="autoglm-phone",
            temperature=0.1,
        )
        agent_config = AgentConfig(
            max_steps=50,
            verbose=True,
            lang="cn",
        )

        agent = PhoneAgent(
            model_config=model_config,
            agent_config=agent_config,
        )

        result = agent.run(user_input)
        print(result)
        return result

def main():
    while True:
        user_input = input("请输入指令: ")
        CreatePhoneAgent.start_task(user_input)


if __name__ == "__main__":
    main()
