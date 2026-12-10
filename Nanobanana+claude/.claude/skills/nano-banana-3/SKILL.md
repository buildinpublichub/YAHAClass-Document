---
name: nano-banana-3
description: 用 Google Nano Banana 3（gemini-nano-banana-3）生成、编辑图片，把一张照片拆成透明 PNG 图层，抠出透明背景的物体，放大到 4K/8K，或生成可编辑文字的分层 SVG。用户提到 Nano Banana、拆图层、抠图、透明背景、放大图片、生成图片时使用。
---

# Nano Banana 3

所有调用都通过同一个脚本，它只用 Python 自带的库：

```
python3 .claude/skills/nano-banana-3/nb3.py <命令> ...
```

API key 优先从当前文件夹的 `.env`（`GEMINI_API_KEY=...`）读取，`.env` 里没有才用环境变量。没有 key 时告诉用户去 https://aistudio.google.com/apikey 创建，并且要开通付费（Nano Banana 3 的 API 没有免费额度）。永远不要把 key 打印出来或写进别的文件。

## 命令

| 要做的事 | 命令 |
|---|---|
| 文字生成图片 | `nb3.py generate --prompt "..." --out assets/x.png --size 2K --aspect 16:9` |
| 生成透明背景的图 | 在 generate 或 edit 后面加 `--transparent` |
| 修改一张已有的图 | `nb3.py edit --image in.jpg --prompt "只把天空改成黄昏，其他不变" --out out.png` |
| 拆成图层 | `nb3.py layers --image in.jpg --out-dir assets/layers --count 4 --describe "背景天空和远山, 中景岩石, 前景人物, 前景草"` |
| 放大 | `nb3.py upscale --image in.png --out big.png --size 4K`（8K 要求输入至少是 2K） |
| 分层 SVG（文字可编辑） | `nb3.py svg --prompt "..." --out poster.svg` |

任何命令加 `--dry-run` 只打印请求，不花钱。

## 规则

- 拆图层：`--count` 是 3 到 6，包括背景。`layer_0.png` 是补全后的背景，编号越大越靠前。每层都是和原图同尺寸、对齐好的整张画布，所以网页里叠在一起位置天然对齐。`--aspect` 要和原图比例一致（16:9、3:2、4:3、1:1、3:4、9:16 等）。
- 先用 `--describe` 说清每层放什么，结果会更稳定。拆完用看图工具看一下每层，有问题就换描述重跑。
- 每次调用后脚本会在终端打印大约的花费，把它告诉用户。
- 一次请求可能要 30 秒到几分钟，耐心等，不要重复发同一个请求。
- 出错时把 API 返回的错误原文告诉用户。
