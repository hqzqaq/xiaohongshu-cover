# 使用说明

## 快速开始

### 1. 安装依赖
```bash
pip install pillow requests mcp
```

### 2. 启动 MCP 服务器
```bash
python run_server.py
```

### 3. 测试功能
```bash
python test_generator.py
```

## MCP 工具调用

### 工具名称
`generate_cover`

### 输入参数
```json
{
  "title": "你的标题文字",
  "style": "minimal",
  "background_color": "#FFFFFF",
  "text_color": "#000000"
}
```

### 参数说明
- `title`: 必需，封面标题文字
- `style`: 可选，样式风格，支持：minimal, gradient, elegant, vibrant
- `background_color`: 可选，背景颜色（十六进制）
- `text_color`: 可选，文字颜色（十六进制）

### 输出格式
返回包含 base64 编码图片数据的响应

## 配置自定义

编辑 `config.json` 文件来自定义：
- 字体路径
- 默认样式
- 颜色方案
- 图片质量
- 标题最大长度

## 支持的样式

1. **minimal** - 简约风格，纯色背景
2. **gradient** - 渐变背景效果
3. **elegant** - 优雅风格（预留）
4. **vibrant** - 活力风格（预留）

## 图片规格
- 尺寸：1080 × 1440 像素（3:4 比例）
- 格式：PNG
- 色彩模式：RGB

## 故障排除

### 字体问题
如果系统缺少微软雅黑字体，请修改 `config.json` 中的 `font_path` 为其他可用字体路径。

### 依赖冲突
如果遇到依赖冲突，可以创建虚拟环境：
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install pillow requests mcp
```