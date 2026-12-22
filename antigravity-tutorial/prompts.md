# Antigravity 完整教程实战 Prompt 速查包（方案 A：SubTracker）

配套文件：仓库根目录下的 `sample-subscriptions.csv`、`AGENTS-zh-reply.md`，以及完整参考成品目录 `reference-sub-tracker/`。

---

## 第 2 关｜中文化回复全局规则（可贴入对话执行 `/learn` 或直接写入 `~/.gemini/AGENTS.md`）
```text
/learn 请帮我整理并写入全局规则 ~/.gemini/AGENTS.md：以后所有对话说明、实施计划和总结都用中文输出，但界面按钮和命令名保留英文原文；每次给多个方案时，明确标出推荐选项和一句话理由。先给我看提案，确认后再写入。
```

### 2.7 安全护栏 Deny 规则（单条复制填入 Settings → Agent → Permissions）
```text
command(rm -rf)
```
```text
command(sudo)
```

---

## 第 3 关｜桌面端 0→1 核心工作流

### 3.1 用 `/grill-me` 先对齐需求（让 AI 反问选择题）
```text
/grill-me 我想在这个空文件夹里做一个纯本地运行的「个人订阅与日常开支仪表盘（SubTracker）」，零外部依赖（纯 HTML/CSS/JS），支持录入月付和年付订阅、自动折算每月和全年总支出、提醒未来 7 天即将续费的项目，并按分类统计占比。在动手写代码前，先逐条问我 3 到 4 个关键设计问题，别直接改文件。
```

### 3.2 用 `/plan` 生成可审阅的实施计划 Artifact
```text
/plan 根据我们刚才确认的需求，生成一份简洁的 Implementation Plan：拆出纯计算模块 logic.js、前端页面 index.html / style.css / app.js、单元测试 test_logic.js 和 README.md，明确每步怎么验证，不要直接开始写代码。
```

### 3.3 在 Implementation Plan Artifact 上划词添加行内批注（Comment）
- 选中样式或验收段落，添加批注：
```text
配色采用浅蓝灰底色 + 白色圆角卡片，不要渐变和阴影；顺手内置 4 条常见示例订阅方便首次打开直接预览。
```
- 然后发送：`应用我的批注并更新计划，确认没问题我就点 Proceed。`

### 3.4 初始化 Git 基准（在首版跑通后、打开内置浏览器前，在集成终端运行一次）
```bash
git init && git add . && git commit -m "Initial SubTracker v1"
```

### 3.5 用内置浏览器 `/browser` 自动验收
```text
/browser 请先在后台用 python3 -m http.server 8765 启动本地预览，打开 http://localhost:8765，检查页面排版、新增一条月付订阅确认月度与年度总额实时更新，并检查控制台零报错，给我截图汇报。
```

### 3.6 v2.42 浏览器元素选择器 `Add to Chat` 精调 UI
- 在右侧内置浏览器点击元素选择器选中顶部的「未来 7 天即将续费」卡片，点 **Add to Chat**，输入：
```text
把这张临近续费卡片改成醒目的暖黄色底托，并直接列出最近 2 项即将扣款的服务名称和日期。
```

---

## 第 4 关｜Slash Commands 与多智能体

### 4.1 `/swarm` 并行扩充功能 + `@verifier` 独立验收
```text
/swarm 请基于当前项目并行扩充两个功能并独立验收：
1. 让一个 worker 负责 CSV 导入/导出功能（兼容我文件夹里的 sample-subscriptions.csv，并加一个「载入示例数据」按钮；导入 CSV 或点击「载入示例数据」时覆盖替换当前列表，不要与旧 localStorage 叠加）；
2. 让另一个 worker 负责按计费周期（全部/月付/年付）和状态（全部/活跃/暂停）筛选，并优化分类月度占比条形图；
3. 配一个 @verifier 运行 node test_logic.js 并用浏览器实测导入 sample-subscriptions.csv 后的总额是否为月费 $121.21、年费 $1454.51，确认零报错后汇报。
```

