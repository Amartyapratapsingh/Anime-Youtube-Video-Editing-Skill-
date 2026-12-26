"""The English thumbnail: one beautiful close-up with cherry blossoms, line and boy removed, hearts and glow. -> final/thumbnail-en.png"""
import os, sys
if sys.platform == "darwin" and "DYLD_FALLBACK_LIBRARY_PATH" not in os.environ: os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = "/opt/homebrew/lib"; os.execv(sys.executable, [sys.executable] + sys.argv)
import subprocess, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from plan import D, KIT, shot
OFF = float(sys.argv[1]) if len(sys.argv) > 1 else .78; OUT = sys.argv[2] if len(sys.argv) > 2 else "final/thumbnail-en.png"
s = shot("second", "47"); W, H = 1280, 720; K = 2  # drawn at double size
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{s['a'] + OFF:.3f}", "-i", s["src"], "-frames:v", "1", "-vf", "scale=1920:1080", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout; f = np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3).copy()
# the white line that divides the picture: paint over it from both sides, row by row, because hair and sky run almost sideways into it
L = lambda y: int(829 + y * .012); Rr = lambda y: int(878 + y * .014); dark = [f[y, L(y) - 8:L(y) - 2].mean() < 135 for y in range(1080)]; ys = [y for y in range(80, 620) if dark[y]]; y1, y2 = ys[0], ys[-1]
ease = lambda u: 1 - np.sqrt(max(0.0, 1 - min(1.0, max(0.0, u)) ** 2))
def side(y):
    """Where her hair begins under the line: it bulges out to the left between y1 and y2 and curves back above and below."""
    if y1 <= y <= y2: return L(y)
    u = (y1 - y) / 190 if y < y1 else (y - y2) / 170; return L(y) + (Rr(y) - L(y)) * min(1, ease(u) if u < 1 else 1)
tip = [y > y2 + 110 and y < 850 and f[y, Rr(y) + 2:Rr(y) + 8].mean() < 150 for y in range(1080)]; reach = np.zeros(1080); y = 0  # rows where only a hair tip touches the line: let it end in a soft point
while y < 1080:
    if tip[y]:
        e_ = y
        while e_ < 1080 and tip[e_]: e_ += 1
        for q in range(y, e_): reach[q] = 26 * max(0, 1 - ((q - (y + e_) / 2) / ((e_ - y) / 2 + .5)) ** 2) ** .8
        y = e_
    y += 1
for y in range(1080):
    l, r = L(y), Rr(y); a, b = f[y, l - 7:l - 1].mean(0), f[y, r + 1:r + 7].mean(0); x = np.arange(l, r); k = np.clip((x - (r - reach[y] if tip[y] else side(y))) / 2 + .5, 0, 1)[:, None] if y <= y2 + 110 or tip[y] else ((x - l) / (r - l))[:, None]; f[y, l:r] = a * (1 - k) + b * k
