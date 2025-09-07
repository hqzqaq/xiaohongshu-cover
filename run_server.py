#!/usr/bin/env python3
"""
小红书封面生成器 MCP 服务器启动脚本
"""

import asyncio
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from xiaohongshu_cover_generator.__main__ import main

if __name__ == "__main__":
    print("启动小红书封面生成器 MCP 服务器...")
    print("按 Ctrl+C 停止服务器")
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n服务器已停止")