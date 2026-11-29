# Google AI Studio 新版全流程实操（2026）· 提示词与测试模板

> 配套视频：**YAHA学堂**《Google AI Studio 彻底变了！零代码做看板、原生安卓 App 与地图应用（Gemini 4 全流程教程）》  
> 工具入口：[Google AI Studio](https://aistudio.google.com/)（进入左侧 **Build** 模式）

本仓库整理了视频中演示的 **4 套完整提示词（英文原版 + 中文对照版）**、**Google Sheets 测试账单表（CSV）** 以及 **Google Tasks 测试待办清单**，方便你一键复制、直接复现。

---

## 📂 文件目录

```text
google-ai-studio-tutorial-2026/
├── README.md                                  # 总览、模型速查表与一键复制区
├── prompts/
│   ├── 01-google-sheets-invoice-dashboard.md  # 实战 1：Google Sheets 双向同步收款看板
│   ├── 02-android-team-time-clock.md          # 实战 2：带登录与 Firebase 的原生安卓打卡 App
│   ├── 03-google-maps-trip-planner.md         # 实战 3：Google Maps AI 深度行程规划器
│   └── 04-google-tasks-3d-city.md             # 实战 4：Hydrogen vs Neon 同题对比 3D 任务城市
├── templates/
│   ├── invoices_sample.csv                    # 实战 1 测试客户账单表（直接导入 Google Sheets）
│   └── google_tasks_sample.md                 # 实战 4 测试待办清单（6 条含逾期/未到期任务）
└── LICENSE
```

---

## 🧠 Gemini 4 四款元素模型怎么选？

在 AI Studio Build 模式右上角 **Settings** 中可切换模型：

| 模型 | 定位 | 价格 / 门槛 | 适用场景 |
| --- | --- | --- | --- |
| **Gemini 4 Hydrogen** | 快速日常 | **完全免费** | 零成本做出可用工具、快速验证想法 |
| **Gemini 4 Neon** | 均衡主力 · UI 强 | Gemini 付费订阅 | 本期主力模型，界面颜值高、动效细腻 |
| **Gemini 4 Argon** | 偏后端逻辑与推理 | 付费订阅 | 数据逻辑重、后端流程复杂的项目 |
| **Gemini 4 Carbon** | 旗舰模型 | Google AI Ultra | 大型复杂多模块项目 |

> **实测结论（实战 4 同题盲测）**：底层功能、数据同步和业务逻辑方面，免费版 **Hydrogen** 和付费版 **Neon** 几乎一致；**Neon** 真正拉开差距的是视觉质感、光影粒子与交互动画。只想零成本做可用工具，免费版 Hydrogen 完全够用。

---

## 📋 4 套提示词一键复制

> **提示词使用小贴士**：Google AI Studio Build 模式对**英文提示词**理解最稳、界面与代码报错率最低。下面所有英文提示词末尾均已加上简体中文界面指令（`All UI text should be in Simplified Chinese.`），既保稳定又出全中文界面；如需修改需求，可对照下方的中文版调整后再发送。

### 实战 1：Google Sheets 双向同步收款看板

- **预设**：`Google Sheets` ｜ **模型**：`Gemini 4 Neon`（免费可用 `Hydrogen`）｜ **模式**：`Max`
- **测试数据**：[templates/invoices_sample.csv](templates/invoices_sample.csv)（先导入 Google Sheets，步骤见 [详细指南](prompts/01-google-sheets-invoice-dashboard.md)）

**英文原版（推荐直接复制）：**
```text
Turn my connected Google Sheet of client invoices into a clean, modern interactive dashboard of invoice cards focused on the total amount of money still owed.
At the top, show a prominent summary header with total unpaid balance, total overdue amount, and count of overdue invoices, plus a sheet selector so I can switch between different spreadsheets.
Each card should display the client name, project name, amount, due date, and status. Automatically highlight overdue unpaid invoices in red.
When I click an unpaid invoice card, stamp it with a bold "PAID" stamp animation, immediately recalculate the remaining unpaid balance, and sync the status change back to the Google Sheet.
Keep full two-way sync: if I edit a status or add a new row directly inside Google Sheets, the dashboard updates automatically.
All UI text should be in Simplified Chinese.
```

<details>
<summary>展开中文对照版提示词</summary>

```text
把我关联的客户账单 Google 表格变成一个简洁现代的交互式卡片看板，重点突出当前仍未收回的总金额。
顶部展示醒目的汇总栏，包括待收总金额、已逾期总金额、逾期账单笔数，并提供表格切换下拉框，方便切换不同的电子表格。
每张卡片显示客户名、项目名、金额、到期日和付款状态，自动将逾期未付账单标红高亮。
点击未付账单卡片时，触发醒目的“已付（PAID）”印章动画，立即重算剩余待收总额，并将状态同步写回原 Google 表格。
保持完整双向同步：如果在 Google 表格里直接修改状态或新增一行，看板也会自动刷新。
所有界面文字请使用简体中文。
```

</details>

---

### 实战 2：小团队考勤打卡原生安卓 App

- **预设**：`Build an Android app` ｜ **模型**：`Gemini 4 Neon`（免费可用 `Hydrogen`）｜ **模式**：`Default`
- **依赖服务**：生成中途按提示一键启用 **Firebase Firestore**（自动配好 Google 登录与实时数据库）
- **详细指南与分发方式**：[prompts/02-android-team-time-clock.md](prompts/02-android-team-time-clock.md)

**英文原版（推荐直接复制）：**
```text
Build a clean native Android time clock app for a small team using Google Sign-In and Firebase Firestore.
Every team member signs in with their Google account and gets one big, unmistakable button on the home screen: tap to start shift, tap again to end shift. While on the clock, show a large live ticking timer that keeps tracking accurately even if the app runs in the background.
Include a "My Hours" tab showing personal shift history and total hours worked.
Make the first user (or app creator account) the Manager, with an extra "Team" tab visible only to managers. In the Team tab, the manager can see who is currently clocked in live, remotely clock out any team member, set each person's hourly rate, and automatically calculate how much is owed to each person.
All UI text should be in Simplified Chinese.
```

<details>
<summary>展开中文对照版 + 进阶补一句（添加暂停/继续键）</summary>

**中文对照版：**
```text
使用 Google 登录和 Firebase Firestore，为小团队开发一个简洁的原生安卓考勤打卡 App。
每位成员用 Google 账号登录，首页只放一个超大醒目的按钮：点一下开始上班，再点一下下班结束。上班计时期间显示大号实时跳动计时器，App 切到后台也能准确持续计时。
包含“我的工时”标签页，展示个人打卡历史与累计工时。
将首位登录用户（或应用创建者账号）设为管理员，额外显示仅管理员可见的“团队”标签页。管理员可以在“团队”页实时查看谁正在上班、远程帮成员下班签退、为每人设置时薪，并自动计算应付工资。
所有界面文字请使用简体中文。
```

**验收后追加功能（添加午休暂停/恢复键）：**
```text
Add a Pause / Resume Shift button next to the Stop Shift button so team members can log lunch breaks.
```

</details>

---

### 实战 3：Google Maps AI 深度行程规划器

- **预设**：`Google Maps` ｜ **模型**：`Gemini 4 Neon` ｜ **模式**：`Max`
- **授权与密钥**：弹窗选右侧**获取完整使用权限**（含每月免费额度），生成后填入 `GOOGLE_MAPS_API_KEY` 并点 Apply（详见 [详细指南与实测表单](prompts/03-google-maps-trip-planner.md)）

**英文原版（推荐直接复制）：**
```text
Build an interactive AI trip planner powered by Google Maps.
Let the user describe their trip length, starting city, interests, dislikes, and preferred travel mode (walking, transit, driving, cycling, or let AI decide).
Generate a complete day-by-day itinerary displayed both as a clean brochure panel and on an interactive Google Map with color-coded days, numbered stops in order, connected route lines, and estimated travel time between every stop, including transitions from one day to the next.
All UI text should be in Simplified Chinese.
```

<details>
<summary>展开中文对照版 + 视频同款「东京 5 日」实测表单</summary>

**中文对照版：**
```text
基于 Google Maps 开发一个交互式 AI 行程规划器。
让用户输入行程天数、出发/目的城市、旅行兴趣、希望避开的内容，以及偏好出行方式（步行、公共交通、驾车、骑行或由 AI 决定）。
生成完整的逐日行程，左侧以清晰的手账面板展示，右侧在交互式 Google 地图上按天分色标注、按顺序给站点编号、连线展示路线，并标出相邻站点及跨日衔接的预计通勤耗时。
所有界面文字请使用简体中文。
```

**视频同款测试表单（东京 5 天）：**
- **出发 / 目的城市**：`东京（不介意坐新干线去周边城市）`
- **行程天数**：`5 天`
- **旅行兴趣与偏爱**：`特色建筑、精品咖啡馆、城市夜景，高质感、路线顺畅的深度行程`
- **希望避开的内容**：`人挤人的购物商场`
- **偏好出行方式**：`AI 决定`

</details>

---

### 实战 4：Hydrogen（免费）vs Neon（付费）——3D 任务成长城市

- **预设**：`Google Tasks` ｜ **模型**：开两个窗口分别选 `Hydrogen` 和 `Neon` ｜ **模式**：`Default`
- **测试待办清单**：[templates/google_tasks_sample.md](templates/google_tasks_sample.md)（详见 [详细指南](prompts/04-google-tasks-3d-city.md)）

**两条窗口粘贴完全一致的提示词（推荐直接复制）：**
```text
Build an interactive 3D city that grows as I complete my real Google Tasks.
Sync two-way with my Google Tasks list. Every incomplete task appears as an empty city plot with a small sign showing the task title.
Overdue tasks have a dark storm cloud hovering above their plot with subtle rain or lightning.
When I check off a task (either by clicking its plot or from a sidebar task list), a 3D building smoothly rises on that plot—the longer the task had been waiting, the taller and grander the building becomes, and the update syncs back to Google Tasks.
Include smooth orbit camera controls, clean lighting, and a Simplified Chinese interface.
```

<details>
<summary>展开中文对照版提示词</summary>

```text
做一个会随着我完成真实 Google Tasks 而不断成长的交互式 3D 城市。
与我的 Google Tasks 列表双向同步：每项未完成的待办显示为一块插着标题牌的空地；已逾期的任务空地上方飘着带微雨或闪电的乌云。
当我勾选完成一项任务（点击空地或侧边栏列表均可），地块上会平滑升起一栋 3D 大楼——任务拖延越久，大楼越高越宏伟，同时把完成状态同步回 Google Tasks。
包含顺滑的 360° 轨道视角控制、干净的光影效果，并使用简体中文界面。
```

</details>

---

## 📊 测试数据导入指南

### 1. Google Sheets 测试账单表（实战 1）

1. 打开 [`templates/invoices_sample.csv`](templates/invoices_sample.csv) 下载文件（或直接复制下方表格）。
2. 浏览器访问 [`sheets.new`](https://sheets.new) 新建空白表格，命名为 `客户账单测试表`。
3. 点击菜单 **文件 → 导入 → 上传**，导入 `invoices_sample.csv`（选“替换当前工作表”）即可。

| Client | Project | Amount_USD | Due_Date | Status |
| --- | --- | ---: | --- | --- |
| 星辰咖啡 Starlight Coffee | 品牌视觉与菜单设计 | 1800 | 2026-11-10 | Unpaid |
| 微光设计 Glimmer Studio | 官网落地页制作 | 3200 | 2026-11-18 | Unpaid |
| 拾光茶饮 Dew Tea | 短视频宣传片剪辑 | 1500 | 2026-12-05 | Unpaid |
| 蓝鲸科技 BlueWhale Tech | 产品介绍动画 | 4500 | 2026-11-01 | Paid |
| 晨曦烘焙 Dawn Bakery | 门店宣传海报套装 | 950 | 2026-11-12 | Paid |

> 提示：测试时请确保有 1–2 条 `Unpaid` 账单的 `Due_Date` 早于你当天的日期，这样一进看板就能看到红色逾期高亮效果。

### 2. Google Tasks 测试待办清单（实战 4）

前往 [tasks.google.com](https://tasks.google.com) 新建列表 `AI Studio 测试`，按 [`templates/google_tasks_sample.md`](templates/google_tasks_sample.md) 填入 6 条任务（3 条已逾期 + 3 条未到期），即可立刻看到雷雨云与普通空地对比效果。

---

## ⚠️ 常见避坑与安全提醒

1. **Google 登录提示“未验证应用”**：自己刚生成的应用授权 Google Sheets / Tasks 时会出现此提示，属于正常现象，点击“高级 → 继续前往”即可。
2. **保护好 Google Maps API Key**：绝对不要把 API Key 截图外泄或提交到公开仓库；如果准备公开发布地图应用，务必先在 Google Cloud 控制台配置 **API 调用配额上限（Quota）** 与 **HTTP 来源限制**。
3. **没有安卓手机也能做安卓 App**：Mac / Windows 的 Chrome 内置**云端安卓模拟器**，直接就能点按调试；有安卓手机时，开启「开发者选项 → USB 调试」后插线点顶部 **Install** 即可跳过 Android Studio 直装真机。
4. **内部发给同事免上架**：在安卓机安装 **Files by Google** → 应用 → 找到刚装的 App → 右侧三点菜单选 **分享**，直接通过邮件或聊天工具发 APK 即可。

---

## ⏱ 视频章节时间轴

- `0:00` 开场：一句话能做出什么？
- `0:09` Gemini 4 四款新模型怎么选？（Hydrogen / Neon / Argon / Carbon）
- `1:02` 实战 1：Google Sheets 双向同步收款看板（Plan / Default / Max 模式）
- `2:57` 实战 2：带登录和 Firebase 的原生安卓打卡 App（MacBook 云端模拟器）
- `4:39` 实战 3：Google Maps AI 深度行程规划器（东京 5 日实测）
- `6:45` 实战 4：免费 Hydrogen vs 付费 Neon 同题实测（3D 任务城市）
- `8:19` 安卓 App 验收算薪（实测 8 小时零掉线）+ 免上架分享与 Google Play 发布
- `9:31` 总结与结尾

---

## 💡 参考与致谢

本期视频实操结构参考了 [Your AI Workflow](https://www.youtube.com/watch?v=qILbkkGhzWE) 的英文教程，并结合中文使用场景与 MacBook 环境进行了重新设计与本地化演示。

如果这份资料对你有帮助，欢迎给仓库点个 **Star ⭐**，也欢迎订阅 YouTube 频道 **YAHA学堂**！
