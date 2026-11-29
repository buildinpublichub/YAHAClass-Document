# 实战 3：Google Maps AI 深度行程规划器

## 配置参数

- **预设（Preset）**：`Google Maps`
- **模型（Model）**：`Gemini 4 Neon`（免费用户可用 `Gemini 4 Hydrogen`）
- **模式（Mode）**：`Max`
- **权限与密钥**：构建中途弹窗建议选右侧 **获取完整使用权限**（需绑结算账号，自带每月免费额度）；生成后填入 `GOOGLE_MAPS_API_KEY` 并点 Apply。

---

## 步骤 A · 创建应用的提示词（英文原版 · 推荐直接复制）

```text
Build an interactive AI trip planner powered by Google Maps.
Let the user describe their trip length, starting city, interests, dislikes, and preferred travel mode (walking, transit, driving, cycling, or let AI decide).
Generate a complete day-by-day itinerary displayed both as a clean brochure panel and on an interactive Google Map with color-coded days, numbered stops in order, connected route lines, and estimated travel time between every stop, including transitions from one day to the next.
All UI text should be in Simplified Chinese.
```

## 提示词（中文对照版）

```text
基于 Google Maps 开发一个交互式 AI 行程规划器。
让用户输入行程天数、出发/目的城市、旅行兴趣、希望避开的内容，以及偏好出行方式（步行、公共交通、驾车、骑行或由 AI 决定）。
生成完整的逐日行程，左侧以清晰的手账面板展示，右侧在交互式 Google 地图上按天分色标注、按顺序给站点编号、连线展示路线，并标出相邻站点及跨日衔接的预计通勤耗时。
所有界面文字请使用简体中文。
```

---

## 步骤 B · 视频同款实测表单（东京 5 天建筑与光影行程）

应用生成并连接 Google Maps API Key 后，在左侧表单填入以下内容即可复现视频中的 5 天东京 + 镰仓行程：

- **出发 / 目的城市**：`东京（不介意坐新干线去周边城市）`
- **行程天数**：`5 天`
- **旅行兴趣与偏爱**：`特色建筑、精品咖啡馆、城市夜景，高质感、路线顺畅的深度行程`
- **希望避开的内容**：`人挤人的购物商场`
- **偏好出行方式**：`AI 决定` → 点击 **生成专属行程手册**

---

## 安全与排错小贴士

- **保护 API Key**：千万不要把 `GOOGLE_MAPS_API_KEY` 明文泄露到录屏、截图或公开代码库；公开分享应用前，请务必在 Google Cloud 控制台为该 Key 设置 **每日调用配额上限** 与 **域名来源限制**。
- **若遇到反复弹窗误报缺 Key**：检查项目代码里的 `.env.example` 文件，如存在多余占位行可根据界面提示配置环境变量或移除异常示例行后重新加载。