### 4.2 Swarm 运行中途演示 `/btw`（不打断主线、不污染上下文）
```text
/btw logic.js 里 paused 状态的订阅目前是怎么处理的？只回答一句，别打断正在跑的 Swarm。
```

### 4.3 阶段完成后用 `/compact` 压缩上下文
```text
/compact 保留当前 SubTracker 的文件结构、金额换算口径和测试命令，接下来准备沉淀项目规范和自动化巡检。
```

### 4.4 App 专属 `/generative_ui` 一键出互动小组件
```text
/generative_ui 基于我文件夹里的 sample-subscriptions.csv，在侧边栏画一个可交互的「订阅省钱模拟器」小组件，让我通过开关勾选取消任意订阅，实时看到每月和每年能省下多少钱。
```

### 4.5 随时查官方最新文档 `/antigravity-guide`
```text
/antigravity-guide Antigravity App 的 Request Review、Auto 和 Turbo 三档权限有什么区别？分别什么时候开启终端沙盒？
```

---

## 第 5 关｜Rules、Skills、Plugins 与 24h 自动化

### 5.1 用 `/learn` 沉淀项目规范与可复用技能（Skill）
```text
/learn 请总结我们刚才搭建 SubTracker 的三条经验：1）保持纯 HTML/CSS/JS 零外部依赖；2）固定月付/年付折算口径且 paused 不计入活跃总额；3）每次修改完逻辑必须跑 node test_logic.js 验证。请帮我起草项目级 AGENTS.md 规则，并再封装一个名为 sub-audit 的项目技能（用于检查账单与 7 天续费提醒），先给我看提案，审批后再写入。
```

### 5.2 直接调用刚建好的自定义技能 `/sub-audit`
```text
/sub-audit 请只用 3 句话输出巡检结论，不要修改文件。
```

### 5.3 用 `/automation` 创建每周自动巡检任务
```text
/automation 每周一早上 9 点检查当前项目文件夹里的 sample-subscriptions.csv，列出未来 7 天内即将续费的活跃订阅和总金额，生成一份简明中文汇总 Artifact（只读检查，不要修改任何文件）。
```

---

## 第 6 关｜Antigravity CLI（`agy`）实操命令

```bash
# 1. 安装 Antigravity CLI
# macOS / Linux：
curl -fsSL https://antigravity.google/cli/install.sh | bash
# Windows PowerShell：
# irm https://antigravity.google/cli/install.ps1 | iex

# 2. 检查版本与登录态（与桌面端共享）
agy --version
agy login --status

# 3. 进入同一个项目目录启动交互式 TUI
cd ~/Desktop/sub-tracker
agy

# 4. CLI 必试命令（在 agy 内）
# Shift+Tab 切换执行模式（default / accept-edits / auto / plan）
# !node test_logic.js     （感叹号直接跑终端命令）
# /model                  （切换 Gemini Helium / Neon / Orchestrator）
# /context                （可视化 Token 占用网格）
# /usage                  （查看 5 小时 & 周额度）
# /sub-audit 请只用 3 句话输出巡检结论，不要修改文件。  （直接调用桌面端刚建的项目 Skill！）
# /diff                   （交互式查看代码改动，按 c 逐行留评；需先在 3.4 完成 git init）
# /rewind                 （一键回退上一轮改坏的操作）
# 按一次 Ctrl+D（空输入框）或连按两次 Ctrl+C 退出 agy（切勿连按两次 Ctrl+D）

# 5. CLI 无头自动化杀手锏（不进对话界面，单次沙盒执行并输出 JSON）
agy -p "检查当前项目里 logic.js 的金额换算逻辑和 README.md 说明是否一致，只用中文简要输出结果，不要修改任何文件。" --model gemini-helium-medium --sandbox --output-format json --print-timeout 2m

# 6. 下次回来秒续上次对话
agy -c
```
