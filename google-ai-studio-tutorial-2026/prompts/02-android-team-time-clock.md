# 实战 2：小团队考勤打卡原生安卓 App

## 配置参数

- **预设（Preset）**：`Build an Android app`
- **模型（Model）**：`Gemini 4 Neon`（免费用户可用 `Gemini 4 Hydrogen`）
- **模式（Mode）**：`Default`（安卓预设提供 `Default` 与 `Plan` 两档）
- **后台服务**：构建中途按提示一键启用 **Firebase Firestore**

---

## 提示词（英文原版 · 推荐直接复制）

```text
Build a clean native Android time clock app for a small team using Google Sign-In and Firebase Firestore.
Every team member signs in with their Google account and gets one big, unmistakable button on the home screen: tap to start shift, tap again to end shift. While on the clock, show a large live ticking timer that keeps tracking accurately even if the app runs in the background.
Include a "My Hours" tab showing personal shift history and total hours worked.
Make the first user (or app creator account) the Manager, with an extra "Team" tab visible only to managers. In the Team tab, the manager can see who is currently clocked in live, remotely clock out any team member, set each person's hourly rate, and automatically calculate how much is owed to each person.
All UI text should be in Simplified Chinese.
```

## 提示词（中文对照版）

```text
使用 Google 登录和 Firebase Firestore，为小团队开发一个简洁的原生安卓考勤打卡 App。
每位成员用 Google 账号登录，首页只放一个超大醒目的按钮：点一下开始上班，再点一下下班结束。上班计时期间显示大号实时跳动计时器，App 切到后台也能准确持续计时。
包含“我的工时”标签页，展示个人打卡历史与累计工时。
将首位登录用户（或应用创建者账号）设为管理员，额外显示仅管理员可见的“团队”标签页。管理员可以在“团队”页实时查看谁正在上班、远程帮成员下班签退、为每人设置时薪，并自动计算应付工资。
所有界面文字请使用简体中文。
```

## 可选追加一句（补上“暂停/继续”按钮）

如果你希望员工午休时能暂停计时，生成完成后直接在对话框追加这一句即可：

```text
Add a Pause / Resume Shift button next to the Stop Shift button so team members can log lunch breaks.
```

---

## 体验、安装与分发方式

1. **无手机体验（浏览器云端模拟器）**：生成后直接在 AI Studio 右侧云端安卓模拟器里点击登录、切管理员/员工账号、启动计时，无需安装 Android Studio。
2. **USB 直装安卓真机（WebUSB）**：安卓手机开启「开发者选项 → USB 调试」后用数据线连电脑，在 Chrome 点击 AI Studio 顶部 **Install** 即可直接装进手机。
3. **小团队内部免上架分发**：在安卓手机装一个 **Files by Google** → 打开「应用（Apps）」→ 找到刚装的 App → 点击右侧三点选 **分享（Share）**，即可把安装包通过邮件或聊天软件发给同事。
4. **公开发布到 Google Play**：点击 AI Studio 顶部 **Publish**，按官方向导逐步完成发布配置。
