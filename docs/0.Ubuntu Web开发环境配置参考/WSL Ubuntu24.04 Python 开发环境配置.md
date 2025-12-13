# WSL Ubuntu24.04 Python 开发环境配置

> **文档定位**：本文档专注于 Python 语言开发环境的配置，使用 **uv** 作为包管理器和项目管理工具。请先完成 [[ubuntu安装和系统配置]] 中的系统基础配置。

## 📑 目录

- [1. Python 开发环境](#1-python-开发环境)
- [2. uv 安装与配置](#2-uv-安装与配置)
- [3. 项目创建与管理](#3-项目创建与管理)
- [4. Ruff 代码检查和格式化](#4-ruff-代码检查和格式化)
- [5. 代码编辑器配置](#5-代码编辑器配置)

---

## 1. Python 开发环境

### 1.1 检查 Python 版本

```bash
# 检查 Python 3 是否已安装
python3 --version
```

## 2. uv 安装与配置

### 2.1 安装 uv

```bash
# 使用官方安装脚本安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 重新加载 shell 配置
source ~/.bashrc

# 验证安装
uv --version
```

### 2.2 配置国内镜像源（可选）

```bash
# 在项目根目录创建 uv.toml（项目级配置，推荐）
cat > uv.toml << 'EOF'
[index]
url = "https://pypi.tuna.tsinghua.edu.cn/simple"
EOF
```

## 3. 项目创建与管理

### 3.1 创建新项目

```bash
# 创建新项目
uv init myproject
cd myproject
```

### 3.2 安装 Python 版本（如需要）

```bash
# 安装特定 Python 版本
uv python install 3.14

# 列出可用的 Python 版本（包括已安装和可下载的）
uv python list

# 固定项目使用的 Python 版本（创建.python-version文件）
uv python pin 3.14

# 验证项目使用的 Python 版本
uv run python --version
```

**Python版本管理说明**：
- **`uv python install`**：下载并安装指定版本的Python
- **`uv python list`**：列出所有可用的Python版本（包括已安装和可下载的）
- **`uv python pin`**：固定项目使用的Python版本，创建`.python-version`文件
- **固定版本后**：执行`uv sync`或`uv run`时会自动使用固定的Python版本

### 3.3 创建项目并指定 Python 版本

```bash
# 先安装 Python 版本（如果不存在）
uv python install 3.12

# 创建项目并指定版本
uv init --python 3.12 myproject
```

### 3.4 依赖管理

```bash
# 添加生产依赖
uv add requests
uv add "numpy>=1.26"

# 添加开发依赖（方式一：使用--dev，传统方式）
uv add --dev pytest
uv add --dev ruff

# 添加开发依赖（方式二：使用dependency-groups，uv 0.9+推荐）
# 在pyproject.toml中配置：
# [dependency-groups]
# dev = ["pytest", "ruff"]
# 然后执行：
uv sync --group dev

# 同步依赖（创建虚拟环境并安装所有依赖）
uv sync

# 同步并安装开发依赖组
uv sync --group dev

# 移除依赖
uv remove requests
```

**dependency-groups说明**（uv 0.9+）：
- **优势**：比`--dev`更灵活，可以定义多个依赖组（如dev、test、docs等）
- **使用**：在`pyproject.toml`中定义依赖组，使用`uv sync --group <group-name>`安装
- **运行**：使用`uv run --group <group-name> <command>`运行命令时包含依赖组

### 3.5 运行脚本和命令

```bash
# 使用 uv run（推荐，自动管理环境）
uv run python src/myproject/main.py
uv run pytest

# 传统方式（手动激活环境）
source .venv/bin/activate
python src/myproject/main.py
```

## 4. Ruff 代码检查和格式化

### 4.1 安装 Ruff

```bash
# 安装 ruff 到项目开发依赖（推荐）
uv add --dev ruff

# 验证安装
uv run ruff --version
```

### 4.2 Ruff 基础使用

```bash
# 代码检查
uv run ruff check .

# 自动修复可修复的问题
uv run ruff check --fix .

# 代码格式化
uv run ruff format .
```

### 4.3 Ruff 配置

在 `pyproject.toml` 中添加配置：

```toml
[tool.ruff]
line-length = 88
target-version = "py311"
select = ["E", "W", "F", "I", "B", "UP", "RUF"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"
```

## 5. 代码编辑器配置

### 5.1 VS Code 配置

**安装扩展**：
1. Python (Microsoft)
2. Ruff (Astral Software)

**配置 `.vscode/settings.json`**：

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
    "[python]": {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.fixAll": "explicit",
            "source.organizeImports": "explicit"
        }
    },
    "ruff.enable": true
}
```

### 5.2 Cursor IDE 配置

**安装扩展**：
1. `anysphere.cursorpyright` - Cursor 的 Python 类型检查
2. `ms-python.python` - Python 语言支持
3. `charliermarsh.ruff` - Ruff 代码检查和格式化

**配置 `.vscode/settings.json`**：

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
    "[python]": {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.fixAll": "explicit",
            "source.organizeImports": "explicit"
        }
    },
    "ruff.enable": true
}
```

---

**最后更新**：2025年12月12日  
**适用版本**：WSL 2, Ubuntu 24.04（noble）
