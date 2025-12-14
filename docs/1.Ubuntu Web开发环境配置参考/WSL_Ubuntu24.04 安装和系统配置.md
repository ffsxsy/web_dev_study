---
创建日期：2025年12月12日
最后更新：2025年12月12日
适用环境：Windows 11 25H2 + WSL 2 + Ubuntu 24.04（WSL 发行版：Ubuntu-24.04）
---

# WSL Ubuntu 安装和系统配置

> **文档定位**：在 Windows 11 上使用 WSL2 安装 **Ubuntu 24.04（WSL 发行版：Ubuntu-24.04）**，并完成“能稳定联网、能快速装包、能进行开发”的最小必要系统配置。

## 📑 目录

- [1. 安装/检查 WSL2（Windows 侧）](#1-安装检查-wsl2windows-侧)
  - [1.1 检查 WSL 环境](#11-检查-wsl-环境)
  - [1.2 启用 WSL2（如未启用）](#12-启用-wsl2如未启用)
  - [1.3 更新 WSL（wsl --update）](#13-更新-wslwsl---update)
- [2. 安装 Ubuntu 24.04（Windows 侧）](#2-安装-ubuntu-2404windows-侧)
  - [2.1 查看可安装发行版](#21-查看可安装发行版)
  - [2.2 安装 Ubuntu 24.04](#22-安装-ubuntu-2404)
  - [2.3 首次启动：创建用户](#23-首次启动创建用户)
  - [2.4 验证安装](#24-验证安装)
- [3. 系统基础配置（Ubuntu 侧）](#3-系统基础配置ubuntu-侧)
  - [3.1 安装 CA 证书（建议优先）](#31-安装-ca-证书建议优先)
  - [3.2 切换国内软件源（推荐）](#32-切换国内软件源推荐)
  - [3.3 系统更新](#33-系统更新)
  - [3.4 安装基础工具（系统常用）](#34-安装基础工具系统常用)
- [4. Git 与 SSH（开发必备）](#4-git-与-ssh开发必备)
  - [4.1 Git 基础配置](#41-git-基础配置)
  - [4.2 SSH Key（可选，但强烈建议）](#42-ssh-key可选但强烈建议)

---

## 1. 安装/检查 WSL2（Windows 侧）

### 1.1 检查 WSL 环境

在 **Windows PowerShell（管理员）** 执行：

```powershell
wsl --version
wsl --list --verbose
```

- **解释**：`wsl --list --verbose` 会显示发行版及其 WSL 版本（1/2）。建议使用 **WSL 2**（更接近完整 Linux 内核能力）。

### 1.2 启用 WSL2（如未启用）

如果你的系统未启用 WSL（或 `wsl --version` 不可用），在 **Windows PowerShell（管理员）** 执行：

```powershell
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
Restart-Computer

# 重启后设置 WSL2 为默认
wsl --set-default-version 2
```

### 1.3 更新 WSL（wsl --update）

在 **Windows PowerShell（管理员）** 执行：

```powershell
# 更新 WSL（内核/组件等）
wsl --update

# 查看 WSL 状态（可用于确认版本/内核等信息）
wsl --status
```

- **什么时候需要执行**：
  - WSL 出现已知 Bug、网络/挂载/ systemd 等行为异常，或你希望获得最新修复与功能时。
  - 安装新发行版前做一次更新，能减少兼容性问题。
- **更新后建议**：关闭所有发行版并重启 WSL 以确保生效：

```powershell
wsl --shutdown
```

> **网络受限的备用方式**：如果标准更新下载失败，可尝试使用 web 下载：
>
> ```powershell
> wsl --update --web-download
> ```

---

## 2. 安装 Ubuntu 24.04（Windows 侧）

### 2.1 查看可安装发行版

```powershell
wsl --list --online
```

### 2.2 安装 Ubuntu 24.04

```powershell
wsl --install -d Ubuntu-24.04
```
> **解释**：固定版本能减少“教程指令与系统版本不一致”导致的差异问题；本文档仅覆盖 Ubuntu 24.04。

### 2.3 首次启动：创建用户

安装完成后首次打开 Ubuntu 会要求你：

- **创建 Linux 用户名**（不要用 `root`）
- **设置密码**

> **解释**：WSL 的 Ubuntu 默认以你创建的用户登录，日常用 `sudo` 提权即可。

### 2.4 验证安装

在 Ubuntu 终端执行：

```bash
cat /etc/os-release
uname -r
```

---

## 3. 系统基础配置（Ubuntu 侧）

### 3.1 安装 CA 证书（建议优先）

```bash
sudo apt update
sudo apt install -y ca-certificates
sudo update-ca-certificates
```

- **解释**：后续切换到 `https` 软件源、使用 `curl`/`git` 拉取资源都依赖 CA 证书；先装好能减少“TLS 证书校验失败”类问题。

### 3.2 切换国内软件源（推荐）

> Ubuntu 24.04 的代号是 `noble`。另外，Ubuntu 24.04 **默认使用 deb822 源文件**：`/etc/apt/sources.list.d/ubuntu.sources`（而不是传统的 `/etc/apt/sources.list`）。

0) 先确认你当前使用的是哪种源文件：

```bash
ls -l /etc/apt/sources.list /etc/apt/sources.list.d/ubuntu.sources 2>/dev/null || true
```

1) **推荐（Ubuntu 24.04 默认方式）**：备份并编辑 `/etc/apt/sources.list.d/ubuntu.sources`（以清华镜像为例）：

```bash
sudo cp /etc/apt/sources.list.d/ubuntu.sources /etc/apt/sources.list.d/ubuntu.sources.bak
sudo nano /etc/apt/sources.list.d/ubuntu.sources
```

将其中的 `URIs:` 改为清华镜像（其余字段按你的文件保留；下面给出一个完整参考）：

```text
Types: deb
URIs: https://mirrors.tuna.tsinghua.edu.cn/ubuntu/
Suites: noble noble-updates noble-backports noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

2) **兼容（较旧的传统写法）**：如果你的系统仍在使用 `/etc/apt/sources.list`，可以按下面方式替换（同样以清华镜像为例）：

```bash
sudo cp /etc/apt/sources.list /etc/apt/sources.list.bak
sudo nano /etc/apt/sources.list
```

将内容替换为：

```text
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble main restricted universe multiverse
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble-updates main restricted universe multiverse
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble-backports main restricted universe multiverse
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble-security main restricted universe multiverse
```

3) 更新索引：

```bash
sudo apt update
```

- **解释（必要）**：
  - `updates/security`：日常更新与安全补丁来源（建议保留）。
  - `backports`：较新版本的软件回移植（需要时再用，但保留一般无害）。
  - `universe/multiverse`：更多社区/受限许可软件来源（多数开发工具在此）。

> 如果你遇到网络或证书异常，可临时改用 `http` 源完成 `ca-certificates` 安装后再切回 `https`。

### 3.3 系统更新

```bash
sudo apt update && sudo apt upgrade -y
```

### 3.4 安装基础工具（系统常用）

```bash
sudo apt install -y \
  curl wget git \
  ca-certificates gnupg lsb-release \
  unzip zip \
  net-tools iputils-ping dnsutils
```

- **解释**：
  - `dnsutils/iputils-ping`：排查 WSL 网络/DNS 问题时常用。

---

## 4. Git 与 SSH（开发必备）

### 4.1 Git 基础配置

```bash
git config --global user.name "your-name"
git config --global user.email "your-email@example.com"
git config --global init.defaultBranch main
git config --global --list
```

### 4.2 SSH Key（可选，但强烈建议）

```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
cat ~/.ssh/id_ed25519.pub
```

- **解释**：将公钥添加到 GitHub/GitLab 后，拉取/推送仓库可避免频繁输入用户名密码，也更安全。

---
