"""Pictures to check by eye, because the text reader misses vertical and painted writing. -> work/chk/
eyes.py          every clip that is used, one larger picture each: eyes-N.jpg
eyes.py LANG     the finished video, one picture a second for the first 48 seconds (LANG-start.jpg), and one for every number, title and label (LANG-words.jpg)"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
import show as V
from plan import D, KIT
from timeline import timeline
F = ImageFont.truetype(str(KIT / "fonts/BarlowCondensed-Bold.ttf"), 24); W, H = 512, 288; (D / "work/chk").mkdir(parents=True, exist_ok=True)
def grab(src, t, crop=None):
    cr = "crop={2}:{3}:{0}:{1},".format(*crop) if crop else ""; r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", f"{cr}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; return Image.frombytes("RGB", (W, H), r) if len(r) == W * H * 3 else Image.new("RGB", (W, H), "red")
def sheet(jobs, name, wide=5):
    with ThreadPoolExecutor(6) as ex: P = list(ex.map(lambda j: grab(*j[1:]), jobs))
    im = Image.new("RGB", (wide * W, -(-len(jobs) // wide) * H))
    for i, (j, x) in enumerate(zip(jobs, P)): ImageDraw.Draw(x).text((6, H - 32), j[0], font=F, fill="yellow", stroke_width=3, stroke_fill="black"); im.paste(x, (i % wide * W, i // wide * H))
    im.save(D / f"work/chk/{name}.jpg", quality=88); print(f"work/chk/{name}.jpg", len(jobs), "pictures")
if len(sys.argv) > 1:
    l = sys.argv[1]; f = str(D / f"final/{V.NAME}-{l}.mp4"); S, T = timeline(l); A = {x["id"]: s["start"] + x["at"] for s in S for x in s["lines"]}; c = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"
    X = [A[V.TITLE[0]] + 1.5] + [t for s in S if s["rank"] for t in (s["start"] + 1, A[s["lines"][1]["id"]] + 1.6)] + [A[k] + (4 if isinstance(q[0], list) else 2.6) for k, q in V.STATS.items()] + [A[k] + 1.5 for k in V.NEAR if k in A] + [s["start"] + a + (b - a) * z for s in S for a, b, _ in s.get("talk", []) for z in (.3, .8)] + [s["start"] + 5 for s in S if s["sc"] in ("sub", "bonus", "outro")]
    sheet([(c(t), f, float(t)) for t in range(48)], f"{l}-start", 8); sheet([(c(t), f, t) for t in sorted(X)], f"{l}-words")
else:
    U = {}
    for l in V.LANGS:
        for s in timeline(l)[0]:
            for x in s["cuts"]:
                if "/own-" not in x["src"]: U[x["id"]] = max(U.get(x["id"], x), x, key=lambda q: q["d"])
    K = sorted(U, key=lambda k: (U[k]["src"], U[k]["ss"]))
    for p in range(0, len(K), 60): sheet([(k, U[k]["src"], U[k]["ss"] + U[k]["d"] * .6, U[k]["crop"]) for k in K[p:p + 60]], f"eyes-{p // 60}")
