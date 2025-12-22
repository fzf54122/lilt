# -*- coding: utf-8 -*-
# @Time    : 2025/12/22 下午3:48
# @Author  : fzf
# @FileName: setup.py
# @Software: PyCharm
from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README-zh.md").read_text(encoding="utf-8")

setup(
    name="rich-utils",
    version="0.1.0",
    packages=find_packages(exclude=["venv", "venv.*"]),
    install_requires=[
        "rich",
        "watchfiles",
    ],
    author="fzf",
    description="A generic APIView base class for FastAPI with Tortoise ORM",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/fzf54122/rich-utils",
    classifiers=[
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
