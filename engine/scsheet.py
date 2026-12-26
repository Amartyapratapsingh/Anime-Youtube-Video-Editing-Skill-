"""One row of pictures per talking scene, 8 across, to check for writing and cut-off moments. -> work/chk/scenes-N.jpg"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import show as V
from plan import D, KIT, crop
from concurrent.futures import ThreadPoolExecutor
F = ImageFont.truetype(str(KIT / "fonts/BarlowCondensed-Bold.ttf"), 26); W, H = 320, 180; (D / "work/chk").mkdir(parents=True, exist_ok=True)
def g(j):
    k, q, i = j; c = q.get("crop") or crop(q["src"]); t = q["a"] + .02 + (q["d"] - .08) * i / 7; r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(D / f"trailers/{q['src']}.mp4"), "-frames:v", "1", "-vf", ("crop={2}:{3}:{0}:{1},".format(*c) if c else "") + f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; return Image.frombytes("RGB", (W, H), r) if len(r) == W * H * 3 else Image.new("RGB", (W, H), "red")
K = [(k, q) for k, q in V.SCENES.items() if len(sys.argv) < 2 or k in sys.argv[1:]]
with ThreadPoolExecutor(6) as ex: P = list(ex.map(g, [(k, q, i) for k, q in K for i in range(8)]))
for p in range(0, len(K), 10):
    im = Image.new("RGB", (8 * W, len(K[p:p + 10]) * H)); d = ImageDraw.Draw(im)
    for r, (k, q) in enumerate(K[p:p + 10]): [im.paste(P[(p + r) * 8 + i], (i * W, r * H)) for i in range(8)]; d.text((6, r * H + 4), f"{k} {q['src']} {q['a']}+{q['d']}", font=F, fill="yellow", stroke_width=3, stroke_fill="black")
    im.save(D / f"work/chk/scenes-{p // 10}.jpg", quality=88)
