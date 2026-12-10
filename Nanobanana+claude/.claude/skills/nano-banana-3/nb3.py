#!/usr/bin/env python3
"""Nano Banana 3 (gemini-nano-banana-3) from the command line. Python standard library only.

Commands:
  generate  --prompt "..." --out img.png [--size 2K] [--aspect 16:9] [--transparent]
  edit      --image in.jpg --prompt "..." --out out.png [--size 2K] [--transparent]
  layers    --image in.jpg --out-dir layers/ [--count 4] [--describe "background, rocks, person"]
  upscale   --image in.png --out big.png --size 4K|8K
  svg       --prompt "..." --out poster.svg [--aspect 3:4]

Reads GEMINI_API_KEY from a .env file in the current folder; if there is none, from the environment.
Add --dry-run to print the request without sending it (no key needed, no cost).
"""
import argparse, base64, json, mimetypes, os, sys, time, urllib.request, urllib.error
from pathlib import Path

MODEL = "gemini-nano-banana-3"
URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
API_REVISION = "2026-05-20"
# Standard per-image output prices in USD (Gemini API pricing page, Dec 2026).
PRICE = {"1K": 0.0336, "2K": 0.0504, "4K": 0.113, "8K": 0.3402}
POLL_SECONDS = 30  # how often to ask Google whether the job is done


def load_key():
    # The .env in the current folder wins; the environment variable is only a fallback,
    # so an old GEMINI_API_KEY exported in ~/.zshrc cannot override this project's key.
    key = None
    env = Path(".env")
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if line.startswith("export "):
                line = line[len("export "):].strip()
            if line.startswith("GEMINI_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("No GEMINI_API_KEY. Put GEMINI_API_KEY=... in a .env file in this folder "
                 "(get a key at https://aistudio.google.com/apikey, billing must be on).")
    return key


def image_part(path):
    p = Path(path)
    if not p.exists():
        sys.exit(f"Image not found: {path}")
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    if mime not in ("image/png", "image/jpeg", "image/webp"):
        sys.exit(f"Use a PNG, JPEG or WebP image (got {mime}).")
    return {"type": "image", "mime_type": mime, "data": base64.b64encode(p.read_bytes()).decode()}


RESUME_ID = None  # set by --resume: poll an existing job instead of starting a new one


def http_json(url, headers, data=None, method="GET", limit=30):
    """One HTTP call. Waits at most `limit` seconds for the server to start answering.
    Once it answers, the body is downloaded to the end, however slow, with progress every 30 s:
    a finished image job returns tens of MB (the image plus a large thought signature)."""
    import threading
    box = {"bytes": 0}
    started = threading.Event()

    def run():
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                started.set()
                chunks = []
                while True:
                    c = r.read(256 * 1024)
                    if not c:
                        break
                    chunks.append(c)
                    box["bytes"] += len(c)
                box["data"] = json.loads(b"".join(chunks))
        except urllib.error.HTTPError as e:
            box["http_error"] = f"API error {e.code}: {e.read().decode(errors='replace')[:1500]}"
        except Exception as e:  # network trouble: caller decides
            box["retry"] = f"{type(e).__name__}: {e}"
        finally:
            started.set()

    th = threading.Thread(target=run, daemon=True)
    th.start()
    if not started.wait(limit):
        return {"_retry": f"no answer within {limit}s"}
    t0 = time.time()
    while th.is_alive():
        th.join(30)
        if th.is_alive():
            mb = box["bytes"] / 1e6
            print(f"[nb3] downloading result: {mb:.1f} MB so far ({mb / (time.time() - t0) * 1000:.0f} KB/s)",
                  file=sys.stderr, flush=True)
    if "http_error" in box:
        sys.exit(box["http_error"])
    return box.get("data") or {"_retry": box.get("retry", "empty answer")}


