# 视频里用到的提示词

## 1. 生成场景图（AI Studio · Nano Banana 3 · 16:9 · 2K · Background Auto · Thinking Medium）

```
Photorealistic wide landscape photo, golden hour. In the foreground on the right third, a hiker in a red jacket and grey backpack stands on a large mossy rock, seen from behind, looking at the view. Tall golden grass in the very front along the bottom edge. Midground: a ridge of dark pine trees and boulders. Background: layered snow-capped mountains fading into haze, with a warm orange sky and soft clouds. Clear separation between foreground, midground and background. No text, no logos.
```

## 2. 拆图层（同一个对话 · Thinking 改成 High · Background 保持 Auto）

```
Decompose this image into 4 separate full-canvas registered layers. Layer 0 is the background (sky and mountains) with the removed objects inpainted. Layer 1: the pine trees and boulders. Layer 2: the hiker and the mossy rock. Layer 3: the golden grass in the front. Every layer except layer 0 is on a transparent background, at exactly the same position and scale as in the original.
```

## 3. 做网站（Claude Code，在放了 .claude 和 layers 的文件夹里）

```
用 layered-site skill，把 layers 文件夹里的 4 个图层做成一个视差滚动网站首页。layer0 是背景，数字越大越靠前（layer1 树林岩石，layer2 登山者和大石头，layer3 最前面的草地）。主题：一个户外徒步品牌，名字叫 Summit Trail。大标题放在背景和登山者之间，滚动时被登山者挡住。做完告诉我做了哪些文件、怎么打开。
```

## 4. 接着改（同一个 Claude Code 对话）

```
再改两处：1）往下滚动时，让天空从黄昏慢慢变成夜晚，越往下越暗，并出现一些星星。2）主标题换成米白色。改完告诉我改了什么。
```

## 5. 产品图 + 抠透明背景（AI Studio · 新对话 · 4:3 · 2K）

```
Realistic smartphone photo of a pair of matte sage-green over-ear wireless headphones lying on a light oak wooden desk next to a coffee mug and a notebook, soft window light from the left, slightly casual framing like an amateur product photo. No text, no logos, no brand names.
```

然后把 Background 改成 Transparent，在同一个对话里发：

```
Cut out only the headphones on a fully transparent background. Keep every detail of the headphones exactly the same. Output a PNG.
```
