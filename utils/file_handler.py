'''
@ 创建人员：小徐
@ 创建时间：2026/7/5
'''
import os
import hashlib

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

from utils.logger_handler import logger
def get_file_md5_hex(filepath: str):   # 获取需要计算的文本并计算出它的md5值
    if not os.path.isfile(filepath):   # 检查路径是否指向一个文件（而不是文件夹）
        logger.error(f"[md5计算]路径{filepath}不是文件") # 级别为error
        """
        错误日志先经过日志器级别过滤，再分别经过控制台处理器和文件处理器各自的级别过滤，只有同时满足两个条件才会输出到对应位置。
        """
        return

    if not os.path.exists(filepath):
        logger.error(f"[md5计算]文件{filepath}不存在")
        return

    md5_obj = hashlib.md5() # 创建 MD5 计算对象

    chunk_size = 4096  # 设置每次读取文件的大小为 4096 字节（4KB），避免一次性读取大文件导致内存溢出
    try:
        with open(filepath, "rb") as f:  # "rb"二进制只读模式,必须用二进制模式，因为 MD5 计算的是字节数据，不是文本
            chunk = f.read(chunk_size)   # 读取4kb数据
            while chunk:                 # 只要还有数据
                md5_obj.update(chunk)    # 将读取到的4KB内容存入到md5对象中
                chunk = f.read(chunk_size)
            md5_hex = md5_obj.hexdigest() # 基于之前所有 update()传入的数据，一次性计算出最终的 MD5 哈希值
            return md5_hex
    except Exception as e:
        logger.error(f"计算文件{filepath}的md5失败: {str(e)}")
        return None


def listdir_with_allowed_type(path: str, allowed_types: tuple[str]):  # 遍历指定文件夹，筛选出符合指定后缀名的文件，返回它们的完整路径列表
    files = []

    if not os.path.isdir(path):  # 检查路径是否指向一个文件夹（而不是文件）
        logger.error(f"[listdir_with_allowed_type]{path}不是文件夹")
        return allowed_types

    for f in os.listdir(path): # 列出path目录下的所有文件和文件夹名称，返回一个列表，如 ['a.txt', 'b.pdf', 'c.jpg', 'sub_folder']
        if f.endswith(allowed_types):  # 检查文件名f是否以allowed_types中的任一后缀结尾
            files.append(os.path.join(path, f))  # 把文件夹路径和文件名拼接成一个完整的文件路径
    return tuple(files)                          # 将列表转为元组

def pdf_loader(filepath: str, passwd=None) -> list[Document]: # 加载pdf文档
    return PyPDFLoader(filepath, passwd).load()
    # 创建一个PDF加载器对象，filepath：PDF 文件的路径，passwdPDF密码（如果有）
    # 调用加载器的 load()方法将加载后的PDF文件内容，返回一个 list[Document]（文档对象列表）

def txt_loader(filepath: str) -> list[Document]:               # 加载txt文档
    return TextLoader(filepath,encoding="utf-8").load()

