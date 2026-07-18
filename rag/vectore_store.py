'''
@ 创建人员：小徐
@ 创建时间：2026/7/5
'''
import os


from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

from utils.config_handler import chroma_conf
from langchain_text_splitters import RecursiveCharacterTextSplitter
from model.factory import embed_model
from utils.file_handler import listdir_with_allowed_type, get_file_md5_hex, txt_loader, pdf_loader
from utils.logger_handler import logger
from utils.path_tool import get_abs_path



class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(   # 创建向量数据库实例
            collection_name=chroma_conf["collection_name"],
            embedding_function=embed_model,
            persist_directory=chroma_conf["persist_directory"],
        )

        self.splitter = RecursiveCharacterTextSplitter(  # 创建一个文本分割器实例
            chunk_size=chroma_conf["chunk_size"],
            chunk_overlap=chroma_conf["chunk_overlap"],
            separators=chroma_conf["separator"],
            length_function=len,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_conf["k"]})  # 封装和简化了similarity_search()方法的调用

    def load_document(self):
        """
        从数据文件夹内读取数据文件，转为向量存入向量库
        要计算文件的MD5做去重
        :return: None
        """

        def check_md5_hex(md5_for_check: str):
            if not os.path.exists(get_abs_path(chroma_conf["md5_hex_store"])):
                # 创建文件
                open(get_abs_path(chroma_conf["md5_hex_store"]), "w", encoding="utf-8").close()
                return False  # md5 没处理过

            with open(get_abs_path(chroma_conf["md5_hex_store"]), "r", encoding="utf-8") as f:
                for line in f.readlines():  # 把整个文件的按行读出来，并遍历所有行
                    line = line.strip()     # 去掉每行首尾的空白字符（包括换行符 \n）
                    if line == md5_for_check: # 有行和这个传入的字符串相等就代表处理过
                        return True  # md5 处理过

            return False  # md5 没处理过

        def save_md5_hex(md5_for_check: str):
            with open(get_abs_path(chroma_conf["md5_hex_store"]), "a", encoding="utf-8") as f: # a为最佳模式
                f.write(md5_for_check + "\n")

        def get_file_documents(read_path: str): # 根据文件后缀名，调用对应的加载器来读取文件内容，并返回文档对象列表。
            if read_path.endswith("txt"):
                return txt_loader(read_path)

            if read_path.endswith("pdf"):
                return pdf_loader(read_path)

            return []

        allowed_files_path: list[str] = listdir_with_allowed_type(  # 获取指定目录下所有符合允许文件类型的文件路径列表
            get_abs_path(chroma_conf["data_path"]),
            tuple(chroma_conf["allow_knowledge_file_type"]),  # 将列表转为元组
        )

        for path in allowed_files_path:      # 将所有文件的路径逐个遍历
            # 获取文件的MD5
            md5_hex = get_file_md5_hex(path) # 调用函数计算每个路径文件的md5

            if check_md5_hex(md5_hex):
                logger.info(f"[加载知识库]{path}内容已经存在知识库内，跳过")
                continue

            try:
                documents: list[Document] = get_file_documents(path) # 没有处理过的文件依据类型调用不同的处理器

                if not documents: # document里可能没内容没读到
                    logger.warning(f"[加载知识库]{path}内没有有效文本内容，跳过")
                    continue

                split_document: list[Document] = self.splitter.split_documents(documents)

                if not split_document:
                    # 上面已经判断document是否为空了，只要不为空就肯定切分导内容呀，但是如果document里的内容是图片，
                    # 上面的document是不为空的但是这个切分是空的，文档对象存在但实际没有可切分的文本内容
                    logger.warning(f"[加载知识库]{path}分片后没有有效文本内容，跳过")
                    continue

                # 将内容存入向量库
                self.vector_store.add_documents(split_document)

                # 记录这个已经处理好的文件的md5，避免下次重复加载
                save_md5_hex(md5_hex)

                logger.info(f"[加载知识库]{path}内容加载成功")
            except Exception as e:
                # exc_info=True会记录详细的报错堆栈，如果为False仅记录报错信息本身
                logger.error(f"[加载知识库]{path}加载失败：{str(e)}", exc_info=True)
                continue

if __name__ == '__main__':
    vs = VectorStoreService()
    vs.load_document()
    retriever = vs.get_retriever()
    res = retriever.invoke("迷路")
    for r in res:
        print(r.page_content)
        print("."*20)