def call(body, dry_run=False):
    if dry_run:
        shown = json.loads(json.dumps(body))
        for part in shown.get("input", []) if isinstance(shown.get("input"), list) else []:
            if part.get("data"):
                part["data"] = f"<{len(part['data'])} base64 chars>"
        print(json.dumps(shown, indent=2, ensure_ascii=False))
        sys.exit(0)
    # Image jobs take minutes; a plain synchronous request can hang or be cut off.
    # So run it in the background (Google's documented way) and poll until it is done.
    headers = {"Content-Type": "application/json", "x-goog-api-key": load_key(), "Api-Revision": API_REVISION}
    t = time.time()
    if RESUME_ID:
        iid, data = RESUME_ID, {"status": "in_progress"}
        print(f"[nb3] resuming job {iid}", file=sys.stderr, flush=True)
    else:
        data = http_json(URL, headers, json.dumps(dict(body, background=True)).encode(), "POST", limit=60)
        if "_retry" in data:
            sys.exit(f"Could not start the job: {data['_retry']}")
        iid = data.get("id")
        print(f"[nb3] job started: {iid}", file=sys.stderr, flush=True)
        print(f"[nb3] (if this stops, continue it with: --resume {iid})", file=sys.stderr, flush=True)
    while data.get("status") not in ("completed", "failed", "cancelled"):
        if time.time() - t > 90 * 60:
            sys.exit(f"Gave up after 90 min (the job may be done but the download keeps failing). "
                     f"Try again later with: --resume {iid}")
        time.sleep(POLL_SECONDS)
        polled = http_json(f"{URL}/{iid}", headers, limit=30)
        if "_retry" in polled:
            why = polled["_retry"]
            if "timed out" in why.lower() and "within" not in why:
                why = "the download stalled, retrying from the start"
            print(f"[nb3] {time.time() - t:.0f}s still waiting ({why})", file=sys.stderr, flush=True)
            continue
        data = polled
        print(f"[nb3] {time.time() - t:.0f}s {data.get('status')}", file=sys.stderr, flush=True)
    if data.get("status") != "completed":
        sys.exit(f"Job {data.get('status')}: {json.dumps(data.get('errors'), ensure_ascii=False)[:1500]}")
    print(f"[nb3] done in {time.time() - t:.0f}s", file=sys.stderr)
    return data


def images_from(resp):
    """All image blocks of the model output, in order."""
    out = []
    for step in resp.get("steps", []):
        if step.get("type") != "model_output":
            continue
        for block in step.get("content", []):
            if block.get("type") == "image" and block.get("data"):
                out.append(block)
    if not out and resp.get("output_image", {}).get("data"):
        out.append(resp["output_image"])
    if not out:
        texts = [b.get("text") for s in resp.get("steps", []) for b in s.get("content", []) if b.get("type") == "text"]
        sys.exit("No image in the response. Model said: " + (" ".join(t for t in texts if t) or json.dumps(resp)[:1500]))
    return out


