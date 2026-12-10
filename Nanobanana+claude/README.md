# Nano Banana 3 + Claude Code：一张照片变 3D 滚动网站

视频配套素材。两个 Claude Code skill，免费使用。

| 文件夹 | 作用 |
|---|---|
| `.claude/skills/layered-site/` | 把对齐好的透明图层做成视差滚动网站（文字可以夹在图层之间） |
| `.claude/skills/nano-banana-3/` | 进阶：让 Claude Code 直接调用 Nano Banana 3 API（生成、改图、拆图层、透明背景、放大、分层 SVG） |
| `PROMPTS.md` | 视频里用到的所有提示词 |

`layered-site` 的部分设计原则（小幅视差、遮挡、手机单独构图、拒绝清单、交付前检查）参考了 Nate Herk 的 [ScrollCraft](https://github.com/nateherkai/scroll-craft)（MIT 许可）。想要更完整、更重的滚动网站流程，可以直接用 ScrollCraft。

## 用法（视频主线）

1. 在 Google AI Studio（https://aistudio.google.com）用 Nano Banana 3 生成或上传一张照片，拆成图层，逐张下载。
2. 新建一个文件夹，把这里的 `.claude` 文件夹复制进去（macOS 的 Finder 里按 `Cmd + Shift + .` 显示隐藏文件）。
3. 在同一个文件夹里建 `layers/`，放入 `layer0`（背景）到 `layer3`（最前面）。
4. 在终端进入这个文件夹，运行 `claude`，粘贴 `PROMPTS.md` 里的"做网站"提示词。

## 进阶：用 API

- 需要开通付费的 Gemini API key（Nano Banana 3 没有免费额度）。把 `.env.example` 复制成 `.env`，填入 key。
- 只需要 Python 3，不用安装任何包。例：
  `python3 .claude/skills/nano-banana-3/nb3.py generate --prompt "..." --out scene.png --size 1K`
- 常见报错：`402 payment_required` = 预付费余额为 0；`429 ... Free Tier` = 项目还没升级到付费层。
- 2026 年 12 月实测：图片 1–4 分钟生成好，但返回结果很大（2K 图约 33 MB，其中约 2/3 是模型的思考签名），网络慢时下载要十几分钟。脚本默认用 `minimal` 思考等级来减小体积。
