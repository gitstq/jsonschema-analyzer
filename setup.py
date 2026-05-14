#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JSON Schema Analyzer - Setup Script
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="jsonschema-analyzer",
    version="1.0.0",
    author="AI Developer",
    author_email="dev@example.com",
    description="轻量级JSON数据结构分析器 - 生成统计摘要和JSON Schema",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/jsonschema-analyzer",
    py_modules=["jsonschema_analyzer"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "jsonschema-analyzer=jsonschema_analyzer:main",
            "jsa=jsonschema_analyzer:main",
        ],
    },
    keywords="json schema analyzer cli tool data structure",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/jsonschema-analyzer/issues",
        "Source": "https://github.com/yourusername/jsonschema-analyzer",
    },
)
