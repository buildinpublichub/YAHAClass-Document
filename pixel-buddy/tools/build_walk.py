"""Draw the character walking its dog: a 16-frame loop for the band, 3 rows tall.
usage: python3 -I build_walk.py <assets folder>   (after build_frames.py)

The character's body, arms and eyes are cut from the idle animation's first
frame, so it is the very same size as in every other state; its four legs and
the dog are drawn here on the same block grid (U px a block)."""
import json, math, os, sys
from PIL import Image, ImageDraw

assets = sys.argv[1]
FRAMES = 16
H = 192
U = 13.5                     # one block of the character's grid, px
GROUND = 185                 # the feet, px
LEGS_X = (45, 72, 140, 167)  # the idle character's four legs, px
LEG_W, LEG_H = 13, 26
BODY_BOTTOM = 159            # rows above this are the body, arms and eyes
ARM_TIP = (221, 116)
DOG_X = 290                  # the dog's tail end, px
CREAM, TAN, DARK = (238, 214, 170, 255), (196, 150, 100, 255), (38, 34, 30, 255)
COLLAR, LEASH, ORANGE = (98, 148, 204, 255), (214, 208, 196, 255), (217, 119, 87, 255)
COLUMNS = 13                 # the drawing; the image is one column wider
SUB_STEPS = 4                # each frame moves a quarter column inside the image, so the
                             # band moves it a whole column only every 4th frame: smooth

idle = Image.open(os.path.join(assets, 'idle', '000.png')).convert('RGBA')
body = idle.crop((0, 0, idle.width, BODY_BOTTOM))
out = os.path.join(assets, 'walk')
os.makedirs(out, exist_ok=True)


def block(g, x0, y0, x1, y1, c):
    g.rectangle([round(x0), round(y0), round(x1) - 1, round(y1) - 1], fill=c)


for i in range(FRAMES):
    t = 2 * math.pi * i / FRAMES
    im = Image.new('RGBA', (COLUMNS * 32, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(im)
    shift = (i % SUB_STEPS) * 32 // SUB_STEPS
    bob = round(2 * abs(math.sin(t)))           # the body dips at each step

    # the character: shadow, four legs stepping in pairs, then the body on top
    g.ellipse([30, GROUND - 3, 196, GROUND + 4], fill=(0, 0, 0, 70))
    for k, lx in enumerate(LEGS_X):
        phase = t + (math.pi if k % 2 else 0)
        dx = 5 * math.sin(phase)
        lift = max(0.0, 8 * math.sin(phase + math.pi / 2))
        block(g, lx + dx, BODY_BOTTOM - 4 + bob, lx + dx + LEG_W, GROUND - lift, ORANGE)
    im.alpha_composite(body, (0, -bob + 0))

    # the dog: trotting twice as fast, tail wagging, on the same block grid
    dt = 2 * t
    db = round(1.5 * abs(math.sin(dt)))
    x0 = DOG_X
    y = lambda u: GROUND - u * U - db             # u blocks above the ground
    X = lambda u: x0 + u * U
    g.ellipse([X(0.2), GROUND - 3, X(6.2), GROUND + 3], fill=(0, 0, 0, 60))
    for k, lx in enumerate((0.3, 1.5, 4.0, 5.1)):
        phase = dt + (math.pi if k in (1, 2) else 0)
        dx = 3 * math.sin(phase)
        lift = max(0.0, 5 * math.sin(phase + math.pi / 2))
        block(g, X(lx) + dx, y(2.2), X(lx + 0.85) + dx, GROUND - lift, TAN if k in (0, 2) else CREAM)
    block(g, X(0), y(4.4), X(6.2), y(2.0), CREAM)                  # body
    wag = 0.35 * U * math.sin(3 * dt)
    block(g, X(-0.8), y(5.3) + wag, X(0.1), y(4.1) + wag, TAN)      # tail, up and wagging
    block(g, X(4.8), y(5.4), X(6.1), y(4.2), CREAM)                # neck
    block(g, X(4.8), y(7.6), X(7.6), y(5.2), CREAM)                # head
    block(g, X(7.6), y(6.4), X(8.6), y(5.2), CREAM)                # snout
    block(g, X(8.25), y(6.4), X(8.7), y(5.9), DARK)                # nose
    block(g, X(6.6), y(7.0), X(7.1), y(6.4), DARK)                 # eye
    flop = 2 * math.sin(dt)
    block(g, X(4.9), y(7.8) + flop, X(5.9), y(5.6) + flop, TAN)    # ear
    block(g, X(4.8), y(5.5), X(6.1), y(4.95), COLLAR)              # collar

    # the leash, sagging from the character's hand to the collar
    a = (ARM_TIP[0], ARM_TIP[1] - bob)
    b = (X(4.9), y(5.2))
    sag = 10 + 3 * math.sin(t)
    pts = [(a[0] + (b[0] - a[0]) * s / 20, a[1] + (b[1] - a[1]) * s / 20 + sag * 4 * (s / 20) * (1 - s / 20))
           for s in range(21)]
    g.line(pts, fill=LEASH, width=4, joint='curve')

    wide = Image.new('RGBA', ((COLUMNS + 1) * 32, H), (0, 0, 0, 0))
    wide.alpha_composite(im, (shift, 0))
    wide.save(os.path.join(out, f'{i:03d}.png'), optimize=True)

meta_path = os.path.join(assets, 'frames.json')
meta = json.load(open(meta_path))
meta['walk'] = {'frames': FRAMES, 'ms': 33, 'columns': COLUMNS + 1, 'subSteps': SUB_STEPS}
json.dump(meta, open(meta_path, 'w'))
print(out, FRAMES, 'frames', COLUMNS + 1, 'columns')
