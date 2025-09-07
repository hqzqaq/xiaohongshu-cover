# HTTP API 使用示例

以下是更新后的HTTP服务器API调用示例，支持所有新增的参数。

# HTTP API 调用示例

## 基础调用
curl -X POST http://localhost:8000/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "generate_cover",
    "params": {
      "title": "小红书封面测试",
      "style": "xiaohongshu"
    },
    "id": 1
  }'

## 带高亮关键词的调用
curl -X POST http://localhost:8000/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "generate_cover",
    "params": {
      "title": "春日穿搭分享｜这样搭配超显瘦",
      "style": "xiaohongshu",
      "highlight_keywords": ["春日穿搭"],
      "highlight_color": "#FF6B6B"
    },
    "id": 2
  }'

## 自定义配色调用
curl -X POST http://localhost:8000/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "generate_cover",
    "params": {
      "title": "美食探店｜这家店真的太好吃了！",
      "style": "xiaohongshu",
      "background_color": "#F8F6F0",
      "text_color": "#2C2C2C",
      "highlight_keywords": ["美食探店"],
      "highlight_color": "#FFA07A"
    },
    "id": 3
  }'
