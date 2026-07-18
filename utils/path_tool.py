'''
@ 创建人员：小徐
@ 创建时间：2026/7/4
'''

"""
为整个工程提供统一的绝对路径
"""
import os
def get_project_root() -> str:
    """
    获取工程所在的根目录
    :return: 字符串根目录
    """
    # 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    """
    __file__ 是 Python 的内置魔术变量，代表当前脚本文件的路径,运行这个文件时，__file__ 就等于这个文件的路径字符串
    os      python的操作系统模块
    os.path 路径操作子模块
    os.path.abspath() 是一个通用的路径转换函数，它的作用是：将任意路径（相对路径或绝对路径）转换为绝对路径。
    os.path.abspath(path)       将任意路径转换为绝对路径（通用功能）
    os.path.abspath(__file__)   获取当前文件的绝对路径（特定用法）
    """
    # 获取工程的根目录，先获取文件所在的文件夹绝对路径
    current_dir = os.path.dirname(current_file) # dirname() 从一个完整文件路径中，去掉文件名，只保留目录路径
    # 获取工程根目录
    project_root = os.path.dirname(current_dir)

    return project_root

def get_abs_path(relative_path: str) -> str:
    """
    传递相对路径，得到绝对路径
    :param relative_path: 相对路径
    :return: 绝对路径
    """
    project_root = get_project_root()
    return os.path.join(project_root, relative_path)
"""
project_root = "D:\AI kaifa\P5Agent项目"
relative_path = "data/config.txt"
project_root = "D:\AI kaifa\P5Agent项目"
relative_path = "data/config.txt"
"""
if __name__ == '__main__':
    print(get_abs_path("config/config.txt"))