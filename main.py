# -*- coding: utf-8 -*-
# @Time    : 2025/12/22 下午4:29
# @Author  : fzf
# @FileName: main.py
# @Software: PyCharm
from rich_utils import RichToolbox


if __name__ == "__main__":
    logger = RichToolbox('log')
    logger.handle("Hello, Rich Logger!")