# WSL Debian13 Vue 开发环境配置

> **文档定位**：本文档专注于 Vue 前端开发环境的配置，包括 Node.js、包管理器、Vite、代码编辑器配置等。请先完成 [[WSL Debian13 安装和系统配置]] 中的系统基础配置。

## 📑 目录

- [1. Node.js 环境](#1-nodejs-环境)
- [2. 包管理器配置](#2-包管理器配置)
- [3. Vue 项目创建](#3-vue-项目创建)
- [4. 代码编辑器配置](#4-代码编辑器配置)

---

## 1. Node.js 环境

### 1.1 安装 Node.js

```bash
# 安装 Node.js 和 npm
sudo apt install -y nodejs npm

# 验证安装
node --version
npm --version
```

### 1.2 配置国内镜像源（可选）

```bash
# 配置 npm 镜像源（淘宝镜像）
npm config set registry https://registry.npmmirror.com

# 验证配置
npm config get registry
```

## 2. 包管理器配置

### 2.1 安装 pnpm（推荐）

```bash
# 使用 npm 安装 pnpm
npm install -g pnpm

# 验证安装
pnpm --version

# 配置 pnpm 镜像源（可选）
pnpm config set registry https://registry.npmmirror.com

```

## 3. Vue 项目创建

### 3.1 使用 Vite 创建 Vue 项目（推荐）

```bash
# 使用 npm 创建 Vue 项目
npm create vue@latest my-vue-app

# 或使用 pnpm
pnpm create vue@latest my-vue-app

# 进入项目目录
cd my-vue-app

# 安装依赖
npm install
# 或
pnpm install

# 启动开发服务器
npm run dev
# 或
pnpm dev
```

### 3.2 使用 Vue CLI 创建项目（传统方式）

```bash
# 全局安装 Vue CLI
npm install -g @vue/cli

# 创建项目
vue create my-vue-app

# 进入项目目录
cd my-vue-app

# 启动开发服务器
npm run serve
```

## 4. 代码编辑器配置

### 4.1 VS Code 配置

**安装扩展**：
1. Vue Language Features (Volar) (Vue)
2. TypeScript Vue Plugin (Volar) (Vue)
3. ESLint (Microsoft)
4. Prettier - Code formatter (Prettier)

**配置 `.vscode/settings.json`**：

```json
{
    "[vue]": {
        "editor.defaultFormatter": "esbenp.prettier-vscode",
        "editor.formatOnSave": true
    },
    "[javascript]": {
        "editor.defaultFormatter": "esbenp.prettier-vscode",
        "editor.formatOnSave": true
    },
    "[typescript]": {
        "editor.defaultFormatter": "esbenp.prettier-vscode",
        "editor.formatOnSave": true
    },
    "editor.codeActionsOnSave": {
        "source.fixAll.eslint": "explicit"
    },
    "eslint.validate": [
        "javascript",
        "javascriptreact",
        "typescript",
        "typescriptreact",
        "vue"
    ]
}
```

### 4.2 Cursor IDE 配置

**安装扩展**：
1. Vue Language Features (Volar) (Vue)
2. TypeScript Vue Plugin (Volar) (Vue)
3. ESLint (Microsoft)
4. Prettier - Code formatter (Prettier)

配置方式与 VS Code 相同，使用相同的扩展和配置。

---

**最后更新**：2025年12月08日  
**适用版本**：WSL 2, Debian 13 (Trixie)
