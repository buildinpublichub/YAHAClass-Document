# Pixel Buddy · Claude Code 像素小人

[English](README.md) | 简体中文

给 Claude Code 的输入框上方加一个会动的像素小人：等你下指令时，它会逐字说一些俏皮话；Claude 改代码、跑命令、上网时，它会做对应的动作；其余时间牵着小狗从左走到右；活干完了，它会给你一个大大的对勾。

![演示](docs/demo.gif)

> 非官方的粉丝作品，与 Anthropic 没有任何关联，也未获得其认可。Claude 是 Anthropic 的商标。

## 功能

- **待命时说话：** 小人旁边逐字打出一句话，每 8 秒换一句。默认有 56 句，包括"家人们谁懂啊，我在等需求""摸鱼中，随时可以被抓回来"这类网络梗，可以全部换成你自己的。
- **干活时做对应的动作：** Claude 每调用一个工具，小人就换一个动作：改文件时写代码，跑命令时敲终端，读文件时拿放大镜，上网时开浏览器，派子任务时召唤分身，其他工具时轮换工具图标，出错时抓虫子。每个动作至少停 3 秒，工具没跑完就一直做。
- **空闲时遛狗：** Claude 在思考、等模型回复时，小人牵着小狗从输入框最左边走到最右边，然后循环。不管窗口多宽，都是从头走到尾。
- **有结果时有反应：** 回答完弹出对勾，出错时出现小虫子，5 分钟没动静会戴上睡帽睡觉。
- **不影响 Claude 干活：** 动画出任何问题都会被忽略，不会卡住或拖慢你的提问和工具调用。
- **大小跟着字体走：** 动画按字符格计算，固定 3 行高，在 1080p 屏幕和 4K 屏幕上看起来一样大。

## 运行要求

| 项目 | 要求 |
|---|---|
| Claude Code | 支持插件 Mod 的版本，已在 **2.1.337** 测试通过 |
| 终端 | **Ghostty** 或 **kitty**（需要支持 kitty 图形协议，并能读取本机图片文件） |
| 系统 | macOS 或 Linux |

**不支持的终端：** iTerm2、macOS 自带的"终端"、VS Code 内置终端，以及在 tmux 里运行时。在这些环境下动画区域是一片空白，待命文字照常显示，Claude Code 的其他功能也都正常。

## 安装

在 **Ghostty 或 kitty** 里启动 Claude Code，在输入框里输入：

```
/plugin install pixel-buddy --marketplace buildinpublichub/pixel-buddy
```

接下来：
1. 问你 `Add marketplace?` 时，输入 `y`
2. 选择安装范围时，直接按回车，选 user，这样所有项目都会生效

看到 `Installed pixel-buddy. Plugin is now active.` 就装好了，输入框上方会马上出现小人。

也可以在命令行里安装：

```bash
claude plugin install pixel-buddy --marketplace buildinpublichub/pixel-buddy
```

### 不安装，先试用

```bash
git clone https://github.com/buildinpublichub/pixel-buddy.git
claude --plugin-dir ./pixel-buddy
```

### 不打开终端，先看效果

用浏览器打开仓库里的 `preview/index.html`，里面有模拟终端、自动演示和所有动画。

## 什么时候显示什么

| Claude 在做什么 | 输入框上方显示 |
|---|---|
| 等你下指令 | 小人 + 逐字打出的一句话，每 8 秒换一句 |
| 你刚发出问题 | 头顶冒出思考气泡，3 秒 |
| 改文件（Edit / Write） | 坐在电脑前写代码 |
| 跑命令（Bash） | 头顶的终端窗口在打字 |
| 读文件、搜代码（Read / Grep / Glob） | 拿着放大镜找 |
| 上网（WebSearch / WebFetch） | 旁边打开一个浏览器 |
| 派子任务（Agent） | 3 个小人手递手传任务卡片 |
| 其他工具 | 右边轮流弹出扳手、放大镜、终端、地球 |
| 工具出错 | 拿放大镜抓小虫子 |
| 干活中的其他时间（思考、等模型回复） | 小人牵着小狗从左走到右 |
| 回答完 | 弹出对勾，4 秒后回到待命 |
| 这一轮最后出错了 | 抓小虫子 |
| 5 分钟没动静 | 戴上睡帽睡觉，月亮和 zzz |

工具的动作至少显示 3 秒，工具还没跑完就一直显示，之后换回遛狗。

