"""Re-stage two states with the idle character (run after build_frames.py):
  agents  three characters hand a task card along, left to right
  tools   tools take turns popping up at the character's right
usage: python3 -I build_scenes.py <mov folder> <assets folder>"""
import glob, json, math, os, shutil, subprocess, sys, tempfile
from PIL import Image, ImageDraw

src, assets = sys.argv[1], sys.argv[2]
H, CELL_W = 192, 32
idle = [Image.open(p).convert('RGBA') for p in sorted(glob.glob(os.path.join(assets, 'idle', '*.png')))]
N = len(idle)                       # 120: both loops match the idle character's breathing
LEFT_HAND, RIGHT_HAND, ARM_TOP = 18, 206, 103   # where a held thing rests, px from the character's left
CHAR_W = 224


def ease(x):
    return 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, x)))


def save(state, frames, columns):
    d = os.path.join(assets, state)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    for i, f in enumerate(frames):
        f.save(os.path.join(d, f'{i:03d}.png'), optimize=True)
    meta_path = os.path.join(assets, 'frames.json')
    meta = json.load(open(meta_path))
    meta[state] = {'frames': len(frames), 'ms': 33, 'columns': columns}
    json.dump(meta, open(meta_path, 'w'))
    print(state, len(frames), 'frames', columns, 'columns')


# ---- agents: a task card passed hand to hand -----------------------------------------
def card(scale):
    ss = 4
    w, h = 30, 36
    im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
    g = ImageDraw.Draw(im)
    g.rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], radius=4 * ss, fill=(98, 148, 204, 255), outline=(52, 50, 46, 255), width=2 * ss)
    for k, lw in enumerate((18, 14, 18)):
        y = (9 + k * 7) * ss
        g.rectangle([6 * ss, y, (6 + lw) * ss, y + 3 * ss], fill=(240, 236, 226, 255))
    size = (max(1, round(w * scale)), max(1, round(h * scale)))
    return im.resize(size, Image.LANCZOS)


SPACING = 236
xs = [4 + k * SPACING for k in range(3)]
cols = math.ceil((xs[2] + CHAR_W + 8) / CELL_W)
lhand = lambda k: (xs[k] + LEFT_HAND, ARM_TOP)
rhand = lambda k: (xs[k] + RIGHT_HAND, ARM_TOP)
# (start frame, end frame, from, to, arc height, scale from, scale to)
PATH = [
    (0, 10, rhand(0), rhand(0), 0, 0.0, 1.0),       # appears in the first one's hand
    (10, 30, rhand(0), lhand(1), 46, 1, 1),         # handed over
    (30, 40, lhand(1), lhand(1), 0, 1, 1),
    (40, 55, lhand(1), rhand(1), 70, 1, 1),         # over its head to the other hand
    (55, 75, rhand(1), lhand(2), 46, 1, 1),         # handed over
    (75, 85, lhand(2), lhand(2), 0, 1, 1),
    (85, 100, lhand(2), rhand(2), 70, 1, 1),
    (100, 110, rhand(2), rhand(2), 0, 1, 1),
    (110, 120, rhand(2), rhand(2), 0, 1.0, 0.0),    # done: gone
]
CATCH = {1: 30, 2: 75}                               # a little hop on catching
frames = []
for i in range(N):
    c = Image.new('RGBA', (cols * CELL_W, H), (0, 0, 0, 0))
    for k in range(3):
        hop = 0
        if k in CATCH and 0 <= i - CATCH[k] < 8:
            hop = round(5 * math.sin(math.pi * (i - CATCH[k]) / 8))
        c.alpha_composite(idle[(i + 40 * k) % N], (xs[k] - 4, -hop))
    for s, e, a, b, arc, k0, k1 in PATH:
        if s <= i < e:
            t = ease((i - s) / (e - s - 1 if e - s > 1 else 1))
            x = a[0] + (b[0] - a[0]) * t
            y = a[1] + (b[1] - a[1]) * t - arc * math.sin(math.pi * t)
            im = card(k0 + (k1 - k0) * t)
            c.alpha_composite(im, (round(x - im.width / 2), round(y - im.height)))
    frames.append(c)
save('agents', frames, cols)


# ---- tools: one tool at a time pops up at the right --------------------------------------
tmp = tempfile.mkdtemp()
subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(src, '150-agent-tools.mov'), '-vf', 'select=eq(n\\,0)',
                '-frames:v', '1', '-pix_fmt', 'rgba', os.path.join(tmp, 'f.png')], check=True)
first = Image.open(os.path.join(tmp, 'f.png')).convert('RGBA')
shutil.rmtree(tmp)
f2 = first.width / 540                         # the boxes below were found at 540 wide
ICONS = [(52, 97, 78, 76), (153, 18, 76, 76), (311, 18, 76, 76), (412, 97, 76, 76)]  # wrench, search, terminal, globe
icons = [first.crop((round(x * f2) - 2, round(y * f2) - 2, round((x + w) * f2) + 2, round((y + h) * f2) + 2)) for x, y, w, h in ICONS]
SIZE = 84                                      # px across, a little more than a row
cx, cy = CHAR_W + 18 + SIZE // 2 + 8, 100
cols = math.ceil((cx + SIZE * 1.2 / 2 + 8) / CELL_W)
SLOT = N // len(icons)                         # 30 frames each
frames = []
for i in range(N):
    c = Image.new('RGBA', (cols * CELL_W, H), (0, 0, 0, 0))
    c.alpha_composite(idle[i], (0, 0))
    k, j = divmod(i, SLOT)
    if j < 7:
        scale = 1.18 * math.sin(math.pi / 2 * j / 6)            # pops in, overshooting
    elif j < 10:
        scale = 1.18 - 0.18 * (j - 6) / 3                       # settles
    elif j < SLOT - 6:
        scale = 1.0
    else:
        scale = 1.0 - (j - (SLOT - 6) + 1) / 6                  # shrinks away
    if scale > 0.02:
        s = max(1, round(SIZE * scale))
        im = icons[k].resize((s, s), Image.LANCZOS)
        bob = round(3 * math.sin(2 * math.pi * j / SLOT)) if 10 <= j < SLOT - 6 else 0
        c.alpha_composite(im, (round(cx - s / 2), round(cy - s / 2) + bob))
    frames.append(c)
save('tools', frames, cols)
