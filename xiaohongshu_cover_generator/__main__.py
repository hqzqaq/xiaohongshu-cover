#!/usr/bin/env python3
"""
小红书封面生成器 MCP 服务器主程序
"""

import asyncio
import json
import os
from typing import Any, Dict, List
from PIL import Image, ImageDraw, ImageFont
import base64
from io import BytesIO

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.server.sse import SseServerTransport
from mcp.server.streamable_http import StreamableHTTPServerTransport
import uvicorn

# 创建 MCP 服务器
server = Server("xiaohongshu-cover-generator")

# 小红书封面标准尺寸（3:4 比例）
COVER_WIDTH = 1080
COVER_HEIGHT = 1440

# 默认字体路径（跨平台兼容）
import platform
if platform.system() == "Windows":
    DEFAULT_FONT_PATH = "C:\\Windows\\Fonts\\msyh.ttc"  # 微软雅黑
elif platform.system() == "Darwin":  # macOS
    DEFAULT_FONT_PATH = "/System/Library/Fonts/PingFang.ttc"  # 苹方字体
else:  # Linux或其他系统
    DEFAULT_FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"  # 备用字体

@server.list_tools()
async def handle_list_tools() -> List[Dict[str, Any]]:
    """列出可用工具"""
    return [
        {
            "name": "generate_cover",
            "description": "生成小红书风格封面图片，支持关键词高亮和多种视觉风格",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "封面标题文字"
                    },
                    "style": {
                        "type": "string",
                        "description": "封面样式风格",
                        "enum": ["xiaohongshu", "minimal", "gradient", "elegant", "vibrant"],
                        "default": "xiaohongshu"
                    },
                    "background_color": {
                        "type": "string",
                        "description": "背景颜色（十六进制）",
                        "default": "#F8F6F0"
                    },
                    "text_color": {
                        "type": "string",
                        "description": "文字颜色（十六进制）",
                        "default": "#2C2C2C"
                    },
                    "highlight_keywords": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "需要高亮显示的关键词列表",
                        "default": []
                    },
                    "highlight_color": {
                        "type": "string",
                        "description": "高亮背景颜色（十六进制）",
                        "default": "#9ACD32"
                    },
                    "file_path": {
                        "type": "string",
                        "description": "文件保存路径（可选），如果提供则直接保存到文件"
                    }
                },
                "required": ["title"]
            }
        }
    ]

def generate_cover_image(
    title: str,
    style: str = "xiaohongshu",
    background_color: str = "#F8F6F0",
    text_color: str = "#1A1B1D",
    file_path: str = None,
    highlight_keywords: List[str] = None,
    highlight_color: str = "#9ACD32"
) -> str:
    """
    生成小红书风格封面图片
    
    Args:
        title: 标题文字
        style: 样式风格 (xiaohongshu, minimal, gradient, elegant, vibrant)
        background_color: 背景颜色
        text_color: 文字颜色
        file_path: 文件保存路径，如果提供则直接保存到文件
        highlight_keywords: 需要高亮的关键词列表
        highlight_color: 高亮背景颜色
        
    Returns:
        base64编码的图片数据（如果file_path为None）
    """
    # 创建画布
    image = Image.new("RGB", (COVER_WIDTH, COVER_HEIGHT), background_color)
    draw = ImageDraw.Draw(image)
    
    # 小红书风格预设
    xiaohongshu_styles = {
        "xiaohongshu": {
            "bg_color": "#F8F6F0",  # 温暖米白色
            "text_color": "#2C2C2C",  # 深灰黑色
            "highlight_bg": "#9ACD32",  # 黄绿色高亮
            "quote_color": "#E8E8E8",  # 淡灰色装饰
            "font_sizes": {"main": 85, "sub": 65, "small": 45}
        },
        "minimal": {
            "bg_color": "#FFFFFF",
            "text_color": "#000000", 
            "highlight_bg": "#FFD700",
            "quote_color": "#F0F0F0",
            "font_sizes": {"main": 70, "sub": 50, "small": 35}
        }
    }
    
    # 获取样式配置
    if style in xiaohongshu_styles:
        style_config = xiaohongshu_styles[style]
        if background_color == "#F8F6F0":  # 使用默认值时应用预设
            background_color = style_config["bg_color"]
        if text_color == "#1A1B1D":
            text_color = style_config["text_color"]
        if highlight_color == "#9ACD32":
            highlight_color = style_config["highlight_bg"]
    else:
        style_config = xiaohongshu_styles["xiaohongshu"]  # 默认使用小红书风格
    
    # 重新创建画布（应用样式背景色）
    image = Image.new("RGB", (COVER_WIDTH, COVER_HEIGHT), background_color)
    draw = ImageDraw.Draw(image)
    
    # 添加装饰元素 - 左上角引号
    if style == "xiaohongshu":
        _draw_quote_decoration(draw, style_config["quote_color"])
    
    # 加载字体
    fonts = _load_fonts(style_config["font_sizes"])
    
    # 智能文字处理和排版
    _render_smart_text(
        draw, title, fonts, text_color, 
        highlight_keywords or [], highlight_color,
        COVER_WIDTH, COVER_HEIGHT
    )
    
    # 如果提供了文件路径，直接保存到文件
    if file_path:
        image.save(file_path, format="PNG", quality=95)
        return file_path
    
    # 转换为base64
    buffered = BytesIO()
    image.save(buffered, format="PNG", quality=95)
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return img_str

