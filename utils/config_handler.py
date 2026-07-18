'''
@ 创建人员：小徐
@ 创建时间：2026/7/4
'''

"""
yaml文件里面的内容是key: value格式的,YAML 语法规定：冒号后面必须跟一个空格，否则解析器无法正确识别键值对。
k: v
本文件就是写几个函数读取yaml里的内容并转为python的字典
"""

import yaml
from utils.path_tool import get_abs_path


# 调用时不传参自动使用get_abs_path("config/rag.yml"作为路径
def load_rag_config(config_path: str=get_abs_path("config/rag.yml"), encoding: str="utf-8"):
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)
        # 将YAML文件内容解析成Python数据结构，Loader=yaml.FullLoader: 指定使用完整的YAML解析器
        # load()的输入分别是文件对象和YAML解析器，返回值是Python数据结构。


def load_chroma_config(config_path: str=get_abs_path("config/chroma.yml"), encoding: str="utf-8"):
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


def load_prompts_config(config_path: str=get_abs_path("config/prompts.yml"), encoding: str="utf-8"):
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


def load_agent_config(config_path: str=get_abs_path("config/agent.yml"), encoding: str="utf-8"):
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

rag_conf = load_rag_config()
chroma_conf = load_chroma_config()
prompts_conf = load_prompts_config()
agent_conf = load_agent_config()

if __name__ == "__main__":
    print(rag_conf["chat_model_name"])
