# 网络修复工具 NetRepair

> 面向 Windows 的网络诊断与逐项修复桌面工具 · PySide6 / QFluentWidgets 界面

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows&logoColor=white)](https://www.microsoft.com/windows)
![Code version](https://img.shields.io/badge/code%20version-1.5.0-2ea043)

**NetRepair** 是面向 Windows 10/11 x64 的网络诊断与修复桌面程序。它把系统网络检查与修复操作呈现在图形界面中，供用户先查看诊断结果、再选择要执行的项目。诊断结果是线索，不保证能识别所有网络故障；命令成功也不证明网络已经恢复。

仓库当前代码版本为 `1.5.0`。下方说明另列了一个**未发布的维护分支**；它不构成新版本或稳定版发布。程序本体在本机运行，但启动后会自动尝试读取网卡信息并查询公网 IP，同时启动版本检查；诊断时还会发起网络探测。详情见「网络访问与数据安全」。

---

## ✨ 功能特性

- **17 项可选择的修复操作**，用于常见的本机网络配置问题；项目清单和默认勾选项以当前代码为准：
  - 默认勾选（8 项）：刷新 DNS 缓存、清理 ARP/NetBIOS 缓存、修复网络系统服务、重置 Winsock、重置 TCP/IP 协议栈、修复默认网关、恢复 DNS 自动获取、重置浏览器代理
  - 默认不勾选（9 项）：修复 Internet 选项、优化 TCP 全局参数、重置 Hosts 文件、重启网络适配器、重置 Windows 防火墙、清理路由表残留、DNS 改为公共 DNS、修复代理客户端 DNS、修正多网卡出口优先级；运行前请逐项确认。
- **13 项网络诊断**：检查本地适配器、IP、网关、DNS、代理及连通性等信息；其中部分项目会向外部地址发起 DNS、HTTP 或 socket 探测。结果可能受防火墙、代理、网络策略和探测目标影响。
- **代理环境专项诊断**：逐台验证网卡上配置的 DNS 是否真的响应、检测「跃点相同的多条默认路由」（双网卡出口摇摆）、检查 Clash Verge / Mihomo Party 的 DNS 覆写与引导 DNS 配置。针对的是「代理客户端所有节点都超时，但本机其实有网」这类故障。
- **日志与部分配置备份**：应用记录操作步骤和系统命令输出；部分改动可生成配置备份。备份不覆盖所有操作，也不保证每类备份都能在应用内一键还原。
- **Fluent Design 界面**：基于 QFluentWidgets 的 Windows 11 风格，支持 Mica 云母背景、亚克力侧边栏、明暗主题自适应、5 套主题色。
- **网卡信息面板**：集中查看本地 IPv4、子网掩码、网关、DNS、DHCP、MAC、链路速度与公网 IP，支持多网卡切换，排障时一眼掌握当前配置。
- **版本检查**：启动时检查 GitHub 最新 Release；也可在「关于」页手动检查。单文件打包版可能提供应用内更新；源码与 onedir 模式需按提示查看 Releases。离线或 GitHub 不可达时无法检查或下载更新。
- **预构建包**：Releases 提供单文件 exe 和 onedir 压缩包，无需另行安装 Python。源码运行或自行打包则需要下文的 Python 与依赖。

> **风险提示**：修复会修改 Windows 网络配置，可能导致短暂断网、清除自定义设置，或需要重启。请先阅读所选项目的说明并自行评估；“默认勾选”不是诊断结果，也不是备份成功的证明。

---

## 📦 更新日志

### 未发布维护分支（2026-12-02，基于 v1.5.0）
- TCP/IP 重置逐步判定命令输出和返回码；显示完整步骤输出，明确失败或权限不足时不再把结果报告为成功，并在权限不足时停止后续协议栈命令。
- 健康、无明确建议或失败的诊断不会恢复默认勾选；批量与单项修复均先显示确认信息。
- 诊断或修复运行时禁用当前修复页的选择和操作；日志页支持长路径换行和复制，修复结果可查看步骤详情。
- 新增 TCP/IP 离线回归测试及独立测试运行器。运行器使用临时数据并阻止系统命令、网络连接、注册表写入和提权入口；本维护分支没有增加版本号、Release 或稳定版承诺。

### v1.5.0（2026-11-17）
- **新增「网卡信息」页面**：一眼查看本地 IPv4 / 子网掩码 / 默认网关 / DNS / DHCP / MAC / 链路速度 / 状态；支持多网卡切换、手动刷新、公网 IP 显示（获取失败不阻塞）。
- 中文网卡名正确显示（PowerShell 输出走 base64 规避编码回退乱码）。
- 采集在后台线程执行，启动后自动采集一次。

### v1.4.1（2026-11-17）
- **修复应用内更新的 8 项安全缺陷**（4 项高危）：关窗时 QThread 崩溃、损坏/0 字节 exe 覆盖原程序、onedir 版只换 exe 导致新旧依赖混用、替换脚本失败静默且回滚不可靠。
- 另修复：预发布版误自动安装、临时目录多实例踩踏、进程退出未校验即替换、版本号位数不等比较错误。
- 替换失败现在会写日志并在界面弹出可见错误，不再"退出后什么都没发生"。

### v1.4.0（2026-11-17）
- **应用内一键更新**：发现新版本后点「立即更新」，自动下载新版 exe、在退出后台替换文件并重启，无需再跳转 GitHub。下载带进度提示、完成后校验文件大小；替换前自动备份旧 exe，覆盖失败会回滚，绝不损坏原程序。
- 源码运行（`python main.py`）时仍引导去 GitHub 手动下载，避免误替换 python.exe。

### v1.3.1（2026-11-16）
- **新增检查更新**：启动时静默检查 GitHub 最新 Release，发现新版本才弹提示；关于页也有「检查更新」按钮可手动触发。检查失败静默跳过，不打扰排障。
- **修复 3 处误报**：netsh 打印「完成!」但仍返回非 0 时不再误报重置失败；网关诊断区分 DHCP 未下发与网线松动；DNS 检测区分「无响应」与「有响应但解析失败」，消除自相矛盾文案。
- 起因是一次真实排障反馈：IPv4「无网络访问权限」、自动获取 IP 失败，工具却把「重置 IP 协议栈」报成失败。详见 PR #2。

### v1.3.0（2026-10-22）
- **新增 3 项修复**：DNS 改为公共 DNS、修复代理客户端 DNS（Clash Verge / Mihomo Party）、修正多网卡出口优先级。
- **新增 3 项诊断**：DNS 服务器可用性（逐台探测，定位是哪一台不响应）、多网卡出口（跃点相同导致出口摇摆）、代理客户端 DNS（覆写关闭 / 引导 DNS 不可达）。
- 起因是一次真实排障：校园网下发的 DNS 整台挂掉，而 Clash Verge 的 DNS 覆写是关闭的，
  mihomo 只能用系统 DNS 解析节点域名，界面上表现为「所有节点 Timeout」，
  用户误判为「校园网封了代理」。新诊断能直接把这条链路指出来。
- 新增 `netfix/proxydns.py`：网卡 DNS 枚举、逐台探测、默认路由解析、客户端配置读写。

### v1.2.0（2026-08-19）
- **修复「双击无窗口」**：PyInstaller onefile 对中文 exe 文件名不兼容 + `--uac-admin` 提权清单与 Qt 窗口初始化冲突，两者叠加导致程序静默退出。改为 ASCII 文件名 `NetRepair.exe`、不内嵌提权清单（需要时右键以管理员身份运行）。
- **启动提速约 3 倍**：程序图标去白底从运行时（纯 Python 逐像素，约 1.2s）移至构建期（PIL+numpy），新增 `gen_icon_b64.py`。
- **新增快速目录版**：`python build.py --onedir` 生成免解压目录版，启动约 2-3 秒（单文件版约 5-6 秒）。
- **崩溃不再静默**：新增 SEH 原生崩溃过滤器（弹窗 + 写 `%TEMP%/NetRepair_crash.log`）、Qt 消息钩子、启动逐步诊断日志（`%TEMP%/NetRepair_diag.log`）。
- 不再排除任何 PySide6 模块（体积换 100% 兼容）。

### v1.1.0（2026-08-06）
- 首个公开发布版本：14 项修复 + 10 项双路诊断 + 备份还原 + Fluent Design 界面。

---

## 🖼️ 软件截图

以下截图随 v1.5.0 代码提供，未在本维护分支重新生成；因此不展示分支中新增的界面文案和日志布局。

| 关于页 | 运行日志 | 诊断页 |
|---|---|---|
| ![关于](shots/fluent-about.png) | ![运行日志](shots/fluent-repair-log.png) | ![诊断](shots/fluent-diagnose.png) |

| 备份页 | 首页 |
|---|---|
| ![备份](shots/fluent-backup.png) | ![首页](shots/fluent-index.png) |

---

## 🚀 安装与运行

### 环境要求

| 项 | 要求 |
|---|---|
| 操作系统 | Windows 10 / 11（x64，项目目标平台；未公布逐版本兼容矩阵） |
| Python | 源码运行需要 Python；仓库未声明正式最低版本。本轮离线回归使用 Python 3.13.5 |
| 运行依赖 | `requirements.txt` 中的 PySide6 与 PySide6-Fluent-Widgets；文件还列有 PyInstaller、Pillow 构建依赖 |
| 权限 | 程序不自动提权；部分系统级修复需要管理员权限，权限不足时可能失败 |

依赖使用 `>=` 版本范围而不是锁定版本。不同 Python、Qt、Windows 构建和安全软件环境可能产生不同结果；仓库没有覆盖这些组合的正式支持矩阵。

### 方式一：从源码运行（推荐给开发者）

```powershell
# 克隆仓库
git clone https://github.com/cv-superding/NetRepair.git
cd NetRepair

# 创建虚拟环境并安装仓库列出的依赖
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 启动应用；普通权限可运行，部分修复项目可能因权限不足而失败
.\.venv\Scripts\python.exe main.py
```

### 方式二：直接下载 exe（推荐给普通用户）

前往 [Releases](https://github.com/cv-superding/NetRepair/releases) 查看正式发行包。核对版本与发布说明后再下载；截至本次 README 更新，最新正式版为 v1.5.0：

- `NetRepair-v1.5.0.exe`（单文件版，方便分享）
- `NetRepair-v1.5.0-onedir.zip`（目录版，启动更快，约 2-3 秒）

单文件版下载后直接运行；onedir 版先解压并保留整个目录。两种预构建包都不需要另外安装 Python。程序不会自动提权；需要管理员权限的修复请先确认项目风险，再由用户自行选择是否以管理员身份启动。

### 打包为独立 exe（开发者）

```bash
# 从项目依赖清单安装运行与构建依赖
python -m pip install -r requirements.txt

# 一键打包（生成 dist/NetRepair.exe 单文件版）
python build.py

# 或打包快速启动的目录版（免解压，启动 ~2s；生成 dist/NetRepair/ 文件夹）
python build.py --onedir
```

打包脚本生成 ASCII 文件名 `NetRepair.exe`。构建脚本不添加 UAC 管理员清单，启动时不会自动触发系统提权提示。当前构建脚本面向 Windows；未在本维护分支重新构建或发布 exe。

---

## 📖 使用指南

程序启动后分为六个页面：

1. **一键修复**：列出修复项目及风险说明。新启动时有 8 项按代码配置为默认勾选；请先检查选择，不要把默认值当作故障诊断。
2. **网络诊断**：运行当前列出的 13 项诊断；异常项目可能提供修复建议。点击“仅诊断并勾选”也会运行诊断，但不会执行修复。
3. **网卡信息**：读取本机网络适配器信息；刷新公网 IP 时会请求外部 IP 查询服务。
4. **运行日志**：查看执行记录，复制内容、停止跟随最新输出、清空页面显示或打开日志目录。清空显示不等于删除日志文件。
5. **备份还原**：查看配置备份。Hosts 文件与系统代理备份支持应用内还原；防火墙策略导出为 `.wfw`，需由用户另行导入。其他备份类型未必能从此页自动恢复。
6. **关于**：版本与联系信息、外观设置、数据目录、许可及使用须知。

> **谨慎操作**：重置 Hosts 会移除自定义映射；重置防火墙会移除自定义规则；清理路由、重置 DNS/代理或重启网卡也可能影响现有网络。具体影响和是否生成备份以所选操作及其结果为准，不要假设所有项目都可撤销。

### 诊断、修复与结果说明

- 「仅诊断并勾选」不执行修复，也不修改网络配置，但会发起网络探测；没有明确修复建议或诊断失败时清空勾选，不恢复默认修复项。
- 「修复选中项」与「单独修复」均需确认后执行。修复可能修改网络设置或造成短暂断网；仅部分配置支持自动备份/还原，不能把修复确认当作备份成功证明。
- TCP/IP 重置区分完成输出、明确失败、权限不足和超时。子步骤失败不会再记作成功；非零返回码仅在有明确完成标记且无失败提示时保留兼容判定，原始返回码与完整输出写入运行日志。
- 「需重启」与「执行成功」是不同信息。部分失败也可能已有配置生效；重启后应重新诊断，不能仅凭命令完成认定网络已恢复。本程序不自动提权。
- 修复/诊断期间锁定当前修复页的勾选与操作；可通过「查看运行日志」追踪详情。日志支持自动换行、复制全部，以及取消「跟随最新日志」后停留阅读。

### 用户设置与默认值

下表来自当前源码；“默认勾选”仅是启动时的初始界面选择，并不代表检测到故障。主题与数据目录值通过当前用户的 Qt `QSettings` 保存。

| 设置 | 默认值 | 说明 |
|---|---|---|
| 修复项目 | 默认勾选：刷新 DNS 缓存、重置 Winsock、重置 TCP/IP、重置浏览器代理、修复默认网关、恢复 DNS 自动获取、清理 ARP/NetBIOS 缓存、修复网络服务 | 其余项目默认不勾选；运行前请逐项检查。 |
| 主题（`theme`） | 自动（索引 `0`） | 在「关于」页可选自动、浅色或深色。 |
| 主题色（`accent`） | 经典蓝（`#0078D4`，索引 `0`） | 也可选石墨青、鸢尾紫、松林绿或落日橙。 |
| 数据目录（`dataDir`） | 空值，即使用 `%ProgramData%\NetRepairTool` | 日志放在 `logs`，备份放在 `backups`。可在「关于 → 数据目录」选择自定义基目录；修改路径不会搬移旧文件。 |

应用没有公开的网络设置配置文件或版本锁定文件；源码运行依赖请查看 `requirements.txt`。源码还识别以下仅用于调试的环境变量；它们不会禁用程序的联网检查，不建议作为日常配置：

| 环境变量 | 默认值 | 设为 `1` 时 |
|---|---|---|
| `NETREPAIR_MICA` | 未设置（关闭） | 尝试启用 Mica 窗口背景。 |
| `NETREPAIR_SMOKE` | 未设置（关闭） | 在显示主界面前创建 Qt 图形环境检查子进程。 |
| `NETREPAIR_DIAG` | 未设置（关闭） | 约 1.5 秒后自动关闭应用，供启动诊断使用。 |

如需恢复默认数据目录，可在「关于」页恢复默认路径。

---

## 🗂️ 项目结构

```
NetRepair/
├── main.py                 # 程序入口：启动 GUI + 崩溃诊断（SEH/日志），不自动提权
├── build.py                # 打包脚本：生成图标 / 版本信息 / 调用 PyInstaller（单文件或 --onedir）
├── gen_icon_b64.py         # 构建期图标预处理：去白底 → 内嵌透明 PNG（消除运行时像素循环，加速启动）
├── requirements.txt        # 运行与打包依赖
├── LICENSE                 # GPLv3 全文
├── assets/                 # 图标源图与构建产物（app-icon-source.png 入仓，*.ico/*.txt 为生成物）
├── netfix/                 # 核心包
│   ├── __init__.py         # 包元信息（名称/版本/作者/许可）
│   ├── sysutil.py          # 底层工具：命令执行、管理员判定、日志、备份目录
│   ├── engine.py           # 修复项目、步骤结果与部分备份/还原
│   ├── diagnose.py         # 13 项网络诊断（双路探测 + 病因结论）
│   ├── proxydns.py         # 代理环境专项：DNS 可用性 / 多出口 / 客户端配置
│   ├── icons.py            # 内嵌图标（base64，无需外部资源文件）
│   ├── theme.py            # 旧版自制界面的莫奈配色方案（当前 ui.py 基于 QFluentWidgets，未引用，保留备用）
│   ├── anim.py             # 旧版自制界面的悬停动效组件（当前未引用，保留备用）
│   └── ui.py               # PySide6 / QFluentWidgets 界面（6 个页面）
├── tests/                  # 自动化离线回归测试
│   ├── run_offline.py      # 设置临时数据目录并屏蔽真实系统操作的运行器
│   └── test_tcpip.py       # TCP/IP 命令结果与修复流程回归
├── shots/                  # 界面截图（用于 README）
```

---

## 🧩 技术架构

| 分层 | 说明 |
|---|---|
| **界面层 `ui.py`** | 使用 PySide6 与 QFluentWidgets `FluentWindow` 实现六个页面，并保存主题与数据目录设置。 |
| **业务层 `engine.py` / `diagnose.py`** | 实现网络诊断和修复项目；会读取系统信息、发起网络探测或执行系统命令。 |
| **支撑层 `sysutil.py`** | 管理员状态检查、系统命令执行与超时处理、日志及备份目录；程序不自动提权。 |
| **资源层 `icons.py`** | 程序图标以 base64 内嵌，解决单文件 exe 找不到外部资源的问题；透明通道由 `gen_icon_b64.py` 在**构建期**用 PIL+numpy 处理好，运行时只解码缩放（启动提速关键，约省 1.2s）。 |
| **打包 `build.py`** | 由 MJ 源图生成多尺寸 ICO 与版本信息；支持单文件（`python build.py`）与快速目录版（`python build.py --onedir`）；不内嵌 UAC 清单、不排除任何模块（体积换 100% 兼容）。 |

**交互原则**：诊断与修复分开操作，诊断可能提供建议，修复只执行经用户确认的勾选项目。诊断建议不保证完整，也不替代用户判断。

---

## 📝 日志与备份位置

| 类型 | 路径 |
|---|---|
| 运行日志 | `%ProgramData%\NetRepairTool\logs\` |
| 配置备份 | `%ProgramData%\NetRepairTool\backups\` |

可在「运行日志」页与「备份还原」页打开所在文件夹；在「关于 → 数据目录」更改保存根目录，应用立即切换到新位置，原有日志和备份不会自动迁移。日志或备份内容可能包含命令输出、适配器、IP、代理或配置相关信息，分享前请人工检查并移除隐私内容。

---

## 🌐 网络访问与数据安全

NetRepair 在本机读取系统网络配置并运行相应检查。以下源码路径会产生外部网络请求或探测；这意味着应用不是完全离线运行：

- 启动后约 0.6 秒，网卡信息页后台开始采集适配器信息并尝试获取公网 IP；该请求不要求用户先切换到网卡信息页。它依次尝试下面列出的服务，成功后即停止。
- 连通性检查会执行 DNS、ping、socket 和/或 HTTP 探测；HTTP 检查使用 Windows 连通性测试地址、`connect.rom.miui.com` 与 `www.baidu.com` 等目标。
- 公网 IP 查询按顺序尝试 `api.ipify.org`、`ipinfo.io/ip` 和 `www.icanhazip.com`；获取失败不等于本地网卡信息读取失败。
- 应用启动后会检查 GitHub 最新 Release；「关于」页可再次检查。下载更新仅在用户确认提示后进行；源码与 onedir 模式按提示打开 Releases。

这些服务及中间网络设备会按正常网络请求看到连接所需的来源 IP、时间和请求元数据。检查到的源码没有将本机日志主动上传的实现；但外部服务的数据处理由对应服务提供方决定，且离线回归测试不能证明所有运行环境的网络行为。不要把日志或配置备份直接公开分享。

---

## 🙏 设计参考（开源项目）

以下链接列为项目文档中的思路参考，不构成对其源码、图片、标识或许可证的引用授权。此次维护未引入第三方项目的代码或图片资产；这不代表完成了对整个历史代码库的来源审计。若要复用任一项目的内容，请先检查对应版本的正式许可证。

本项目在交互与实现上参考了以下优秀开源项目，在此致谢：

| 项目 | 可借鉴点 |
|------|---------|
| [AlexRabbit/Ultimate-Internet-Repair](https://github.com/AlexRabbit/Ultimate-Internet-Repair) | 29 步修复链、UAC manifest、`%ProgramData%` 日志落盘方案 |
| [scoggeshall/netsh-reset](https://github.com/scoggeshall/netsh-reset) | ARP/NetBIOS 缓存清理、防火墙与 WinHTTP 代理重置、带时间戳日志 |
| [JonathanAsf/internet-reset](https://github.com/JonathanAsf/internet-reset) | release/renew/registerdns + nbtstat 组合流程 |
| [dongsheng123132/Open365](https://github.com/dongsheng123132/Open365) | 「先诊断定位病因再做最小修复」的交互思路、连通性逐项亮灯 |

---

## ❓ 常见问题（FAQ）

**Q：为什么需要管理员权限？**
A：查看信息和多数诊断可以普通权限运行；重置协议栈、Hosts、防火墙或其他系统设置时，Windows 可能要求管理员权限。程序不会自动提权；权限不足会写入操作结果和日志。只有在了解所选修复后果时，才考虑由你手动以管理员身份启动。

**Q：修复后还是上不了网？**
A：命令成功不等于恢复联网。查看诊断结果和完整日志；如果界面提示需重启，保存工作后再自行决定何时重启。仍无法定位时，请由熟悉该网络的管理员检查网关、DNS、代理或上游网络。

**Q：会修改我的个人文件或上传数据吗？**
A：修复功能针对系统网络配置而非个人文档；日志与备份保存在本机。不过诊断和更新会按「网络访问与数据安全」所述联系外部服务。源码没有发现主动上传本地日志的实现，但请在分享日志/备份前先检查其中的路径、IP、代理和命令输出。

**Q：杀软误报怎么办？**
A：只从项目 [Releases](https://github.com/cv-superding/NetRepair/releases) 获取发布包；源码可供检查，但不能据此证明某个下载文件与源码一致或通过了安全认证。检查文件来源与安全产品的检测说明后再决定是否使用。

**Q：启动或检查更新失败怎么办？**
A：源码运行需要 Windows 和已安装的依赖；检查更新需要访问 GitHub，失败时可以直接访问 [Releases](https://github.com/cv-superding/NetRepair/releases)。如界面异常，可先从系统环境变量删除 `NETREPAIR_MICA`（若此前设置）并重新启动；运行日志位于 `%TEMP%\NetRepair_diag.log`。不同 Qt、显卡驱动和 Windows 环境的兼容性没有完整验证。

---

## 🤝 贡献指南

欢迎 Issue 与 Pull Request！

1. Fork 本仓库并克隆到本地。
2. 使用上方的 PowerShell 步骤创建虚拟环境并安装 `requirements.txt` 中的依赖。
3. 新建分支：`git checkout -b feature/your-feature`。
4. 运行离线回归并检查补丁：

   ```powershell
   python tests\run_offline.py
   git diff --check
   ```

   运行器把日志、备份和 Qt 设置指向系统临时目录，并阻止真实进程、网络连接、注册表写入和提权入口。测试用模拟返回值覆盖 TCP/IP 判定和修复界面流程；它们不测试真实 Windows 命令行为，也不代表真实网络修复已通过。`git diff --check` 检查当前工作区补丁的空白错误。

5. 发起 Pull Request，说明影响、风险及验证结果。提交新修改后，重复相关测试并检查完整差异。

---

## 🛠️ 故障排查

| 现象 | 建议检查 |
|---|---|
| 权限不足 / 操作失败 | 查看运行日志中的原始返回码和完整输出。程序不会自行提权；确认项目后再由用户决定是否以管理员身份重试。 |
| 诊断异常或结果不一致 | 网络探测会受代理、DNS、网络策略、防火墙及外部探测服务影响。把它当作线索，并与适配器状态和其他可信诊断交叉核对。 |
| 更新检查失败 | 检查本机到 GitHub 的访问；也可从 Releases 页面手动查看已有正式发行包。 |
| 需要查看或转移日志 | 在日志页打开日志目录；自定义数据路径只影响后续写入，不会迁移旧日志或备份。共享前请移除私密信息。 |
| Windows / Qt 启动异常 | 使用项目依赖清单中的 Qt 组件，并检查 `%TEMP%\NetRepair_diag.log`。不同 Windows 构建、图形驱动、分辨率和权限组合没有全部覆盖。 |

---

## ⚠️ 已知限制

- NetRepair 是 Windows 桌面程序；仓库没有正式的 Windows/Python/Qt 兼容矩阵，`requirements.txt` 也没有锁定依赖版本。
- 诊断只检查代码列出的项目；探测超时、目标阻断、代理差异和不同系统语言均可能影响判定。诊断不证明系统处于完整健康状态。
- 本次 TCP/IP 回归测试以替身命令验证结果判定与 UI 流程；真实 netsh / PowerShell 执行、管理员权限差异、网络恢复与重启后的行为均未在本维护分支的测试中验证。
- 只有部分设置会自动备份。Hosts 与系统代理备份可通过界面还原；防火墙 `.wfw` 需手动导入；不应把其他备份格式视为可一键恢复。
- 当前维护分支包含尚未发布的行为变化，不是正式 Release；请以 GitHub Releases 标注的发行版本为普通用户下载依据。

---

## 👤 作者与联系方式

**叶神鼬-丁**

- 邮箱：<2943629243@qq.com>
- GitHub：[@cv-superding](https://github.com/cv-superding)

使用中遇到问题、发现误报或有功能建议，欢迎邮件反馈。

---

## 📄 许可证

本项目代码按 **GNU General Public License v3 或更高版本** 授权；请以 [LICENSE](LICENSE) 和相关源码文件中的授权声明为准。

```
Copyright (C) 2026 叶神鼬-丁

This program is free software: you can redistribute it and/or modify it
under the terms of the GNU General Public License as published by the
Free Software Foundation, either version 3 of the License, or (at your
option) any later version.

This program is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY
or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.
```

项目代码采用仓库 [`LICENSE`](LICENSE) 所列的 GPLv3-or-later 授权。PySide6、PySide6-Fluent-Widgets、PyInstaller、Pillow 及随发布包分发的其他组件各有其适用的许可条款；在重新分发前，请阅读具体版本和发行包附带的许可文件。这里不替代法律意见。

---

## ⚠️ 免责声明

本软件按「原样」提供，作者不对因使用本软件造成的任何直接或间接损失负责。涉及系统级网络配置的修复存在一定风险，请在执行前确认已备份重要配置，并仅在理解相关操作后果的前提下使用。
