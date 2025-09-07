# MCP 客户端连接指南

## 连接方式

### 1. 标准输入输出（stdio）方式
这是最常见的MCP连接方式，适用于大多数MCP客户端。

#### 配置示例（Claude Desktop）
```json
{
  "mcpServers": {
    "xiaohongshu-cover-generator": {
      "command": "python",
      "args": [
        "-m",
        "xiaohongshu_cover_generator"
      ],
      "env": {
        "PYTHONPATH": "."
      }
    }
  }
}
```

#### 配置示例（Cursor）
```json
{
  "mcp": {
    "servers": {
      "xiaohongshu-cover-generator": {
        "command": "python",
        "args": ["-m", "xiaohongshu_cover_generator"],
        "cwd": "/path/to/your/project"
      }
    }
  }
}
```

### 2. 使用运行脚本
```json
{
  "mcpServers": {
    "xiaohongshu-cover-generator": {
      "command": "python",
      "args": ["run_server.py"],
      "cwd": "/path/to/your/project"
    }
  }
}
```

## 支持的MCP客户端

### 1. Claude Desktop
- 配置文件位置：`~/.config/claude/claude_desktop_config.json`
- 需要重启Claude Desktop生效

### 2. Cursor IDE
- 配置文件位置：`.cursor/mcp.json`（项目根目录）
- 或全局配置：`~/.cursor/mcp.json`

### 3.其他支持MCP的客户端
- Windmill
- Continue
- 其他兼容MCP协议的IDE和工具

## 验证连接

### 1. 手动测试服务器
```bash
# 启动服务器测试
python -m xiaohongshu_cover_generator
```

服务器应该启动并等待标准输入，按Ctrl+C停止。

### 2. 测试工具列表
启动客户端后，应该能在工具列表中看到 `generate_cover` 工具。

## 故障排除

### 常见问题

1. **Python路径问题**
   ```bash
   # 确认Python可执行文件路径
   which python   # Linux/Mac
   where python   # Windows
   ```

2. **依赖问题**
   ```bash
   # 确认依赖已安装
   pip list | grep -E "(pillow|requests|mcp)"
   ```

3. **权限问题**
   - 确保有执行Python脚本的权限
   - Windows系统可能需要以管理员身份运行客户端

4. **路径配置**
   - 确保 `cwd` 参数指向项目根目录
   - 确保 `PYTHONPATH` 包含当前目录

### 日志调试

如果连接失败，可以查看客户端的日志输出，通常包含详细的错误信息。

## 使用示例

连接成功后，可以在支持的客户端中直接调用：

```
请使用 generate_cover 工具为我生成一个标题为"春日穿搭分享"的封面
```

或者直接使用JSON格式调用：

```json
{
  "method": "generate_cover",
  "params": {
    "title": "春日穿搭分享",
    "style": "gradient",
    "background_color": "#FFB6C1",
    "text_color": "#FFFFFF"
  }
}
```