# Google Antigravity 零基础完整教程 · 配套实战资料包

本仓库包含 **Google Antigravity（桌面端 App v2.42 + 命令行 `agy` CLI 1.6 + Gemini Helium）** 完整实操教程的全部配套文件、Prompt 速查清单、零风险全局中文回复规则与零外部依赖参考成品（**SubTracker 个人订阅与日常开支仪表盘**）。

---

## 目录结构

| 文件 / 目录 | 说明 |
| :--- | :--- |
| [`sample-subscriptions.csv`](./sample-subscriptions.csv) | 实操演示同款测试账单（7 条活跃订阅 + 1 条暂停订阅，月费 `$121.21` / 年费 `$1454.51`） |
| [`AGENTS-zh-reply.md`](./AGENTS-zh-reply.md) | 零风险全局中文回复规则（无需改包汉化，可复制写入 `~/.gemini/AGENTS.md`） |
| [`prompts.md`](./prompts.md) | 全片第 2–6 关完整实操 Prompt 与 `agy` CLI 命令速查清单 |
| [`reference-sub-tracker/`](./reference-sub-tracker/) | 完整可运行的参考成品（纯 HTML/CSS/JS 零依赖 + 单元测试 + 项目级 `AGENTS.md` + 自定义 Skill `.agents/skills/sub-audit/SKILL.md`） |

---

## 快速开始

### 1. 跟着教程从零搭建（推荐）
1. 点击本页右上角 **Code → Download ZIP** 下载并解压，或执行 `git clone` 克隆到本地。
2. 新建一个空白文件夹（如 `sub-tracker`），在 **Antigravity App** 左侧 **Projects** 中导入该空目录。
3. 打开 [`prompts.md`](./prompts.md)，按章节顺序复制指令（从 `/learn` 全局中文规则 → `/grill-me` → `/plan` → `/browser` → `/swarm` → `/learn` 沉淀技能 → `/automation` → `agy` CLI）逐步实操。
4. 演练到第 4 关 `/swarm` 扩充功能时，将 [`sample-subscriptions.csv`](./sample-subscriptions.csv) 拖入你的项目目录即可。

### 2. 直接运行参考成品与单元测试
```bash
cd reference-sub-tracker

# 运行零依赖单元测试
node test_logic.js

# 启动本地预览（浏览器访问 http://localhost:8765）
python3 -m http.server 8765
```

### 3. 测试 Antigravity CLI（`agy`）无头沙盒巡检
```bash
# macOS / Linux 安装 CLI
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Windows PowerShell 安装 CLI
irm https://antigravity.google/cli/install.ps1 | iex

# 在项目目录内执行只读沙盒审计（输出 JSON）
cd reference-sub-tracker
agy -p "检查当前项目里 logic.js 的金额换算逻辑和 README.md 说明是否一致，只用中文简要输出结果，不要修改任何文件。" --model gemini-helium-medium --sandbox --output-format json --print-timeout 2m
```

---

## 官方直达链接

- 官方下载页：<https://antigravity.google/download>
- 官方文档总览（Overview）：<https://antigravity.google/docs/overview/>
- 官方核心功能（Features）：<https://antigravity.google/docs/features/>
- 官方斜杠命令大全（Slash Commands）：<https://antigravity.google/docs/slash-commands/>
- 官方进阶指南（Learn）：<https://antigravity.google/docs/learn/>
- Web 远程控台：<https://antigravity.google.com>
- Google 账号国家/地区关联表单：<https://policies.google.com/country-association-form>

---

## 版本说明
- 实测环境参考：Antigravity App `v2.42.0`、Antigravity CLI `1.6.0`、Gemini Helium / Gemini 4 Neon / Orchestrator（2026 年 12 月）。
- 所有示例数据均为虚拟测试订阅，不含任何真实账号或隐私信息。