def save(block, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(base64.b64decode(block["data"]))
    print(f"saved {path}  ({path.stat().st_size // 1024} KB, {block.get('mime_type', '?')})")


def fmt(size, aspect=None, transparent=False, mime="image/png"):
    f = {"type": "image", "mime_type": mime, "image_size": size}
    if aspect:
        f["aspect_ratio"] = aspect
    if transparent:
        f["background"] = "transparent"
    return f


def cost(n, size):
    print(f"[nb3] approx. cost: {n} x {size} image = ${n * PRICE.get(size, 0):.3f}", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("generate"); g.add_argument("--prompt", required=True); g.add_argument("--out", required=True)
    g.add_argument("--size", default="2K"); g.add_argument("--aspect", default="16:9"); g.add_argument("--transparent", action="store_true")

    e = sub.add_parser("edit"); e.add_argument("--image", required=True, action="append"); e.add_argument("--prompt", required=True)
    e.add_argument("--out", required=True); e.add_argument("--size", default="2K"); e.add_argument("--aspect")
    e.add_argument("--transparent", action="store_true")

    l = sub.add_parser("layers"); l.add_argument("--image", required=True); l.add_argument("--out-dir", required=True)
    l.add_argument("--count", type=int, default=4, help="3 to 6 layers, including the background")
    l.add_argument("--describe", default="", help="what each layer should hold, front to back or back to front")
    l.add_argument("--size", default="2K"); l.add_argument("--aspect", default="16:9")

    u = sub.add_parser("upscale"); u.add_argument("--image", required=True); u.add_argument("--out", required=True)
    u.add_argument("--size", default="4K", choices=["2K", "4K", "8K"])

    s = sub.add_parser("svg"); s.add_argument("--prompt", required=True); s.add_argument("--out", required=True)
    s.add_argument("--aspect", default="3:4"); s.add_argument("--size", default="2K")

    for p in (g, e):
        p.add_argument("--thinking", default="minimal", choices=["minimal", "medium", "high"],
                       help="minimal (default) is fastest and returns the smallest response")
    for p in (g, e, l, u, s):
        p.add_argument("--dry-run", action="store_true", help="print the request, send nothing")
        p.add_argument("--resume", metavar="JOB_ID", help="pick up a job that was already started")
    a = ap.parse_args()
    global RESUME_ID
    RESUME_ID = a.resume

    if a.cmd == "generate":
        body = {"model": MODEL, "input": a.prompt, "response_format": fmt(a.size, a.aspect, a.transparent),
                "generation_config": {"thinking_level": a.thinking}}
        imgs = images_from(call(body, a.dry_run)); save(imgs[0], a.out); cost(1, a.size)

    elif a.cmd == "edit":
        parts = [{"type": "text", "text": a.prompt}] + [image_part(i) for i in a.image]
        body = {"model": MODEL, "input": parts, "response_format": fmt(a.size, a.aspect, a.transparent),
                "generation_config": {"thinking_level": a.thinking}}
        imgs = images_from(call(body, a.dry_run)); save(imgs[0], a.out); cost(1, a.size)

    elif a.cmd == "layers":
        if not 3 <= a.count <= 6:
            sys.exit("--count must be 3 to 6 (the API returns 3-6 layers).")
        prompt = (f"Decompose this image into {a.count} separate full-canvas registered layers. "
                  "Layer 0 is the background with the removed objects inpainted. "
                  "Every other layer is one foreground element on a transparent background, "
                  "at exactly the same position and scale as in the original.")
        if a.describe:
            prompt += f" Layers: {a.describe}."
        body = {"model": MODEL,
                "input": [image_part(a.image), {"type": "text", "text": prompt}],
                "generation_config": {"thinking_level": "high"},
                "response_format": fmt(a.size, a.aspect)}
        imgs = images_from(call(body, a.dry_run))
        for i, block in enumerate(imgs):
            save(block, Path(a.out_dir) / f"layer_{i}.png")
        print(f"{len(imgs)} layers. layer_0 is the background; higher numbers sit in front.")
        cost(len(imgs), a.size)

    elif a.cmd == "upscale":
        body = {"model": MODEL, "input": [image_part(a.image)],
                "generation_config": {"image_config": {"task": "upscale"}},
                "response_format": {"type": "image", "image_size": a.size, "mime_type": "image/png"}}
        imgs = images_from(call(body, a.dry_run)); save(imgs[0], a.out); cost(1, a.size)

    elif a.cmd == "svg":
        body = {"model": MODEL, "input": a.prompt, "response_modalities": ["text", "image"],
                "generation_config": {"image_config": {"task": "svg_layering"}, "thinking_level": "medium"},
                "response_format": {"type": "image", "aspect_ratio": a.aspect, "image_size": a.size}}
        imgs = images_from(call(body, a.dry_run))
        svg = [b for b in imgs if "svg" in b.get("mime_type", "")]
        png = [b for b in imgs if "svg" not in b.get("mime_type", "")]
        if not svg:
            sys.exit("No SVG in the response.")
        save(svg[0], a.out)
        if png:
            save(png[0], Path(a.out).with_suffix(".preview.png"))
        cost(1, a.size)


if __name__ == "__main__":
    main()
