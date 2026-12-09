"""Lay each animation out side by side for the band: the character on the left,
whatever floats above it (bubbles, windows, icons, moon) moved to its right.
usage: python3 -I build_frames.py <mov folder> <assets folder>

Every state's character is drawn at one scale, standing on one baseline, so it
is the same size in each. Each state's box is 3 rows tall and as many columns
as its layout needs (a cell is 1:2); frames.json records them."""
import glob, json, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image
from scipy import ndimage

STATES = {
    'idle': '091-idle', 'thinking': '092-thinking', 'coding': '011-coding',
    'terminal': '107-terminal', 'search': '094-search', 'browse': '124-browse',
    'agents': '158-multi-agent', 'tools': '150-agent-tools', 'bug': '012-bug',
    'success': '095-success', 'sleep': '021-sleep',
}
ROWS, CELL_W, CELL_H = 3, 32, 64
H = ROWS * CELL_H               # canvas height, px
SRC_H = 238                     # source px (at 540 wide) that fill the box height
BASELINE = 413                  # the characters' feet and shadow, source px
DESK_TOP = 356                  # coding: the desk's legs below this are cut
GAP = 18                        # source px between the character and its props
KEEP_WHOLE = {'agents'}     # laid out side by side already
BASELINES = {'coding': DESK_TOP, 'bug': 438}  # coding sits at its desk; the bug crawls below the feet
K = H / SRC_H
src, out = sys.argv[1], sys.argv[2]


def frames_of(name):
    mov = os.path.join(src, name + '.mov')
    rate = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                           'stream=r_frame_rate', '-of', 'csv=p=0', mov],
                          capture_output=True, text=True, check=True).stdout.strip()
    num, den = (int(x) for x in rate.split('/'))
    tmp = tempfile.mkdtemp()
    try:
        subprocess.run(['ffmpeg', '-v', 'error', '-i', mov, '-vf', 'scale=540:-1:flags=lanczos',
                        '-pix_fmt', 'rgba', os.path.join(tmp, '%04d.png')], check=True)
        frames = [np.array(Image.open(p).convert('RGBA')) for p in sorted(glob.glob(os.path.join(tmp, '*.png')))]
    finally:
        shutil.rmtree(tmp)
    return frames, round(1000 * den / num)


def body_mask(a):
    r, g, b, al = (a[..., i].astype(int) for i in range(4))
    m = (al > 200) & (abs(r - 217) < 22) & (abs(g - 119) < 22) & (abs(b - 87) < 22)
    lab, n = ndimage.label(m)
    if n == 0:
        return m
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    return lab == int(np.argmax(sizes)) + 1


def split(a, state):
    """The frame's character layer and prop layer, as alpha masks: a prop is a
    piece that floats wholly above the character's head; anything beside it or
    at its feet stays where it is."""
    if state == 'coding':
        a[DESK_TOP:, :, 3] = 0
    solid = a[..., 3] > 8
    if state in KEEP_WHOLE:
        return solid, np.zeros_like(solid)
    body = body_mask(a)
    top = np.where(body)[0].min()
    lab, _ = ndimage.label(ndimage.binary_dilation(solid, iterations=3))
    ids = set(np.unique(lab[body]).tolist()) - {0}
    prop = np.zeros_like(solid)
    for k, sl in enumerate(ndimage.find_objects(lab), start=1):
        if sl is not None and k not in ids and sl[0].stop <= top + 6:
            prop |= lab == k
    prop &= solid
    return solid & ~prop, prop


def bbox(m):
    ys, xs = np.where(m)
    return (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1) if len(xs) else None


def union(a, b):
    return b if a is None else a if b is None else (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))


meta = {}
for state, name in STATES.items():
    frames, ms = frames_of(name)
    layers = [split(f, state) for f in frames]
    cbox = pbox = None
    for c, p in layers:
        cbox, pbox = union(cbox, bbox(c)), union(pbox, bbox(p))
    # the character: left edge at the margin, feet on the baseline (coding sits at its desk)
    base = BASELINES.get(state, BASELINE)
    width = cbox[2] - cbox[0]
    pk = 1.0
    if pbox is not None:
        ph = pbox[3] - pbox[1]
        pk = min(1.0, (SRC_H - 8) / ph)
        width += GAP + (pbox[2] - pbox[0]) * pk
    cols = int(np.ceil((width + 8) * K / CELL_W))
    W = cols * CELL_W
    d = os.path.join(out, state)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    for i, (f, (c, p)) in enumerate(zip(frames, layers)):
        canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        img = Image.fromarray(f)
        ca = f.copy(); ca[..., 3] = np.where(c, f[..., 3], 0)
        cl = Image.fromarray(ca).crop((cbox[0], base - SRC_H, cbox[2], base))
        cl = cl.resize((round(cl.width * K), H), Image.LANCZOS)
        canvas.alpha_composite(cl, (round(4 * K), 0))
        if pbox is not None:
            pa = f.copy(); pa[..., 3] = np.where(p, f[..., 3], 0)
            pl = Image.fromarray(pa).crop(pbox)
            pl = pl.resize((max(1, round(pl.width * pk * K)), max(1, round(pl.height * pk * K))), Image.LANCZOS)
            x = round((4 + cbox[2] - cbox[0] + GAP) * K)
            canvas.alpha_composite(pl, (x, (H - pl.height) // 2))
        canvas.save(os.path.join(d, f'{i:03d}.png'), optimize=True)
    meta[state] = {'frames': len(frames), 'ms': ms, 'columns': cols}
    print(f'{state:9} {len(frames):3} frames  {cols:2} columns  char {cbox}  props {pbox}  prop scale {pk:.2f}')
json.dump(meta, open(os.path.join(out, 'frames.json'), 'w'))
