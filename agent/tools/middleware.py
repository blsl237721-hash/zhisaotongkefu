'''
@ 创建人员：小徐
@ 创建时间：2026/7/6
'''
from typing import Callable

from langchain.agents import AgentState
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt, ModelRequest
from langchain.tools.tool_node import ToolCallRequest
from langchain_core.messages import ToolMessage
from langgraph.runtime import Runtime
from langgraph.types import Command
from utils.logger_handler import logger
from utils.prompt_loader import load_report_prompts, load_system_prompts


@wrap_tool_call     # # 装饰器，标记此函数用于监控工具调用
def monitor_tool(
    # 请求的数据封装
    request: ToolCallRequest,  # ToolCallRequest封装了Agent想调用哪个工具、传什么参数
    # 执行的函数本身
    handler: Callable[[ToolCallRequest], ToolMessage | Command], # handler这个参数，必须是一个函数，这个函数接收一个ToolCallRequest对象，返回一个ToolMessage或者Command对象
) -> ToolMessage | Command:          # 工具执行的监控
    logger.info(f"[tool monitor]执行工具: {request.tool_call['name']}") # request.tool_call是一个字典从这个字典里取出工具的名字
    logger.info(f"[tool monitor]传入参数: {request.tool_call['args']}") # 往执行的那个函数里传的什么参数打印出来

    try:
        result = handler(request)
        logger.info(f"[tool monitor]工具{request.tool_call['name']}调用成功")
        if request.tool_call['name'] == "fill_context_for_report":
            request.runtime.context["report"] = True      # 一旦fill_context_for_report工具被成功调用，就在运行时上下文中标记report =True
        return result
    except Exception as e:
        logger.error(f"工具{request.tool_call['name']}调用失败，原因: {str(e)}")
        raise e

@before_model
def log_before_model(
    state: AgentState,           # 整个Agent智能体中的状态记录
    runtime: Runtime,            # 记录了整个执行过程中的上下文信息
):
    # 在模型执行前输出日志
    logger.info(f"[log_before_model]即将调用模型，带有{len(state['messages'])}条消息。")

    logger.debug(f"[log_before_model]{type(state['messages'][-1]).__name__} | {state['messages'][-1].content.strip()}")

    return None

@dynamic_prompt                      # @dynamic_prompt 装饰器的作用是告诉框架：每次要调用模型之前，先执行这个函数
def report_prompt_switch(request: ModelRequest):   # ModelRequest：封装了状态、运行时上下文等
    is_report = request.runtime.context.get("report", False)
    if is_report:                     # 是报告生成场景，返回报告生成提示词内容
        return load_report_prompts()

    return load_system_prompts()