# Pixel Buddy for Claude Code

English | [简体中文](README.zh-CN.md)

A little pixel character that lives above the Claude Code prompt. While it waits for you, it types out a line. When Claude edits code, runs a command or searches the web, it acts that out. The rest of the time Claude is working, it walks its dog from one side of the terminal to the other. When Claude is done, it shows you a big check mark.

![Demo](docs/demo.gif)

> Unofficial fan project, not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic.

## Features

- **Talks while it waits:** types out a line next to itself, and switches to a new one every 8 seconds. It ships with 56 Chinese lines, many of them internet memes. An English set is included, and you can replace them with your own.
- **Acts out each tool:** every time Claude calls a tool, the character switches to a matching animation: typing at a computer for file edits, a terminal for commands, a magnifying glass for reading and searching, a browser for the web, three characters handing over a task card for subagents, rotating tool icons for anything else, and catching a bug when a tool fails. Each one stays at least 3 seconds, and for as long as the tool runs.
- **Walks its dog in between:** while Claude is thinking or waiting on the model, the character walks a dog from the far left of the prompt area to the far right, then starts over. It always covers the full width, however wide your window is.
- **Reacts to the result:** a check mark when Claude answers, a bug when something fails, and a nightcap and a nap after 5 quiet minutes.
- **Never gets in Claude's way:** any error in the animation is ignored. It never blocks or slows down your prompts or tool calls.
- **Sized in text cells:** always 3 rows tall, so it scales with your font and looks the same on a 1080p or a 4K screen.

## Requirements

| | |
|---|---|
| Claude Code | a version with plugin mods; tested on **2.1.337** |
| Terminal | **Ghostty** or **kitty** (needs the kitty graphics protocol and access to local image files) |
| OS | macOS or Linux |

**Not supported:** iTerm2, macOS Terminal, the VS Code terminal, and running inside tmux. There the animation area stays blank, the idle lines still show, and the rest of Claude Code works normally.

## Install

Start Claude Code in **Ghostty or kitty** and type at the prompt:

```
/plugin install pixel-buddy --marketplace buildinpublichub/pixel-buddy
```

Then:
1. Answer `y` to `Add marketplace?`.
2. Press Enter to pick the user scope, so it works in every project.

When you see `Installed pixel-buddy. Plugin is now active.`, the character appears above the prompt right away.

Or from a shell:

```bash
claude plugin install pixel-buddy --marketplace buildinpublichub/pixel-buddy
```

### Try it without installing

```bash
git clone https://github.com/buildinpublichub/pixel-buddy.git
claude --plugin-dir ./pixel-buddy
```

### See it without a terminal

Open `preview/index.html` from the repository in a browser. It has a mock terminal, an auto-play demo and every animation.

## What shows when

| What Claude is doing | What shows above the prompt |
|---|---|
| Waiting for you | the character, plus a line typed out next to it (a new line every 8 seconds) |
| Right after your prompt | a thought bubble, for 3 seconds |
| Editing files (Edit / Write) | typing at a computer |
| Running a command (Bash) | a terminal window typing above its head |
| Reading or searching code (Read / Grep / Glob) | looking through a magnifying glass |
| On the web (WebSearch / WebFetch) | a browser window beside it |
| Running a subagent (Agent) | three characters handing over a task card |
| Any other tool | a wrench, a magnifying glass, a terminal and a globe taking turns |
| A tool failed | catching a bug with a magnifying glass |
| Other time while Claude works (thinking, waiting on the model) | walking its dog from left to right |
| Answered | a check mark, then back to waiting after 4 seconds |
| The turn ended in an error | catching a bug |
| 5 quiet minutes | asleep in a nightcap, with a moon and zzz |

A tool's animation stays at least 3 seconds, and for as long as the tool runs; then the dog walk comes back.

Press `Ctrl+X` then `Ctrl+A` to collapse the area, and again to bring it back.

## Customize the idle lines

On first run the mod creates **`~/.claude/pixel-buddy.json`**:

```json
{
  "idleMessages": ["Ready when you are", "What are we building today?", "Your move"],
  "intervalSeconds": 8,
  "order": "random",
  "typewriter": true,
  "textColor": "#d97757",
  "font": "system",
  "textSize": 1.1
}
```

| Setting | What it does | Default |
|---|---|---|
| `idleMessages` | the lines to rotate through, as many as you like | 56 built-in lines (Chinese) |
| `intervalSeconds` | seconds each line stays (at least 1) | `8` |
| `order` | `random`, or `sequence` for in order | `random` |
| `typewriter` | `true` types each line out, `false` shows it at once | `true` |
| `textColor` | a hex color, or a name such as `cyan` or `green` | `#d97757` (Claude orange) |
| `font` | `system` draws the line in the system font, with natural spacing; `terminal` uses the terminal's font | `system` |
| `textSize` | the line's size against the terminal's own text: `1` the same, `1.3` larger, 0.5-3 (system font only) | `1.1` |

- **Changes apply live:** save the file and no restart is needed. It is read again before each new line, so the change shows within one line.
- **Typos are safe:** if the file isn't valid JSON (a missing comma, say), the last good settings stay in use.
- **Back to defaults:** delete the file and restart Claude Code; it is created again.
- **About the system font:** a terminal gives every CJK character two cells, which spaces Chinese lines out widely, so by default each line is drawn as an image in the system font. This works on macOS only, through the built-in `osascript`, and the images are cached in `~/Library/Caches/pixel-buddy`. On other systems, or if drawing fails, the terminal font is used.
- **English lines:** the repository ships `examples/pixel-buddy.en.json`. Put it in place with:

  ```bash
  curl -o ~/.claude/pixel-buddy.json https://raw.githubusercontent.com/buildinpublichub/pixel-buddy/main/examples/pixel-buddy.en.json
  ```

## Troubleshooting

**The animation area is blank.**
Your terminal can't show images. Use Ghostty or kitty, and run Claude Code outside tmux.

**Nothing shows at all, not even a blank area.**
1. Type `/plugin` in Claude Code and check that `pixel-buddy` is installed and enabled.
2. Quit Claude Code and start it again.
3. Check that Claude Code is recent: run `claude --version`.

**Too big or too small.**
It is always 3 rows tall and follows your terminal's font size. Change the font size to resize it.

**Does it slow Claude down?**
No. It plays at 30 frames a second by swapping one small image. Mood changes never wait, and errors are ignored.

## Uninstall

```bash
claude plugin uninstall pixel-buddy
rm ~/.claude/pixel-buddy.json   # also remove your idle lines
```

## Rebuilding the animation frames (for developers)

`assets/` already holds every frame, so users never need this. To change the artwork or the layout:

```bash
pip install -r tools/requirements.txt          # ffmpeg is needed too
python3 tools/build_frames.py <folder of MOV animations> assets
python3 tools/build_scenes.py <folder of MOV animations> assets
python3 tools/build_walk.py assets
```

**Run them in this order.** The last two rebuild the hand-off, tools and dog-walking animations on top of what the first one made. The original MOV animation pack is not part of this repository.

## Layout

```
.claude-plugin/plugin.json       the plugin's manifest
.claude-plugin/marketplace.json  makes the repository installable with one line
hooks/register.tsx               all the logic: moods, playback, dog walk, idle lines
assets/                          every animation frame (PNG) and frames.json
config.default.json              default lines, copied to ~/.claude/pixel-buddy.json on first run
examples/pixel-buddy.en.json     an English set of idle lines
preview/index.html               the browser preview
tools/                           scripts that build the frames
scripts/render-text.js           draws idle lines in the macOS system font
```

## License

[MIT](LICENSE)