按 `Ctrl+X` 再按 `Ctrl+A` 可以把这个区域收起来，再按一次展开。

## 自定义待命时说的话

第一次运行时，会自动生成配置文件 **`~/.claude/pixel-buddy.json`**：

```json
{
  "idleMessages": ["等你发号施令～", "准备就绪，随时开工", "家人们谁懂啊，我在等需求"],
  "intervalSeconds": 8,
  "order": "random",
  "typewriter": true,
  "textColor": "#d97757",
  "font": "system",
  "textSize": 1.1
}
```

| 设置 | 作用 | 默认值 |
|---|---|---|
| `idleMessages` | 要轮播的句子，数量不限 | 56 句默认台词 |
| `intervalSeconds` | 每句停留几秒（至少 1） | `8` |
| `order` | `random` 随机，`sequence` 按顺序 | `random` |
| `typewriter` | `true` 逐字打出，`false` 整句直接出现 | `true` |
| `textColor` | 文字颜色：十六进制，或 `cyan`、`green` 这类颜色名 | `#d97757`（Claude 橙） |
| `font` | `system` 用系统字体（中文是苹方），字距自然；`terminal` 用终端字体 | `system` |
| `textSize` | 台词大小，是终端文字的几倍：`1` 一样大，`1.3` 大一些，范围 0.5–3（只对系统字体有效） | `1.1` |

- **改了马上生效：** 改完保存就行，不用重启。换下一句之前会重新读取，最多等一句的时间。
- **写错了也不怕：** 文件格式写坏了，比如少了个逗号，会继续用上一次正确的设置。
- **想恢复默认：** 删掉这个文件，重启 Claude Code 后会重新生成。
- **关于系统字体：** 终端里的中文固定占两格，用终端字体会显得字距很大，所以默认用系统字体把台词画成图片显示。这个功能只在 macOS 上可用，借助系统自带的 `osascript`；画好的图缓存在 `~/Library/Caches/pixel-buddy`。在其他系统上，或者画图失败时，会自动改用终端字体。
- **想用英文台词：** 仓库里的 `examples/pixel-buddy.en.json` 是一份英文版，直接覆盖过去就行：

  ```bash
  curl -o ~/.claude/pixel-buddy.json https://raw.githubusercontent.com/buildinpublichub/pixel-buddy/main/examples/pixel-buddy.en.json
  ```

## 常见问题

**动画区域是空白的？**
你的终端不支持显示图片。换成 Ghostty 或 kitty。在 tmux 里运行也会是空白。

**完全看不到小人，连空白区域都没有？**
1. 在 Claude Code 里输入 `/plugin`，确认 `pixel-buddy` 已安装并启用。
2. 退出 Claude Code 再重新打开。
3. 确认 Claude Code 是较新的版本：运行 `claude --version`。

**觉得太大或太小？**
动画固定 3 行高，跟着终端字号走。调整终端字号即可。

**会拖慢 Claude 吗？**
不会。动画在后台播放，每秒 30 帧，只是换一张很小的图片；所有状态切换都不等待，出错也会被直接忽略。

## 卸载

```bash
claude plugin uninstall pixel-buddy
rm ~/.claude/pixel-buddy.json   # 如果也想删掉台词配置
```

## 重新生成动画素材（给开发者）

`assets/` 里已经包含生成好的全部动画帧，普通用户不需要这一步。如果想换素材或调整排版：

```bash
pip install -r tools/requirements.txt          # 另外需要安装 ffmpeg
python3 tools/build_frames.py <MOV 动画文件夹> assets
python3 tools/build_scenes.py <MOV 动画文件夹> assets
python3 tools/build_walk.py assets
```

**必须按这个顺序运行。** 后两个脚本会在第一个的结果上，重新生成召唤分身、用工具和遛狗这三个动画。原始的 MOV 动画包不在这个仓库里。

## 项目结构

```
.claude-plugin/plugin.json       插件信息
.claude-plugin/marketplace.json  让仓库可以直接用一行命令安装
hooks/register.tsx               全部逻辑：状态切换、播放、遛狗、待命文字
assets/                          所有动画帧（PNG）和 frames.json
config.default.json              默认台词，首次运行时复制到 ~/.claude/pixel-buddy.json
examples/pixel-buddy.en.json     英文台词示例
preview/index.html               浏览器预览页
tools/                           生成动画素材的脚本
scripts/render-text.js           用 macOS 系统字体画待命台词
```

## 许可协议

[MIT](LICENSE)
