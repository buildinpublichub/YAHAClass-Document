# SubTracker — 个人订阅与日常开支仪表盘

零外部依赖的本地个人订阅管理工具（纯 HTML + CSS + JavaScript），用于追踪月付/年付订阅、即将续费提醒与分类开支统计。

## 本地运行
```bash
python3 -m http.server 8765
```
然后打开 `http://localhost:8765`。

## 单元测试
```bash
node test_logic.js
```

## 费用换算规则
- 仅统计状态为 `active` 的订阅，`paused` 不计入活跃总开销。
- 月付订阅：月开销 = `amount`，年开销 = `amount * 12`。
- 年付订阅：月开销 = `amount / 12`，年开销 = `amount`。
