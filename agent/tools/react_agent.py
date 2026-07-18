'''
@ 创建人员：小徐
@ 创建时间：2026/7/6
'''
from langchain.agents import create_agent
from model.factory import chat_model
from utils.prompt_loader import load_system_prompts
from agent.tools.agent_tools import (rag_summarize, get_weather, get_user_location, get_user_id,
                                     get_current_month, fetch_external_data, fill_context_for_report)
from agent.tools.middleware import monitor_tool, log_before_model, report_prompt_switch
from db.crud import save_message
from db.database import SessionLocal
from dotenv import load_dotenv
load_dotenv()

class ReactAgent:
    def __init__(self,session_id:int):
        self.session_id = session_id  # 绑定当前会话 ID
        self.agent = create_agent(
            model=chat_model,
            system_prompt=load_system_prompts(),
            tools=[rag_summarize, get_weather, get_user_location],
            middleware=[monitor_tool, log_before_model, report_prompt_switch],
        )

    def execute_stream(self, query: str):  # 流式输出
        save_message(self.session_id, "user", query) # 保存用户信息
        input_dict = {
            "messages": [
                {"role": "user", "content": query},
            ]
        }
        full_ai_response = ""

        # 第三个参数context就是上下文runtime中的信息，就是我们做提示词切换的标记，stream_mode="values",每次chunk都包含了到目前为止的所有消息
        for chunk in self.agent.stream(input_dict, stream_mode="values", context={"report": False}):
            latest_message = chunk["messages"][-1]
            if latest_message.content:
                content = latest_message.content.strip()
                full_ai_response += content
                yield latest_message.content.strip() + "\n" # 包含yield关键字，Python就会把这个函数视为生成器函数，调用时返回一个生成器对象，而不是直接执行函数体
        # 在循环结束后，保存完整的 AI 回复
        save_message(self.session_id, "assistant", full_ai_response)

if __name__ == '__main__':
    agent = ReactAgent(session_id=1)

    # 运行一次查询
    for chunk in agent.execute_stream("请问今天天气怎么样？"):
        print(chunk, end="", flush=True)