def _draw_quote_decoration(draw: ImageDraw.Draw, color: str):
    """绘制左上角引号装饰"""
    # 引号位置和大小
    quote_size = 120
    quote_x = 80
    quote_y = 100
    
    # 绘制引号轮廓（模拟参考图像中的淡色引号）
    try:
        font = ImageFont.truetype(DEFAULT_FONT_PATH, quote_size)
    except IOError:
        font = ImageFont.load_default()
    
    # 绘制双引号
    draw.text((quote_x, quote_y), '"', fill=color, font=font)

def _load_fonts(font_sizes: Dict[str, int]) -> Dict[str, ImageFont.FreeTypeFont]:
    """加载不同大小的字体"""
    fonts = {}
    
    for size_name, size in font_sizes.items():
        try:
            fonts[size_name] = ImageFont.truetype(DEFAULT_FONT_PATH, size)
        except IOError:
            # 如果系统字体不可用，使用默认字体
            fonts[size_name] = ImageFont.load_default()
    
    return fonts

def _render_smart_text(
    draw: ImageDraw.Draw, 
    title: str, 
    fonts: Dict[str, ImageFont.FreeTypeFont],
    text_color: str,
    highlight_keywords: List[str],
    highlight_color: str,
    canvas_width: int,
    canvas_height: int
):
    """智能文字渲染，支持跨行关键词高亮和多行布局"""
    
    # 先标记高亮位置（在分行之前）
    highlight_map = _create_highlight_map(title, highlight_keywords)
    
    # 文字分析和分行
    lines = _smart_text_layout(title, fonts["main"], canvas_width - 160)  # 留出边距
    
    # 计算总文字高度
    total_height = 0
    line_heights = []
    
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=fonts["main"])
        line_height = bbox[3] - bbox[1]
        line_heights.append(line_height)
        total_height += line_height + 20  # 行间距
    
    # 起始Y位置（居中偏上）
    start_y = (canvas_height - total_height) // 2 - 100
    current_y = start_y
    
    # 逐行渲染，传递高亮映射
    char_offset = 0
    for i, line in enumerate(lines):
        _render_line_with_highlight_map(
            draw, line, fonts["main"], text_color,
            highlight_map, highlight_color,
            canvas_width, current_y, char_offset
        )
        current_y += line_heights[i] + 30  # 行间距
        char_offset += len(line)

def _create_highlight_map(text: str, highlight_keywords: List[str]) -> Dict[int, str]:
    """创建高亮映射，标记每个字符是否需要高亮以及高亮组ID"""
    highlight_map = {}
    
    for keyword_id, keyword in enumerate(highlight_keywords):
        # 查找关键词在文本中的所有位置
        start = 0
        while True:
            pos = text.find(keyword, start)
            if pos == -1:
                break
            
            # 标记关键词范围内的所有字符
            for i in range(pos, pos + len(keyword)):
                highlight_map[i] = f"highlight_{keyword_id}"
            
            start = pos + 1
    
    return highlight_map

