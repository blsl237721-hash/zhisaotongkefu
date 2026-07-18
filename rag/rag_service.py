'''
@ 创建人员：小徐
@ 创建时间：2026/7/5
'''
import logging

"""
总结服务类：用户提问，搜索参考资料，将提问和参考资料提交给模型，让模型总结回复
"""
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from .vectore_store import VectorStoreService
from model.factory import chat_model
from utils.prompt_loader import load_rag_prompts

def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)
    return prompt
class RagSummarizeService(object):
    def __init__(self):             # 双下划线，特殊方法
        self.vector_store = VectorStoreService()
        self.retriever = self.vector_store.get_retriever()
        self.prompt_text = load_rag_prompts()
        self.prompt_template = PromptTemplate.from_template(self.prompt_text)
        self.model = chat_model
        self.chain = self._init_chain()

    def _init_chain(self):         # 单下划线，私有方法（语法上没有规定，而是人们约定成俗的）
        chain = self.prompt_template | print_prompt | self.model | StrOutputParser()
        return chain

    def retriever_docs(self, query: str) -> list[Document]: # 公有方法
        return self.retriever.invoke(query)                 # 返回的是向量数据库中与 query 最相关的文档片段

    import logging

    def rag_summarize(self, query: str) -> str:
        # 限制本次调用的最大尝试次数
        max_retries = 2
        for attempt in range(max_retries):
            try:
                context_docs = self.retriever_docs(query)

                # 逻辑熔断：如果检索结果为空，直接告诉 Agent 停止，不要重试
                if not context_docs:
                    return "检索提示：在知识库中未找到相关资料。请引导用户咨询其他问题或尝试更简洁的关键词。"

                context = "\n".join([f"【参考资料{i + 1}】：{doc.page_content}" for i, doc in enumerate(context_docs)])

                # 执行查询
                return self.chain.invoke({"input": query, "context": context})
                # 这里调用链self.chain = self._init_chain()，使用了rag_summarize模版

            except Exception as e:
                logging.error(f"第 {attempt + 1} 次检索发生异常: {str(e)}")
                # 如果是最后一次尝试，返回友好提示
                if attempt == max_retries - 1:
                    return "当前网络服务不稳定，检索功能暂时无法响应。请稍后再试。"
                # 继续下一次循环
                continue

    """
    def rag_summarize(self, query: str) -> str:
        context_docs = self.retriever_docs(query) # 去向量库里检索与用户问题最相关的内容，返回的是一个list[Document]
        context = ""
        counter = 0
            for doc in context_docs: # 给每个检索到的文档片段编号，然后拼接成一个完整的上下文字符串
                counter += 1
                context += f"【参考资料{counter}】：参考资料：{doc.page_content} | 参考元数据：{doc.metadata}\n"
            return self.chain.invoke({"input": query,"context": context, # 这里的context是for里拼接的内容}) 


    """
if __name__ == "__main__":
    rag = RagSummarizeService()
    print(rag.rag_summarize("小户型适合哪些扫地机器人"))

"""
用户提问："小户型适合哪些扫地机器人"
    │
    ▼
retriever_docs(query) → 检索向量数据库 → 返回相关文档列表
    │
    ▼
chain.invoke({"input": query, "context": context})
    │
    ▼
将query和context填充到rag_summarize.txt里
    │
    ▼
prompt_template → 填充模板 → 生成完整提示词
    │
    ▼
print_prompt → 用于分割提示词和模型生成的内容
    │
    ▼
chat_model → 大模型生成回答
    │
    ▼
StrOutputParser → 解析为字符串
    │
    ▼
返回最终回答
"""
