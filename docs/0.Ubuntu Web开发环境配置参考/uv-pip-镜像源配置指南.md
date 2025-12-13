# uv 虚拟环境 pip 镜像源配置指南

> **文档创建日期**：2025年01月08日  
> **适用范围**：uv 虚拟环境中的 pip 第三方源配置

---

## 目录

- [1. 概述](#1-概述)
- [2. 配置方法](#2-配置方法)
  - [2.1 全局配置（推荐）](#21-全局配置推荐)
  - [2.2 项目级配置（pyproject.toml）](#22-项目级配置pyprojecttoml)
  - [2.3 项目根目录配置（uv.toml）](#23-项目根目录配置uvtoml)
  - [2.4 使用工具自动配置](#24-使用工具自动配置)
- [3. 常用国内镜像源](#3-常用国内镜像源)
  - [3.1 多索引并行下载配置](#31-多索引并行下载配置)
- [4. 配置优先级](#4-配置优先级)
- [5. 验证配置](#5-验证配置)
- [6. 常见问题](#6-常见问题)
- [7. 重要提示](#7-重要提示)

---

## 1. 概述

在使用 uv 管理 Python 虚拟环境时，配置 pip 镜像源可以显著提高包下载速度，特别是在中国大陆地区。uv 支持多种配置方式，可以根据需要选择全局配置或项目级配置。

**配置生效范围**：
- ✅ `uv pip install` - 安装包
- ✅ `uv add` - 添加项目依赖
- ✅ `uv sync` - 同步项目依赖
- ✅ `uv run` - 运行项目时的依赖解析

---

## 2. 配置方法

### 2.1 全局配置（推荐）

**适用场景**：希望所有项目都使用相同的镜像源

**配置文件位置**：
- Linux/macOS：`~/.config/uv/uv.toml`
- Windows：`%APPDATA%\uv\uv.toml`

**配置步骤**：

```bash
# 1. 创建配置目录（如果不存在）
mkdir -p ~/.config/uv

# 2. 创建或编辑配置文件
cat > ~/.config/uv/uv.toml << 'EOF'
[[index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true
EOF
```

**配置文件内容示例**：

```toml
# ~/.config/uv/uv.toml

# 方式一：替换默认 PyPI 源（推荐）
# 设置 default = true 会禁用默认的 PyPI 索引，并将此索引移到优先级列表末尾
[[index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true

# 方式二：添加额外镜像源（备用，保留 PyPI）
# 不设置 default = true，则保留默认 PyPI，镜像源作为额外索引
# [[index]]
# url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
# name = "tsinghua"  # 可选：为索引指定名称
```

**重要说明**：
- ⚠️ **`default = true` 的行为**：如果设置 `default = true`，会禁用默认的 PyPI 索引，并将此索引移到优先级列表的末尾（最低优先级）
- ✅ **推荐做法**：如果希望完全使用国内镜像源，设置 `default = true`；如果希望保留 PyPI 作为备用，不设置 `default` 或设置为 `false`

**优点**：
- ✅ 一次配置，所有项目生效
- ✅ 不需要在每个项目中重复配置
- ✅ 适合个人开发环境

**缺点**：
- ❌ 团队成员需要各自配置
- ❌ 不同项目无法使用不同的镜像源

---

### 2.2 项目级配置（pyproject.toml）

**适用场景**：希望项目配置随代码一起提交，团队成员共享相同的镜像源

**配置方式一：影响所有 uv 命令（推荐）**

在项目的 `pyproject.toml` 文件中添加：

```toml
# 替换默认 PyPI 源
[[tool.uv.index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true

# 或添加命名索引（保留 PyPI）
[[tool.uv.index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
```

**配置方式二：只影响 uv pip 命令（已弃用，不推荐）**

```toml
# ⚠️ 已弃用：推荐使用 [[tool.uv.index]] 代替
[tool.uv.pip]
index-url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
```

**注意**：根据 [uv 官方文档](https://docs.astral.sh/uv/reference/settings/#index-url)，`index-url` 和 `extra-index-url` 已被标记为 deprecated，推荐使用 `[[tool.uv.index]]` 配置。

**完整示例**：

```toml
[project]
name = "my-project"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = []

# 配置 pip 镜像源（影响所有 uv 命令）
# 方式一：替换默认 PyPI 源
[[tool.uv.index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true

# 方式二：添加命名索引（保留 PyPI 作为备用）
# [[tool.uv.index]]
# name = "tsinghua"
# url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

**索引优先级说明**（根据 [uv 官方文档](https://docs.astral.sh/uv/reference/settings/#index)）：
- 索引按照定义的顺序考虑，**第一个定义的索引具有最高优先级**
- 如果设置 `default = true`，该索引会被移到优先级列表的末尾，并禁用默认的 PyPI 索引
- uv 默认只考虑第一个包含给定包的索引，除非指定了替代的索引策略（`index-strategy`）

**优点**：
- ✅ 配置随项目提交到版本控制
- ✅ 团队成员克隆项目后自动使用相同镜像源
- ✅ 不同项目可以使用不同的镜像源
- ✅ 适合团队协作项目

**缺点**：
- ❌ 每个项目都需要配置
- ⚠️ 如果团队成员在不同地区，可能需要根据实际情况选择镜像源

---

### 2.3 项目根目录配置（uv.toml）

**适用场景**：希望为特定项目配置镜像源，但不想修改 `pyproject.toml`

**配置步骤**：

```bash
# 在项目根目录创建 uv.toml
cat > uv.toml << 'EOF'
[[index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true
EOF
```

**配置文件内容**：

```toml
# 项目根目录/uv.toml

[[index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true
```

**优点**：
- ✅ 项目级配置，不影响其他项目
- ✅ 不需要修改 `pyproject.toml`

**缺点**：
- ❌ 配置文件通常不提交到版本控制（需要手动添加到 `.gitignore`）
- ❌ 团队成员需要各自配置

**注意**：建议将 `uv.toml` 添加到 `.gitignore`，除非团队统一使用相同的镜像源。

---

### 2.4 使用工具自动配置

**适用场景**：希望使用工具快速配置，无需手动编辑配置文件

**安装配置工具**：

```bash
# 安装 pip-conf-mirror 工具
pip install pip-conf-mirror
```

**配置步骤**：

```bash
# 为 uv 设置镜像源（例如：阿里云）
pip-conf-mirror --uv aliyun

# 或设置为清华源
pip-conf-mirror --uv tsinghua

# 或设置为中科大源
pip-conf-mirror --uv ustc
```

**支持的镜像源**：
- `aliyun` - 阿里云镜像
- `tsinghua` - 清华大学镜像
- `ustc` - 中科大镜像
- `douban` - 豆瓣镜像
- `tencent` - 腾讯云镜像

**优点**：
- ✅ 快速配置，无需手动编辑文件
- ✅ 支持多种镜像源快速切换

**缺点**：
- ❌ 需要额外安装工具
- ❌ 工具可能不支持所有配置方式

---

## 3. 常用国内镜像源

### 清华大学镜像（推荐）

```toml
[[index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
default = true
```

**特点**：稳定、速度快、更新及时

### 阿里云镜像

```toml
[[index]]
url = "https://mirrors.aliyun.com/pypi/simple/"
default = true
```

**特点**：速度快、稳定性好

### 中科大镜像

```toml
[[index]]
url = "https://pypi.mirrors.ustc.edu.cn/simple/"
default = true
```

**特点**：教育网速度快

### 豆瓣镜像

```toml
[[index]]
url = "https://pypi.douban.com/simple/"
default = true
```

**特点**：速度快，但更新可能有延迟

### 腾讯云镜像

```toml
[[index]]
url = "https://mirrors.cloud.tencent.com/pypi/simple/"
default = true
```

**特点**：速度快、稳定性好

### 配置多个镜像源

**方式一：多个镜像源，第一个优先**

```toml
# 主镜像源（最高优先级）
[[index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

# 备用镜像源（如果主源没有包，会尝试此源）
[[index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"

# 保留 PyPI 作为最后备用（不设置 default = true）
```

**方式二：使用 default = true 替换 PyPI**

```toml
# 主镜像源
[[index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

# 备用镜像源（标记为 default，移到优先级列表末尾）
[[index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"
default = true  # 这会禁用默认 PyPI 索引
```

**方式三：显式指定包使用特定索引**

```toml
# 定义命名索引
[[tool.uv.index]]
name = "pytorch"
url = "https://download.pytorch.org/whl/cu121"
explicit = true  # 只用于显式指定的包

# 在 sources 中指定特定包使用此索引
[tool.uv.sources]
torch = { index = "pytorch" }
```

**索引策略**（可选配置）：

```toml
# 控制多索引解析策略
[tool.uv]
# first-index: 只使用第一个找到包的索引（默认，防止依赖混淆攻击）
# unsafe-first-match: 并发搜索所有索引，先耗尽第一个索引的版本
# unsafe-best-match: 并发搜索所有索引，选择最佳版本
index-strategy = "first-index"
```

---

## 3.1 多索引并行下载配置

### 关于并行下载的说明

**重要**：uv 的索引策略主要控制**解析时搜索哪个索引**，而不是从多个索引并行下载同一个包。出于安全考虑（防止依赖混淆攻击），uv 默认只从第一个包含该包的索引下载。

### 配置多索引并行搜索

虽然不能从多个索引并行下载同一个包，但可以配置 uv **并发搜索多个索引**，以提高解析速度：

**配置示例**：

```toml
# 配置多个镜像源
[[tool.uv.index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

[[tool.uv.index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"

[[tool.uv.index]]
name = "ustc"
url = "https://pypi.mirrors.ustc.edu.cn/simple/"

c
```

**索引策略说明**（根据 [uv 官方文档](https://docs.astral.sh/uv/reference/settings/#index-strategy)）：

1. **`first-index`**（默认，推荐）：
   - 只使用第一个找到包的索引
   - 防止依赖混淆攻击
   - 安全性最高

2. **`unsafe-first-match`**：
   - 并发搜索所有索引
   - 优先使用第一个索引的兼容版本
   - 如果第一个索引没有兼容版本，会尝试其他索引
   - ⚠️ 安全性较低，可能暴露于依赖混淆攻击

3. **`unsafe-best-match`**：
   - 并发搜索所有索引
   - 选择所有索引中的最佳版本
   - ⚠️ 安全性最低，可能暴露于依赖混淆攻击

### 配置并发下载数量

虽然不能从多个索引并行下载同一个包，但可以配置 uv 的并发下载数量，以提高整体下载速度：

```toml
[tool.uv]
# 配置并发下载数量（默认：50）
# 增加此值可以提高下载速度，但会增加网络和系统负载
concurrent-downloads = 50

# 配置并发构建数量（默认：CPU 核心数）
concurrent-builds = 4

# 配置并发安装数量（默认：CPU 核心数）
concurrent-installs = 4
```

**全局配置**（`~/.config/uv/uv.toml`）：

```toml
# 全局并发配置
concurrent-downloads = 50
concurrent-builds = 4
concurrent-installs = 4

# 多索引配置
[[index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

[[index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"

# 索引策略
index-strategy = "unsafe-first-match"
```

**环境变量配置**：

```bash
# 设置并发下载数量
export UV_CONCURRENT_DOWNLOADS=50

# 设置索引策略
export UV_INDEX_STRATEGY=unsafe-first-match

# 设置并发构建数量
export UV_CONCURRENT_BUILDS=4
```

### 性能优化建议

**场景一：提高解析速度（推荐配置）**

```toml
# 配置多个镜像源
[[tool.uv.index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

[[tool.uv.index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"

# 并发搜索所有索引（提高解析速度）
[tool.uv]
index-strategy = "unsafe-first-match"
concurrent-downloads = 50
```

**场景二：提高下载速度（网络良好时）**

```toml
[tool.uv]
# 增加并发下载数量
concurrent-downloads = 100  # 根据网络带宽调整
concurrent-builds = 8       # 根据 CPU 核心数调整
concurrent-installs = 8      # 根据 CPU 核心数调整
```

**场景三：网络受限环境（企业代理等）**

```toml
[tool.uv]
# 减少并发数量，避免连接失败
concurrent-downloads = 4    # 或更小
concurrent-builds = 2
concurrent-installs = 2
```

### 注意事项

1. **安全性**：
   - ⚠️ `unsafe-first-match` 和 `unsafe-best-match` 策略会降低安全性
   - ⚠️ 可能暴露于依赖混淆攻击（攻击者可能在备用索引上传恶意包）
   - ✅ 推荐使用 `first-index` 策略（默认）

2. **性能**：
   - ✅ 增加 `concurrent-downloads` 可以提高下载速度
   - ⚠️ 过高的并发数可能导致网络拥塞或连接失败
   - ✅ 建议根据网络带宽和系统性能调整

3. **索引选择**：
   - uv 默认只从第一个包含该包的索引下载
   - 多索引配置主要用于**备用**和**提高解析速度**
   - 不能实现从多个索引并行下载同一个包

---

## 4. 配置优先级

### 配置文件优先级

uv 会按以下优先级查找配置（根据 [uv 官方文档](https://docs.astral.sh/uv/concepts/configuration-files/)）：

1. **项目根目录的 `uv.toml`**（最高优先级）
2. **项目根目录的 `pyproject.toml` 中的 `[[tool.uv.index]]`**
3. **全局配置文件 `~/.config/uv/uv.toml`**（Linux/macOS）或 `%APPDATA%\uv\uv.toml`（Windows）
4. **默认 PyPI 源**（最低优先级，除非被 `default = true` 禁用）

### 索引优先级

在同一个配置文件中，索引的优先级规则（根据 [uv 官方文档](https://docs.astral.sh/uv/reference/settings/#index)）：

1. **定义顺序**：索引按照定义的顺序考虑，第一个定义的索引具有最高优先级
2. **`default = true` 的影响**：
   - 如果索引标记为 `default = true`，会被移到优先级列表的末尾
   - 同时会禁用默认的 PyPI 索引
3. **`explicit = true` 的影响**：只用于通过 `[tool.uv.sources]` 显式指定的包

**示例**：
```toml
# 索引 1：最高优先级（如果包含包，优先使用）
[[tool.uv.index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

# 索引 2：如果索引 1 没有包，会尝试此索引
[[tool.uv.index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"

# 索引 3：如果设置 default = true，会被移到末尾，并禁用 PyPI
# [[tool.uv.index]]
# name = "backup"
# url = "https://backup.example.com/simple/"
# default = true
```

---

## 5. 验证配置

### 检查配置文件

```bash
# 查看全局配置文件
cat ~/.config/uv/uv.toml

# 查看项目根目录配置文件
cat uv.toml
cat pyproject.toml | grep -A 3 "tool.uv"
```

### 测试安装包

```bash
# 测试安装包（应该从配置的镜像源下载）
uv pip install requests

# 查看安装信息（可以看到使用的镜像源）
uv pip install -v requests
```

### 查看 uv 配置信息

```bash
# 查看 uv 缓存目录
uv cache dir

# 查看已安装的包
uv pip list
```

---

## 6. 常见问题

### Q1: 配置后仍然从 PyPI 下载？

**A**: 检查配置文件的优先级：
1. 确认配置文件路径正确
2. 确认配置文件格式正确（TOML 格式）
3. 检查是否有更高优先级的配置覆盖了当前配置

### Q2: 如何临时使用不同的镜像源？

**A**: 可以使用环境变量或命令行参数：

```bash
# 使用环境变量（如果支持）
export UV_INDEX_URL="https://mirrors.aliyun.com/pypi/simple/"
uv pip install requests

# 或使用命令行参数（如果支持）
uv pip install --index-url https://mirrors.aliyun.com/pypi/simple/ requests
```

### Q3: 团队协作时应该使用哪种配置方式？

**A**: 推荐使用 `pyproject.toml` 配置：
- ✅ 配置随项目提交到版本控制
- ✅ 团队成员克隆项目后自动使用相同镜像源
- ✅ 便于统一管理

### Q4: 如何切换镜像源？

**A**: 编辑对应的配置文件，修改 `url` 字段：

```bash
# 编辑全局配置
vim ~/.config/uv/uv.toml

# 或编辑项目配置
vim pyproject.toml
```

### Q5: 配置多个镜像源时如何选择？

**A**: 根据 [uv 官方文档](https://docs.astral.sh/uv/reference/settings/#index)：
- 索引按照定义的顺序考虑，**第一个定义的索引具有最高优先级**
- 如果设置 `default = true`，该索引会被移到优先级列表的末尾，并禁用默认的 PyPI 索引
- 默认情况下，uv 只考虑第一个包含给定包的索引（`index-strategy = "first-index"`），这可以防止依赖混淆攻击
- 如果需要搜索所有索引，可以设置 `index-strategy = "unsafe-first-match"` 或 `"unsafe-best-match"`（注意：这会降低安全性）

**推荐配置**：
```toml
# 主镜像源（最高优先级）
[[tool.uv.index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

# 备用镜像源
[[tool.uv.index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"
```

### Q6: Windows 系统配置文件在哪里？

**A**: Windows 系统的全局配置文件位置：
- `%APPDATA%\uv\uv.toml`
- 通常对应：`C:\Users\<用户名>\AppData\Roaming\uv\uv.toml`

### Q7: 可以设置多个源并行下载吗？

**A**: uv 的索引机制有以下特点：

1. **不能从多个索引并行下载同一个包**：
   - 出于安全考虑（防止依赖混淆攻击），uv 默认只从第一个包含该包的索引下载
   - 这是设计上的安全特性

2. **可以并发搜索多个索引**：
   - 使用 `index-strategy = "unsafe-first-match"` 或 `"unsafe-best-match"` 可以并发搜索所有索引
   - 这可以提高**解析速度**，但不能实现并行下载同一个包

3. **可以配置并发下载数量**：
   - 通过 `concurrent-downloads` 配置可以同时下载多个不同的包
   - 默认值为 50，可以根据网络情况调整

**推荐配置**（提高整体性能）：

```toml
# 配置多个镜像源（备用）
[[tool.uv.index]]
name = "tsinghua"
url = "https://pypi.tuna.tsinghua.edu.cn/simple/"

[[tool.uv.index]]
name = "aliyun"
url = "https://mirrors.aliyun.com/pypi/simple/"

# 并发搜索索引（提高解析速度）
[tool.uv]
index-strategy = "unsafe-first-match"  # 或 "unsafe-best-match"
concurrent-downloads = 50              # 根据网络调整
```

**注意**：`unsafe-*` 策略会降低安全性，建议仅在信任的环境中使用。

---

## 参考资源

- [uv 官方文档 - Settings Reference](https://docs.astral.sh/uv/reference/settings/) - 完整的配置选项参考
- [uv 官方文档 - 配置](https://docs.astral.sh/uv/concepts/configuration-files/) - 配置文件概念和位置
- [uv 官方文档 - 索引配置](https://docs.astral.sh/uv/concepts/indexes/) - 包索引详细说明
- [uv 官方文档 - index 设置](https://docs.astral.sh/uv/reference/settings/#index) - index 配置选项
- [uv 官方文档 - index-strategy 设置](https://docs.astral.sh/uv/reference/settings/#index-strategy) - 索引策略配置
- [uv 官方文档 - concurrent-downloads 设置](https://docs.astral.sh/uv/reference/settings/#concurrent-downloads) - 并发下载配置
- [清华大学 PyPI 镜像使用帮助](https://mirrors.tuna.tsinghua.edu.cn/help/pypi/)
- [阿里云 PyPI 镜像使用帮助](https://developer.aliyun.com/mirror/pypi)

---

## 7. 重要提示

### 关于 `default = true` 的说明

根据 [uv 官方文档](https://docs.astral.sh/uv/reference/settings/#index)：

> If an index is marked as `default = true`, it will be moved to the end of the prioritized list, such that it is given the lowest priority when resolving packages. Additionally, marking an index as default will disable the PyPI default index.

**这意味着**：
- ⚠️ 设置 `default = true` 会**禁用默认的 PyPI 索引**
- ⚠️ 设置 `default = true` 的索引会被移到优先级列表的**末尾**（最低优先级）
- ✅ 如果希望完全使用国内镜像源，设置 `default = true`
- ✅ 如果希望保留 PyPI 作为备用，**不要设置 `default = true`**

### 关于已弃用的配置选项

根据 [uv 官方文档](https://docs.astral.sh/uv/reference/settings/#index-url)：
- ⚠️ `index-url` 和 `extra-index-url` 已被标记为 **deprecated**
- ✅ **推荐使用** `[[tool.uv.index]]` 或 `[[index]]` 配置

---

**最后更新**：2025年01月08日  
**参考版本**：基于 uv 官方文档（2025年11月14日）
