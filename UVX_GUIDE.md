# 使用 uvx 启动 MCP 服务指南

## 什么是 uvx？

uvx 是 uv 包管理器的一个功能，允许您直接从源代码或已安装的包运行 Python 应用程序，无需先安装包。

## 安装 uv（如果尚未安装）

```bash
# Windows
pip install uv

# 或者使用安装脚本
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## MCP 服务启动方式总结

### 方法一：传统安装运行（推荐）
```bash
# 安装包和依赖
pip install -e .

# 运行 MCP 服务
xiaohongshu-cover-generator
```

### 方法二：使用 Python 直接运行
```bash
python -m xiaohongshu_cover_generator
```

### 方法三：使用 uvx（需要额外配置）
```bash
# 需要先安装依赖到uvx环境
uvx pip install pillow requests mcp

# 然后运行
uvx python -m xiaohongshu_cover_generator
```

## 推荐方案

对于本地开发环境，**推荐使用方法一或方法二**，因为它们：
1. 依赖管理更简单
2. 无需额外配置
3. 运行更稳定
4. 调试更方便

uvx 更适合运行已发布的公开包，对于本地开发包，传统安装方式更为合适。

## uvx 常用参数

```bash
# 指定 Python 版本
uvx --python 3.11 ./xiaohongshu-cover-generator

# 在虚拟环境中运行
uvx --venv ./xiaohongshu-cover-generator

# 显示详细输出
uvx -v ./xiaohongshu-cover-generator

# 跳过依赖安装（如果已安装）
uvx --frozen ./xiaohongshu-cover-generator
```

## 配置 MCP 客户端使用 uvx

### Claude Desktop 配置（推荐配置）
```json
{
  "mcpServers": {
    "xiaohongshu-cover-generator": {
      "command": "python",
      "args": ["-m", "xiaohongshu_cover_generator"],
      "cwd": "/path/to/your/project"
    }
  }
}
```

### Cursor IDE 配置（推荐配置）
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

## 优势

1. **无需安装**: 直接运行，不污染全局环境
2. **依赖隔离**: 自动处理依赖关系
3. **版本管理**: 支持指定 Python 版本
4. **快速启动**: 比传统 pip install + python 更快

## 故障排除

### 常见问题

1. **uvx 命令未找到**
   ```bash
   # 确认 uv 已安装
   uv --version
   ```

2. **权限问题**
   ```bash
   # Windows 可能需要以管理员身份运行
   ```

3. **路径问题**
   ```bash
   # 确保在项目根目录运行
   cd /path/to/xiaohongshu-cover
   ```

### 调试模式
```bash
uvx -v ./xiaohongshu-cover-generator
```

## 替代方案

如果不想使用 uvx，也可以使用传统方式：

```bash
# 安装依赖
pip install -e .

# 运行
python -m xiaohongshu_cover_generator
```

uvx 提供了更现代和便捷的包运行体验，特别适合开发环境和MCP工具的使用。