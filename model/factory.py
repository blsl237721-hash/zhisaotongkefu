'''
@ 创建人员：小徐
@ 创建时间：2026/7/5
'''
from abc import ABC, abstractmethod
from typing import Optional
from langchain_core.embeddings import Embeddings
from langchain_community.chat_models.tongyi import BaseChatModel
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.chat_models.tongyi import ChatTongyi
from utils.config_handler import rag_conf
import os
from dotenv import load_dotenv
# 加载 .env 文件（每个需要用到的文件都得执行这一行）
load_dotenv()
"""
有时调用模型比较多，就会使用模型工厂，用于统一创建不同类型的 AI 模型对象。
"""
class BaseModelFactory(ABC):
    @abstractmethod         # 实现了一个工厂模式（Factory Pattern），用于统一创建不同类型的 AI 模型对象。
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        # 表示返回值要么是 None,要么是 Embeddings类型，要么是BaseChatModel类型 我们只会用到这两种模型
        pass


class ChatModelFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        return ChatTongyi(model=rag_conf["chat_model_name"],enable_thinking=False,verbose=True,api_key=os.getenv("DASHSCOPE_API_KEY"))


class EmbeddingsFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        return DashScopeEmbeddings(model=rag_conf["embedding_model_name"],dashscope_api_key = os.getenv("DASHSCOPE_API_KEY"))

chat_model = ChatModelFactory().generator()
embed_model = EmbeddingsFactory().generator()