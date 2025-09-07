#!/usr/bin/env python3
"""
小红书封面生成器 HTTP 服务器启动脚本
支持流式 HTTP 调用
"""

import asyncio
from fastmcp import FastMCP

# 创建 FastMCP 实例
mcp = FastMCP("xiaohongshu-cover-generator", stateless_http=True)

# 从主模块导入工具函数
from xiaohongshu_cover_generator.__main__ import generate_cover_image

@mcp.tool()
async def generate_cover(
    title: str,
    style: str = "xiaohongshu",
    background_color: str = "#F8F6F0",
    text_color: str = "#2C2C2C",
    highlight_keywords: list = None,
    highlight_color: str = "#9ACD32",
    file_path: str = None
) -> dict:
    """生成小红书风格封面图片，支持关键词高亮和多种视觉风格"""
    if not title:
        raise ValueError("标题不能为空")
    
    # 处理默认参数
    if highlight_keywords is None:
        highlight_keywords = []
    
    # 生成图片
    image_data = generate_cover_image(
        title=title,
        style=style,
        background_color=background_color,
        text_color=text_color,
        file_path=file_path,
        highlight_keywords=highlight_keywords,
        highlight_color=highlight_color
    )
    
    # 构建响应消息
    response_text = f"成功生成小红书风格封面图片：{title}\n"
    response_text += f"样式: {style}\n"
    if highlight_keywords:
        response_text += f"高亮关键词: {', '.join(highlight_keywords)}\n"
    
    # 返回MCP协议要求的格式
    return {
        "type": "text",
        "text": response_text,
        "content": [
            {
                "type": "image",
                "data": image_data,
                "mimeType": "image/png"
            }
        ]
    }

def run_server():
    """运行服务器"""
    try:
        print("🚀 小红书封面生成器 HTTP 服务器已启动")
        print("📍 服务器地址: http://0.0.0.0:8000")
        print("📋 可用端点: /mcp")
        print("🔧 支持工具: generate_cover - 生成小红书风格封面")
        print("✨ 新功能:")
        print("   • 小红书官方风格预设")
        print("   • 智能关键词高亮")
        print("   • 多主题配色方案")
        print("   • 视觉装饰元素")
        print("⏹️  按 Ctrl+C 停止服务器")
        
        # 启动 FastMCP HTTP 服务器
        mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
        
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
    except Exception as e:
        print(f"❌ 服务器启动失败: {e}")

if __name__ == "__main__":
    run_server()