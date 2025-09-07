# 小红书封面生成器 MCP 工具 🎨

一个基于 MCP (Model Context Protocol) 的专业工具，用于生成与小红书平台官方风格高度一致的封面图片。

## ✨ 核心特性

### 🎯 小红书官方风格
- **温暖米白背景**：营造舒适的视觉氛围 (#F8F6F0)
- **智能文字排版**：黄金比例布局，自动分行优化
- **视觉装饰元素**：左上角引号装饰，增加设计层次感

### 🌟 智能关键词高亮
- **多关键词支持**：同时高亮多个重要词汇
- **自定义配色**：根据内容主题选择合适的高亮颜色
- **智能识别算法**：精确定位和渲染高亮效果

### 🎨 丰富的主题预设
- **生活方式** (#FF6B6B)：日常分享内容
- **美妆护肤** (#4ECDC4)：美容相关内容  
- **旅行攻略** (#45B7D1)：旅游分享内容
- **美食探店** (#FFA07A)：美食相关内容

### 🔧 专业技术特性
- 符合小红书平台规格的图片尺寸 (1080x1440)
- 高质量 PNG 输出 (95% 质量)
- 跨平台字体兼容性
- 通过 MCP 协议提供标准化接口

## 安装依赖

使用 uv 包管理器安装依赖：

```bash
uv sync
```

## 🚀 快速开始

### 基础使用示例

```python
from xiaohongshu_cover_generator.__main__ import generate_cover_image

# 生成小红书风格封面
image_data = generate_cover_image(
    title="中元节...刚刚江汉路发生了啥??！有人知道吗??",
    style="xiaohongshu",
    highlight_keywords=["中元节"],
    file_path="my_cover.png"
)
```

### 高级功能示例

```python
# 美食分享风格
generate_cover_image(
    title="美食探店｜这家店真的太好吃了！",
    style="xiaohongshu",
    highlight_keywords=["美食探店"],
    highlight_color="#FFA07A"
)

# 旅行攻略风格
generate_cover_image(
    title="旅行攻略｜云南必去的10个地方", 
    style="xiaohongshu",
    highlight_keywords=["旅行攻略", "云南"],
    highlight_color="#45B7D1"
)
```

## 🔧 部署方式

### 标准输入输出模式

```bash
python -m xiaohongshu_cover_generator
```

### HTTP 服务器模式（支持流式调用）

```bash
# 启动 HTTP 服务器
python run_http_server.py
# 或
python -m xiaohongshu_cover_generator --http
```

### MCP 客户端调用

```json
{
  "method": "generate_cover",
  "params": {
    "title": "春日穿搭分享｜这样搭配超显瘦",
    "style": "xiaohongshu",
    "highlight_keywords": ["春日穿搭"],
    "highlight_color": "#FF6B6B"
  }
}
```

### HTTP API 调用

```bash
curl -X POST http://localhost:8000/sse/messages \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "generate_cover",
    "params": {
      "title": "护肤心得｜敏感肌也能用的平价好物",
      "style": "xiaohongshu",
      "highlight_keywords": ["护肤心得", "敏感肌"],
      "highlight_color": "#4ECDC4"
    },
    "id": 1
  }'
```

## ⚙️ 配置参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| title | string | 必填 | 封面标题文字 |
| style | string | "xiaohongshu" | 样式风格 |
| highlight_keywords | array | [] | 高亮关键词列表 |
| highlight_color | string | "#9ACD32" | 高亮背景颜色 |
| background_color | string | "#F8F6F0" | 背景颜色 |
| text_color | string | "#2C2C2C" | 文字颜色 |
| file_path | string | null | 保存路径 |

详细配置请参考 `config.json` 文件。

## 🧪 测试验证

运行优化功能测试：
```bash
python test_optimized_generator.py
```

运行基础功能测试：
```bash
python test_generator.py
```

## 📚 文档

- [优化指南](OPTIMIZATION_GUIDE.md) - 详细的优化特性说明
- [使用指南](USAGE.md) - 完整的使用文档
- [MCP客户端指南](MCP_CLIENT_GUIDE.md) - MCP协议使用说明

## 🎨 效果展示

生成的封面图片具有以下特点：
- ✅ 符合小红书官方视觉规范
- ✅ 温暖舒适的色彩搭配
- ✅ 智能的文字排版和分行
- ✅ 专业的关键词高亮效果
- ✅ 精美的装饰元素设计

## 🔧 开发

安装开发依赖：
```bash
uv sync --dev
```

运行所有测试：
```bash
# 基础功能测试
python test_generator.py

# 优化功能测试  
python test_optimized_generator.py
```

## 📈 版本历史

### v2.0.0 - 小红书风格优化版
- 🎨 新增小红书官方风格预设
- ✨ 实现智能关键词高亮系统
- 🎯 添加视觉装饰元素
- 📐 优化文字排版算法
- 🎨 扩展主题配色方案

### v1.0.0 - 基础版本
- 基础封面生成功能
- MCP协议支持
- HTTP服务器模式