def _smart_text_layout(text: str, font: ImageFont.FreeTypeFont, max_width: int) -> List[str]:
    """智能文字分行"""
    # 简单的分行逻辑，可以根据需要优化
    words = list(text)  # 中文按字符分割
    lines = []
    current_line = ""
    
    for char in words:
        test_line = current_line + char
        bbox = font.getbbox(test_line)
        if bbox[2] - bbox[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)
            current_line = char
    
    if current_line:
        lines.append(current_line)
    
    return lines

def _render_line_with_highlight_map(
    draw: ImageDraw.Draw,
    line: str,
    font: ImageFont.FreeTypeFont,
    text_color: str,
    highlight_map: Dict[int, str],
    highlight_color: str,
    canvas_width: int,
    y_position: int,
    char_offset: int
):
    """使用高亮映射渲染单行文字，支持跨行关键词高亮"""
    
    # 计算行宽度，居中对齐
    bbox = draw.textbbox((0, 0), line, font=font)
    line_width = bbox[2] - bbox[0]
    x_start = (canvas_width - line_width) // 2
    
    # 逐字符处理，根据高亮映射决定是否高亮
    current_x = x_start
    i = 0
    
    while i < len(line):
        char = line[i]
        global_char_index = char_offset + i
        
        # 检查当前字符是否需要高亮
        if global_char_index in highlight_map:
            # 查找连续的高亮字符组
            highlight_group = highlight_map[global_char_index]
            highlight_text = ""
            j = i
            
            # 收集同一高亮组的连续字符
            while (j < len(line) and 
                   (char_offset + j) in highlight_map and 
                   highlight_map[char_offset + j] == highlight_group):
                highlight_text += line[j]
                j += 1
            
            # 绘制高亮背景和文字
            if highlight_text:
                text_bbox = draw.textbbox((0, 0), highlight_text, font=font)
                text_width = text_bbox[2] - text_bbox[0]
                text_height = text_bbox[3] - text_bbox[1]
                
                # 高亮背景矩形（稍微扩大一点）
                padding = 8
                draw.rectangle([
                    current_x - padding, 
                    y_position - padding,
                    current_x + text_width + padding,
                    y_position + text_height + padding
                ], fill=highlight_color)
                
                # 绘制高亮文字
                draw.text((current_x, y_position), highlight_text, fill=text_color, font=font)
                
                current_x += text_width
                i = j  # 跳过已处理的字符
        else:
            # 普通字符
            char_bbox = draw.textbbox((0, 0), char, font=font)
            char_width = char_bbox[2] - char_bbox[0]
            draw.text((current_x, y_position), char, fill=text_color, font=font)
            current_x += char_width
            i += 1

@server.call_tool()
async def handle_call_tool(
    name: str, arguments: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """处理工具调用"""
    if name == "generate_cover":
        title = arguments.get("title", "")
        style = arguments.get("style", "xiaohongshu")
        background_color = arguments.get("background_color", "#F8F6F0")
        text_color = arguments.get("text_color", "#2C2C2C")
        highlight_keywords = arguments.get("highlight_keywords", [])
        highlight_color = arguments.get("highlight_color", "#9ACD32")
        file_path = arguments.get("file_path")
        
        if not title:
            raise ValueError("标题不能为空")
        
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
        response_text = f"成功生成小红书风格封面图片！\n"
        response_text += f"样式: {style}\n"
        if highlight_keywords:
            response_text += f"高亮关键词: {', '.join(highlight_keywords)}\n"
        
        return [
            {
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
        ]
    
    raise ValueError(f"未知工具: {name}")

async def main_http():
    """HTTP服务器模式"""
    # 创建HTTP服务器传输
    http_transport = StreamableHTTPServerTransport(
        server,
        host="0.0.0.0",
        port=8000
    )
    
    print("🚀 HTTP服务器已启动: http://0.0.0.0:8000")
    print("📋 可用端点: /sse/messages")
    print("⏹️  按 Ctrl+C 停止服务器")
    
    await http_transport.run()

async def main_stdio():
    """标准输入输出模式"""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, {})

async def main():
    """主函数 - 支持多种运行模式"""
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--http":
        # HTTP模式
        await main_http()
    else:
        # 默认标准输入输出模式
        await main_stdio()

if __name__ == "__main__":
    asyncio.run(main())