# 实战 4：Hydrogen（免费）vs Neon（付费）——3D 任务成长城市

## 配置参数

- **预设（Preset）**：`Google Tasks`
- **模型（Model）**：同时打开两个浏览器窗口，分别选择 `Gemini 4 Hydrogen`（免费）和 `Gemini 4 Neon`（付费）
- **模式（Mode）**：`Default`
- **测试待办清单**：[`../templates/google_tasks_sample.md`](../templates/google_tasks_sample.md)

---

## 两条窗口粘贴完全一致的提示词（英文原版 · 推荐直接复制）

```text
Build an interactive 3D city that grows as I complete my real Google Tasks.
Sync two-way with my Google Tasks list. Every incomplete task appears as an empty city plot with a small sign showing the task title.
Overdue tasks have a dark storm cloud hovering above their plot with subtle rain or lightning.
When I check off a task (either by clicking its plot or from a sidebar task list), a 3D building smoothly rises on that plot—the longer the task had been waiting, the taller and grander the building becomes, and the update syncs back to Google Tasks.
Include smooth orbit camera controls, clean lighting, and a Simplified Chinese interface.
```

## 提示词（中文对照版）

```text
做一个会随着我完成真实 Google Tasks 而不断成长的交互式 3D 城市。
与我的 Google Tasks 列表双向同步：每项未完成的待办显示为一块插着标题牌的空地；已逾期的任务空地上方飘着带微雨或闪电的乌云。
当我勾选完成一项任务（点击空地或侧边栏列表均可），地块上会平滑升起一栋 3D 大楼——任务拖延越久，大楼越高越宏伟，同时把完成状态同步回 Google Tasks。
包含顺滑的 360° 轨道视角控制、干净的光影效果，并使用简体中文界面。
```

---

## 实测对比总结

| 对比维度 | Gemini 4 Hydrogen（免费） | Gemini 4 Neon（付费） |
| --- | --- | --- |
| 生成速度 | 更快，通常率先跑完 | 略慢一点 |
| 核心功能与 Tasks 双向同步 | 完整可用，勾选即同步 | 完整可用，勾选即同步 |
| 3D 质感与交互动效 | 材质与光影偏素 | 天空光影、雨滴粒子、建楼弹出动画与视角旋转更精致顺滑 |
| 推荐人群 | 想零成本做出实用工具的绝大多数人 | 对界面颜值与细腻动效有较高要求的人 |