b_ = cv2.GaussianBlur(f[:, 800:910], (1, 5), 0); f[:, 829:892] = b_[:, 29:92]
soft = cv2.GaussianBlur(f, (0, 0), 9); light = cv2.GaussianBlur((cv2.erode((f.mean(2) > 150).astype(np.uint8), np.ones((9, 9))) * 1.0).astype(np.float32), (0, 0), 3); z_ = np.zeros((1080, 1920), np.float32); z_[:850, 800:930] = 1; z_ = (cv2.GaussianBlur(z_, (0, 0), 10) * light)[..., None]; f = (f * (1 - z_) + soft * z_).astype(np.uint8)  # only the sky and blossoms around the line get soft
Z = 1.14 * W * K / 1920; big = cv2.resize(f, None, fx=Z, fy=Z, interpolation=cv2.INTER_LANCZOS4); CW, CH = W * K, H * K; x0 = int(.118 * CW); can = big[:CH, x0:x0 + CW] if big.shape[1] >= x0 + CW else np.pad(big[:CH, x0:], ((0, 0), (0, x0 + CW - big.shape[1]), (0, 0)), "reflect")
# the boy goes: the same sky, real blossoms from the right corner, and soft lights take his place
px = lambda v: int(v * Z) - x0; yy = np.linspace(0, 1, CH)[:, None, None]; sky = ((np.float32((252, 214, 150)) * (1 - yy) + np.float32((255, 226, 196)) * yy) * np.ones((CH, CW, 1), np.float32))
bl = f[0:640, 1745:1920][:, ::-1]; bl = cv2.GaussianBlur(cv2.resize(bl, None, fx=2.6, fy=2.0, interpolation=cv2.INTER_CUBIC), (0, 0), 5).astype(np.float32); h, w = min(CH, bl.shape[0]), min(CW, bl.shape[1]); red = np.clip((bl[:h, :w, 2] - 120) / 60, 0, 1); fade = np.clip(1.25 - np.arange(w) / w * 1.1, 0, 1)[None, :] * np.clip(1.3 - np.arange(h) / h * 1.2, 0, 1)[:, None]; al = cv2.GaussianBlur(red.astype(np.float32), (0, 0), 3) * fade; sky[:h, :w] = sky[:h, :w] * (1 - al[..., None]) + bl[:h, :w] * al[..., None]
R = np.random.default_rng(4); bok = np.zeros((CH, CW), np.float32)
for _ in range(26): p = np.zeros((CH, CW), np.uint8); cv2.circle(p, (int(R.uniform(0, 1300)), int(R.uniform(0, CH))), int(R.uniform(14, 74)), 255, -1, cv2.LINE_AA); bok += cv2.GaussianBlur(p, (0, 0), 6).astype(np.float32) / 255 * R.uniform(.05, .20)
xx = np.arange(CW)[None, :, None].astype(np.float32); keep = np.clip((xx - px(578)) / (px(690) - px(578)), 0, 1); keep = keep * keep * (3 - 2 * keep); c = can.astype(np.float32) * keep + sky * (1 - keep); c = c + (255 - c) * np.clip(bok, 0, .5)[..., None] * (1 - keep * .8)
# a little more colour and depth, a soft glow around the light parts
h_ = cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32); h_[..., 1] = np.clip(h_[..., 1] * 1.30, 0, 255); c = cv2.cvtColor(h_.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32); c = 255 * np.clip(c / 255, 0, 1) ** 1.13; glow = cv2.GaussianBlur(np.clip(c - 190, 0, 65), (0, 0), 26); c = np.clip(c + glow * .22, 0, 255)
a = (1 - np.clip(xx / (CW * .62), 0, 1)) ** 1.05 * .84; c = c * (1 - a) + np.float32((120, 26, 150)) * a; im = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)[..., ::-1]).convert("RGBA")
def heart(sz, col, al, blur=0):
    t = np.linspace(0, 2 * np.pi, 200); x = 16 * np.sin(t) ** 3; y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)); p = Image.new("RGBA", (sz * 2, sz * 2)); ImageDraw.Draw(p).polygon([(sz + a * sz / 20, sz + b * sz / 20) for a, b in zip(x, y)], fill=col + (al,)); return Image.composite(Image.new("RGBA", p.size, col + (al,)), Image.new("RGBA", p.size, col + (0,)), p.getchannel("A").point(lambda v: 255 if v else 0).filter(ImageFilter.GaussianBlur(blur))) if blur else p
for x, y, z, al, bl_, r in ((1010, 1290, 84, 175, 3, 14), (930, 70, 58, 190, 2, -16), (2440, 1190, 100, 235, 4, -14), (2290, 1345, 50, 215, 0, 12), (860, 1180, 36, 220, 0, -12), (2490, 960, 34, 210, 0, 10)): p = heart(z, (255, 92, 150), al, bl_).rotate(r, resample=Image.BICUBIC); im.alpha_composite(p, (x - z, max(0, y - z))) if y >= z else im.alpha_composite(p.crop((0, z - y, 2 * z, 2 * z)), (x - z, 0))
A = lambda z: ImageFont.truetype(str(KIT / "fonts/Anton-Regular.ttf"), z)
def words(t, x, y, z, top, bot):
    f_ = A(z); b = f_.getbbox(t, stroke_width=0); lay = Image.new("L", im.size); ImageDraw.Draw(lay).text((x, y), t, font=f_, fill=255); sh = Image.new("L", im.size); ImageDraw.Draw(sh).text((x + 5, y + 12), t, font=f_, fill=235, stroke_width=20, stroke_fill=235); sh = sh.filter(ImageFilter.GaussianBlur(13)); im.paste(Image.new("RGBA", im.size, (48, 4, 44, 255)), mask=sh.point(lambda v: int(v * .85)))
    ol = Image.new("L", im.size); ImageDraw.Draw(ol).text((x, y), t, font=f_, fill=255, stroke_width=11, stroke_fill=255); im.paste(Image.new("RGBA", im.size, (52, 6, 50, 255)), mask=ol); u = np.clip((np.arange(CH) - y - b[1]) / (b[3] - b[1]), 0, 1)[:, None]; gr = (np.array(top) * (1 - u) + np.array(bot) * u).astype(np.uint8); im.paste(Image.fromarray(np.repeat(gr[:, None], CW, 1), "RGB").convert("RGBA"), mask=lay); return x + b[2]
words("TOP 10", 84, 120, 430, (255, 255, 255), (255, 232, 243)); e = words("ROMANCE", 88, 640, 330, (255, 240, 120), (255, 176, 40))
d = ImageDraw.Draw(im); ft = A(120); t = "ANIME 2026"; w_ = d.textlength(t, font=ft); d.rounded_rectangle((92, 1130, 92 + w_ + 90, 1310), 40, fill=(255, 45, 110)); d.text((137, 1220), t, font=ft, fill="white", anchor="lm")
im.convert("RGB").resize((W, H), Image.LANCZOS).save(D / OUT); print(OUT)
