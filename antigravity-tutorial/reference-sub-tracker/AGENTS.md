# SubTracker 项目规范（AGENTS.md）

## 沟通与输出语言
- 所有对话、实现计划（Implementation Plan）、任务清单与总结说明，统一使用简体中文（或按你的偏好改为繁体中文）。
- 界面上的功能按钮、表单标签、分类名称一律使用自然中文，保留品牌专有名词原名（如 Google AI Pro、iCloud+）。

## 技术与工程底线
- 保持零外部依赖：纯 HTML + CSS + 原生 JavaScript，不引入 CDN、不安装 npm 第三方框架。
- 金额换算口径固定：月付按 `amount` 计入月开销、`amount * 12` 计入年开销；年付按 `amount / 12` 计入月开销、`amount` 计入年开销；状态为 `paused` 的订阅不计入活跃月度/年度总开销。
- 修改计算逻辑或页面功能后，必须运行 `node test_logic.js` 验证全部断言通过，并在浏览器检查零控制台报错。
