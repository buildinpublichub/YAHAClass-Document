# 实战 1：Google Sheets 双向同步收款看板

## 配置参数

- **预设（Preset）**：`Google Sheets`
- **模型（Model）**：`Gemini 4 Neon`（免费用户可用 `Gemini 4 Hydrogen`）
- **模式（Mode）**：`Max`
- **测试表格**：[`../templates/invoices_sample.csv`](../templates/invoices_sample.csv)

---

## 提示词（英文原版 · 推荐直接复制）

```text
Turn my connected Google Sheet of client invoices into a clean, modern interactive dashboard of invoice cards focused on the total amount of money still owed.
At the top, show a prominent summary header with total unpaid balance, total overdue amount, and count of overdue invoices, plus a sheet selector so I can switch between different spreadsheets.
Each card should display the client name, project name, amount, due date, and status. Automatically highlight overdue unpaid invoices in red.
When I click an unpaid invoice card, stamp it with a bold "PAID" stamp animation, immediately recalculate the remaining unpaid balance, and sync the status change back to the Google Sheet.
Keep full two-way sync: if I edit a status or add a new row directly inside Google Sheets, the dashboard updates automatically.
All UI text should be in Simplified Chinese.
```

## 提示词（中文对照版）

```text
把我关联的客户账单 Google 表格变成一个简洁现代的交互式卡片看板，重点突出当前仍未收回的总金额。
顶部展示醒目的汇总栏，包括待收总金额、已逾期总金额、逾期账单笔数，并提供表格切换下拉框，方便切换不同的电子表格。
每张卡片显示客户名、项目名、金额、到期日和付款状态，自动将逾期未付账单标红高亮。
点击未付账单卡片时，触发醒目的“已付（PAID）”印章动画，立即重算剩余待收总额，并将状态同步写回原 Google 表格。
保持完整双向同步：如果在 Google 表格里直接修改状态或新增一行，看板也会自动刷新。
所有界面文字请使用简体中文。
```

---

## 操作步骤

1. 打开 [`sheets.new`](https://sheets.new) 新建表格，导入 [`../templates/invoices_sample.csv`](../templates/invoices_sample.csv)（确保至少 1–2 行 `Unpaid` 的 `Due_Date` 早于今天，方便演示逾期标红）。
2. 打开 [Google AI Studio](https://aistudio.google.com/) → 左侧 **Build** → 预设栏切换找到 **Google Sheets**。
3. 粘贴上方提示词，将模式拉到 **Max** 并发送。
4. 首次接入 Google Sheets 弹出授权窗口时，点击允许访问你的 Google 账号。
5. 生成完成后展开全屏，用同一 Google 账号登录（若提示未验证应用，点继续即可）。
6. **双向同步验证**：
   - 在原 Google 表格中把一笔 `Unpaid` 改为 `Paid`，并新增一行 `5000` 的未付账单 → 切回看板确认总额重算、新卡片出现。
   - 在看板直接点击新卡片盖上 **PAID** 印章 → 切回 Google 表格确认该行状态已自动变为 `Paid`。
7. 退出全屏点右上角 **Share**，可指定分享给团队成员或发布到公网（默认带 Google 登录数据隔离）。
