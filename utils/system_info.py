"""
Date: 2023-11-13 20:29:19
LastEditors: Night-stars-1 nujj1042633805@gmail.com
LastEditTime: 2024-04-05 22:36:46
"""
import platform
from urllib.request import getproxies
from utils.logger import log


def print_info():
    """打印系统信息"""
    log.info("MIUI-AUTO-TASK v1.7.5")
    log.info('---------- 系统信息 -------------')
    system_info()
def system_info():
    """系统信息"""
    log.info(show_info('操作系统平台', platform.platform()))
    log.info(show_info('操作系统版本', platform.version()))
    log.info(show_info('操作系统名称', platform.system()))
    log.info(show_info('操作系统位元', platform.architecture()))
    log.info(show_info('操作系统类型', platform.machine()))
    log.info(show_info('处理器信息', platform.processor()))
    log.info(show_info('Python 版本', str(platform.python_version()) + ' ' + str(platform.python_build())))
    if getproxies():
        log.info(show_info('系统代理', getproxies()))


def show_info(tip: str, info: str):
    """格式化输出"""
    return f"{tip}: {info}"
