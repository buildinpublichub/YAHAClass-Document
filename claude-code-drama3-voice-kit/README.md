# Claude Code 台湾腔情绪语音 Hook 套件（Fish Audio Drama 3）

通过 **3 个轻量配置文件**（零第三方 Python 依赖，仅用标准库），让 Claude Code 根据每次任务的实际成败，自主编写中文半角方括号舞台指令 `[...]` 与自然台湾腔口语，并调用 **Fish Audio Drama 3 API** 带情绪朗读出来——修完 Bug 会松一口气、测试挂掉直接叹气、弹出权限确认框时焦急提醒你。

- 🐟 体验 Fish Audio Drama 3 API：https://fish.audio/?fpr=yahaclass
- 💬 加入 Fish Audio 官方 Discord 社区交流：https://discord.gg/9R8S8m8zHH
- 🔑 创建 Scoped 限权 API Key：https://fish.audio/app/api-keys/
- 📖 Drama 3 官方文档：https://docs.fish.audio/features/text-to-speech/drama-3
- ⏱️ 流式时间戳接口文档：https://docs.fish.audio/api-reference/endpoint/openapi-v1/text-to-speech-stream-with-timestamps
- 🤗 开源权重（Open Weight）：https://huggingface.co/fishaudio/drama-3

---

## 文件结构

```text
claude-code-drama3-voice-kit/
├── CLAUDE.md                    # 约定 Claude 每次回复末行输出 VOICE: [中文舞台指令] 台湾腔口语
├── .claude/
│   ├── settings.json            # 绑定 Stop（回复完成）与 Notification（需人工确认）两个 Hooks
│   └── hooks/
│       ├── speak.py             # 提取 VOICE 行调用 Fish Audio Drama 3 API，断网自动回退 macOS Meijia
│       └── karaoke.py           # 调用流式时间戳接口，随人声逐字同步打印终端输出
├── tag-lab.sh                   # 标签实验室脚本（0–6 号对照案例）
├── cart.py                      # 演示用微型购物车（故意埋有 9 折算成 -900 的 Bug）
├── test_cart.py                 # 配套单元测试（用于让 Claude Code 实战修 Bug）
└── README.md
```

> **运行环境**：macOS（播放音频使用系统自带 `afplay`，断网/无 Key 回退使用 `say -v Meijia`），Python 3.9+，Claude Code CLI。

---

## 1 分钟快速上手

### 第一步：创建 Scoped 限权 API Key（推荐安全做法）

1. 打开 [Fish Audio API Keys](https://fish.audio/app/api-keys/) 点击 **Create API Key**。
2. 权限选择 **Scoped → Custom**，只勾选 **Text to Speech**，设置过期时间（如 30 天）和 **Daily Limit（例如 `$5`）**。
3. 将密钥写入仅本人可读的本地私密文件（不要放进代码仓库）：

```bash
mkdir -p ~/.config/fish-audio
printf '%s\n' 'YOUR_FISH_AUDIO_API_KEY' > ~/.config/fish-audio/key
chmod 600 ~/.config/fish-audio/key
ls -l ~/.config/fish-audio/key
```

确认权限输出为 `-rw-------` 即可。（也可以通过环境变量 `FISH_API_KEY` 传入。）

### 第二步：确保钩子脚本具备可执行权限

```bash
chmod +x .claude/hooks/speak.py .claude/hooks/karaoke.py tag-lab.sh
```

### 第三步：体验演练项目（或直接复制到你自己的仓库）

1. 先运行演示单元测试，查看故意埋下的折扣 Bug：

```bash
python3 -m unittest
```

2. 以 `default` 权限模式启动 Claude Code（**避坑**：`auto` 模式不会弹出权限框，因此不会触发 `Notification` 语音提醒）：

```bash
claude --permission-mode default
```

首次进入含 Hooks 的目录时，Claude Code 会弹出安全信任确认，选择信任即可。

3. 让 Claude Code 修复测试：

```text
请帮我跑一下单元测试，把失败的 Bug 修好，修完后再跑一遍测试确认全部通过。
```

- 需要你确认编辑/执行权限时 → 自动播放台湾腔焦急提醒；
- 修复完成并回复后 → 自动按回复末尾的 `VOICE:` 行情绪演出来。

> 如果想接入你自己的项目，只需把本目录的 `CLAUDE.md` 与 `.claude/` 复制到你的项目根目录即可。

---

## 标签实验室（`tag-lab.sh 0–6`）

直接运行 `sh tag-lab.sh <编号>`，体验同一句话在不同模式与标签位置下的差异：

| 命令 | 演示内容 |
|---|---|
| `sh tag-lab.sh 0` | macOS 自带台湾国语 `say -v Meijia`（机械音对照） |
| `sh tag-lab.sh 5` | Fish Audio Drama 3 台湾女生音色，**不加**任何情绪标签 |
| `sh tag-lab.sh 6` | Fish Audio Drama 3 + 两条中文舞台指令 `[覺得好笑，輕聲搖頭]` / `[鬆了口氣，開心]` |
| `sh tag-lab.sh 1` | `[輕聲耳語]` 放句首（句号后音量自然回升） |
| `sh tag-lab.sh 2` | `[輕聲耳語]` 放句中（后半句转耳语） |
| `sh tag-lab.sh 3` | 中文舞台指令跨语言导演日语台词 |
| `sh tag-lab.sh 4` | 流式时间戳同步逐字打印 + `[深嘆一口氣]` 真实停顿 |

---

## 常用自定义玩法（环境变量与配置）

- **切换音色（`FISH_VOICE_ID`）**：默认音色为官网台湾女声 `e855dc04a51f48549b484e41c4d4d4cc`（`台湾女生`），可一键切为台湾男声 `a71c7dc48a9f4dc3b69df54f63769d63`（`台湾男kol`）或任意 Fish Audio 32 位 `reference_id`：

```bash
FISH_VOICE_ID=a71c7dc48a9f4dc3b69df54f63769d63 sh tag-lab.sh 6
```

- **自定义权限提醒词（`VOICE_NOTIFY`）**：

```bash
VOICE_NOTIFY="[急切，帶點焦慮，湊近提醒] Hey. I need you for a second." claude --permission-mode default
```

- **切英文回复但保留中文舞台指令**：在 `CLAUDE.md` 末尾加一行：

```markdown
- Speak the dialogue in English, while keeping the `[...]` stage directions in Chinese.
```

- **保存每次生成的 MP3 备份（`VOICE_KEEP_DIR`）**：

```bash
VOICE_KEEP_DIR=~/Desktop/voice-clips claude --permission-mode default
```

- **离线/调试开关**：
  - `FLAT_VOICE=1`：跳过 API，强制回退 macOS `Meijia`；
  - `VOICE_DRY_RUN=1`：只记录提取的 `VOICE:` 文本到 `$TMPDIR/claude-voice.log`，不调用 API；
  - `NO_PLAY=1`：只生成 MP3 不自动播放。
