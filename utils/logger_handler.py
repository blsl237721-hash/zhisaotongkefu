'''
@ 创建人员：小徐
@ 创建时间：2026/7/4
'''
import logging
from datetime import datetime
from utils.path_tool import get_abs_path
import os

# 日志保存的根目录
LOG_ROOT = get_abs_path("logs")

# 确保日志的目录存在
os.makedirs(LOG_ROOT, exist_ok=True)

# 日志的格式配置 error info debug
DEFAULT_LOG_FORMAT = logging.Formatter( # Python 日志模块中的格式化器
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s' # 定义了每条日志的显示格式
)

def get_logger(    # 构建日志器
    name: str = "agent",        # 获取或创建一个名为agent（默认）的日志器,如果之前已经创建过同名的日志器，则返回已有的那个（单例模式）
    console_level: int = logging.INFO, # 控制台输出的最低日志级别（只显示 INFO 及以上）
    file_level: int = logging.DEBUG,   # 文件记录的最低日志级别（记录 DEBUG 及以上的所有日志）
    log_file = None,                   # 日志文件的路径，如果不传则自动生成，默认路径为 LOG_ROOT 下的 agent_日期.log
) -> logging.Logger:                   # 是返回值类型注解，表示这个函数返回一个日志器对象。它不影响运行，只是让代码更清晰
    logger = logging.getLogger(name)   # 从 Python 的日志系统中获取一个名为 name的日志器
    logger.setLevel(logging.DEBUG)     # 设置这个日志器的最低记录级别为 DEBUG
    """
    file_level = logging.ERROR
    文件处理器只记录 ERROR 及以上级别的日志
    logger.setLevel(logging.DEBUG)
    日志器本身接收 DEBUG 及以上级别的日志
    
    CRITICAL  (50)  ← 最高
    ERROR     (40)
    WARNING   (30)
    INFO      (20)
    DEBUG     (10)  ← 最低（记录所有）
    """

    # 避免重复添加Handler 确保日志器的处理器只被添加一次，避免多次调用函数时重复添加 Handler 导致日志重复输出。
    if logger.handlers:
        return logger

    # 控制台Handler
    console_handler = logging.StreamHandler()  # 创建控制台处理器，将日志输出到标准输出（通常是终端）
    console_handler.setLevel(console_level)    # 设置这个处理器的最低输出级别
    console_handler.setFormatter(DEFAULT_LOG_FORMAT) # 设置日志的显示格式

    logger.addHandler(console_handler)  # 将控制台处理器添加到日志器中

    # 文件Handler
    if not log_file:  # 日志文件的存放路径
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y%m%d')}.log") # 运行时的时间格式是年月日

    file_handler = logging.FileHandler(log_file, encoding='utf-8') # 创建一个文件处理器，指定日志写入的目标文件和编码格式
    file_handler.setLevel(file_level)   # file_level就是文件处理器（FileHandler）处理日志的等级
    file_handler.setFormatter(DEFAULT_LOG_FORMAT) # 设置日志的显示格式

    logger.addHandler(file_handler)  # 将文件处理器添加到日志器中

    return logger

# 快捷获取日志器
logger = get_logger()

if __name__ == '__main__':
    logger.info("信息日志")
    logger.error("错误日志")
    logger.warning("警告日志")
    logger.debug("调试日志")
