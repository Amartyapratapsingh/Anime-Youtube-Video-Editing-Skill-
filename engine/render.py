"""Draws the video, one section per process. ./film.sh LANG runs them all. render.py LANG SECTION... -> work/out/LANG-SECTION.mp4 (1080p, 60 pictures a second)"""
import os, subprocess, sys
if sys.platform == "darwin" and "DYLD_FALLBACK_LIBRARY_PATH" not in os.environ: os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = "/opt/homebrew/lib"; os.execv(sys.executable, [sys.executable] + sys.argv)  # better letter spacing with fribidi; macOS drops the setting on the way here
from functools import lru_cache
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import show as V
from plan import D, KIT, shot
from timeline import timeline
W, H, FPS = 1920, 1080, 60; cv2.setNumThreads(2)
F = dict(big="Anton-Regular.ttf", mid="BarlowCondensed-Bold.ttf", low="BarlowCondensed-SemiBold.ttf"); RANK = V.RANK
clip = lambda x, a=0.0, b=1.0: min(b, max(a, x)); prog = lambda t, a, d: clip((t - a) / d); out3 = lambda p: 1 - (1 - p) ** 3; out5 = lambda p: 1 - (1 - p) ** 5; inout = lambda p: p * p * (3 - 2 * p)

@lru_cache(None)
def font(k, s): return ImageFont.truetype(str(KIT / "fonts" / F[k]), s)
@lru_cache(400)
def text(s, k, size, col=(255, 255, 255), track=0, shadow=True):
    """A picture of the words: colour (blue first, already multiplied) and cover, with a soft shadow."""
    f = font(k, size); pad = 36; w = int(sum(f.getlength(c) + track for c in s) if track else f.getlength(s)) + 2 * pad; a, d = f.getmetrics(); im = Image.new("L", (w, a + d + 2 * pad)); dr = ImageDraw.Draw(im)
    if track:
        x = pad
        for c in s: dr.text((x, pad), c, font=f, fill=255); x += f.getlength(c) + track
    else: dr.text((pad, pad), s, font=f, fill=255)
    m = np.asarray(im, np.float32) / 255; sh = cv2.GaussianBlur(m, (0, 0), 9) * .75 if shadow else m * 0; sh = np.roll(sh, 4, 0); al = m + sh * (1 - m)
    return (m[..., None] * np.float32(col[::-1])), al[..., None], pad

def put(fr, t3, x, y, a=1.0, clip_y=None):
    """Lays words on the picture. clip_y=(top, bottom): only what is between shows, for text that rises out of a line."""
    c, al, pad = t3; h, w = al.shape[:2]; x, y = int(round(x)) - pad, int(round(y)) - pad; y0, y1, x0, x1 = max(0, y), min(H, y + h), max(0, x), min(W, x + w)
    if clip_y: y0, y1 = max(y0, int(clip_y[0])), min(y1, int(clip_y[1]))
    if y1 <= y0 or x1 <= x0 or a <= .003: return
    s = (slice(y0 - y, y1 - y), slice(x0 - x, x1 - x)); R = fr[y0:y1, x0:x1]; R[:] = np.clip(R * (1 - al[s] * a) + c[s] * a, 0, 255).astype(np.uint8)
size = lambda t3: (t3[1].shape[1] - 2 * t3[2], t3[1].shape[0] - 2 * t3[2])
def box(fr, x, y, w, h, col, a=1.0):
    x0, y0, x1, y1 = [int(round(v)) for v in (max(0, x), max(0, y), min(W, x + w), min(H, y + h))]
    if x1 > x0 and y1 > y0: R = fr[y0:y1, x0:x1]; R[:] = (R * (1 - a) + np.float32(col[::-1]) * a).astype(np.uint8)
@lru_cache(None)
def shade(kind):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); x /= W; y /= H
    s = dict(title=.80 * np.clip((y - .48) / .45, 0, 1) ** 1.2 * np.clip(1.25 - x, 0, 1), right=.78 * np.clip((x - .45) / .32, 0, 1), centre=.55 * np.exp(-((x - .5) / .42) ** 2 - ((y - .5) / .33) ** 2), tag=.5 * np.clip(1 - x / .38, 0, 1) * np.clip(1 - y / .20, 0, 1))[kind]
    return s[..., None]
def dim(fr, kind, a):
    if a > .003: fr[:] = (fr * (1 - shade(kind) * a)).astype(np.uint8)

class Film:
    """Plays the cuts of a section one after another as 60 pictures a second."""
    def __init__(s, cuts, w=W, h=H): s.c, s.w, s.h, s.i, s.p, s.left, s.last, s.short = cuts, w, h, 0, None, 0, None, 0; s.begun = 0.0; s.made = 0
    def next(s):
        while s.left == 0:
            if s.p: s.p.stdout.close(); s.p.wait()
            if s.i >= len(s.c): return s.last
            c = s.c[s.i]; s.i += 1; s.begun += c["d"]; s.left = round(s.begun * FPS) - s.made; cr = "crop={2}:{3}:{0}:{1},".format(*c["crop"]) if c["crop"] else ""
            s.p = subprocess.Popen(["ffmpeg", "-v", "fatal", "-threads", "2", "-ss", f"{c['ss']:.3f}", "-i", c["src"], "-t", f"{c['d'] + .3:.3f}", "-an", "-vf", f"{cr}scale={s.w}:{s.h}:force_original_aspect_ratio=increase:flags=lanczos,crop={s.w}:{s.h},setsar=1,fps={FPS}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        b = s.p.stdout.read(s.w * s.h * 3); s.left -= 1; s.made += 1
        if len(b) == s.w * s.h * 3: s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3)
        else: s.short += 1
        return s.last

class Number:
    """The rank as a window: the anime plays inside the number, then we fly through it."""
    def __init__(s, word, col):
        f = font("big", 860 if len(word) <= 2 else 560); im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); b = d.textbbox((0, 0), word, font=f); d.text(((W - b[2] - b[0]) / 2, (H - b[3] - b[1]) / 2), word, font=f, fill=255)
        s.m = np.asarray(im); e = cv2.distanceTransform((s.m > 127).astype(np.uint8), cv2.DIST_L2, 5); yy, xx = np.mgrid[0:H, 0:W]; e = e - .02 * np.hypot(xx - W / 2, yy - H / 2); s.fy, s.fx = np.unravel_index(int(np.argmax(e)), e.shape); s.col = np.float32(col[::-1])
        s.line = cv2.subtract(cv2.dilate(s.m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))), s.m); g = (np.add(*np.mgrid[0:H, 0:W]) % 26 < 2).astype(np.float32); s.hatch = (g * .05)[..., None] * s.col
    def warp(s, m, k, u):
        cx, cy = (1 - u) * W / 2 + u * s.fx, (1 - u) * H / 2 + u * s.fy; M = np.float32([[k, 0, W / 2 - k * W / 2 if u == 0 else cx - k * cx], [0, k, H / 2 - k * H / 2 if u == 0 else cy - k * cy]]); r = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
        return np.clip((r - .5) * max(1, k * .6) + .5, 0, 1)[..., None] if k > 1.6 else r[..., None]
    def draw(s, fr, t, z0, zd=.55):
        if t >= z0 + zd: return fr
        p = prog(t, 0.18, .34); k = 1.32 - .32 * (1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2) + .035 * max(0, t - .5); u = prog(t, z0, zd); u2 = u ** 1.6
        if u > 0: k *= float(np.exp(np.log(26) * u2))
        m = s.warp(s.m, k, 1.0 if u > 0 else 0.0) if u == 0 or k > 1.05 else s.warp(s.m, k, 1.0); ln = s.warp(s.line, k, 1.0 if u > 0 else 0.0)
        bg = cv2.resize(cv2.GaussianBlur(cv2.resize(fr, (96, 54), interpolation=cv2.INTER_AREA), (0, 0), 3), (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) * .20 + s.col * .045 + s.hatch
        lift = 1 - u; ins = np.minimum(255, fr * (1 + .22 * lift) + 26 * lift)
        return (np.minimum(255, bg + s.col * ln) * (1 - m) + ins * m).astype(np.uint8)

@lru_cache(None)
def pill(w, h):
    S = 4; im = Image.new("L", (w * S, h * S)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w * S - 1, h * S - 1), h * S // 2, fill=255); return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32)[..., None] / 255

@lru_cache(None)
def fits(words, k, sz, wide):
    """The largest letter size, not above sz, at which the words are no wider than that."""
    while size(text(words, k, sz))[0] > wide: sz -= 4
    return sz

def title(fr, t, a, b, r):
    """Name of the anime, rising out of a line at the bottom left and sinking back."""
    if not a <= t <= b + .5: return
    v = out5(prog(t, a, .5)) * (1 - inout(prog(t, b, .4))); dim(fr, "title", v); _, _, name, second, facts, col = r; sz = 128 if len(name) < 25 else 104 if len(name) < 34 else 88; sz = fits(name, "big", sz, 1640)
    T1, T2, T3 = text(name, "big", sz), text(second, "big", 66, col), text(facts, "low", 44, (236, 236, 240)); y3 = 940; y2 = y3 - 92; y1 = y2 - size(T1)[1] + 6
    for i, (x, y) in enumerate(((T1, y1), (T2, y2), (T3, y3))):
        p = out5(prog(t, a + .09 * i, .55)) * (1 - inout(prog(t, b + .05 * (2 - i), .3))); h = size(x)[1]; put(fr, x, 128, y + (1 - p) * h, min(1, p * 1.6), (y - 20, y + h + 22))
    if r[1] in V.DUB: q = out5(prog(t, a + .3, .45)) * (1 - inout(prog(t, b, .3))); q > .02 and badge(fr, 128 + size(T3)[0] + 34, y3 - 4 + 24 * (1 - q), V.DUB[r[1]], q)
    h = (y3 + 58) - (y1 + 26); box(fr, 92, y1 + 26 + h * (1 - v), 9, h * v, col)

def badge(fr, x, y, ok, v):
    """ENGLISH DUB: YES in green, or NO in grey, next to the facts."""
    T = text("ENGLISH DUB: " + ("YES" if ok else "NO"), "mid", 42, (12, 20, 14) if ok else (235, 235, 240), shadow=False); w, h = size(T); col = np.float32((110, 226, 120) if ok else (96, 92, 90)); m = pill(w + 48, 60) * v; y = int(y); x = int(x); R = fr[y:y + 60, x:x + w + 48]; R[:] = (R * (1 - m) + col * m).astype(np.uint8); put(fr, T, x + 24, y + 30 - h / 2 - 1, v)

def subtitle(fr, t, a, q):
    for s, e, words in q.get("sub", []):
        if a + s <= t < a + e:
            v = min(1, (t - a - s) / .08, (a + e - t) / .08); L = words.split("|")
            for i, l in enumerate(L): T = text(l, "mid", 62); put(fr, T, 960 - size(T)[0] / 2, 985 - 66 * (len(L) - i), max(0, v))

def tag(fr, t, a, end, n, name, col):
    v = out3(prog(t, a, .45)) * (1 - prog(t, end - .5, .2))
    if v <= 0: return
    dim(fr, "tag", v); A, B = text(n, "big", 50, (12, 12, 16), shadow=False), text(name, "mid", 42); w = size(A)[0] + 34; x = 70 - 60 * (1 - v); box(fr, x, 52, w, 66, col, v); put(fr, A, x + 17, 52 + 33 - size(A)[1] / 2, v); put(fr, B, x + w + 20, 52 + 33 - size(B)[1] / 2 - 1, v)

def wipe(fr, p, enter, col):
    """A slanted dark blade with a coloured edge. enter False: it covers the picture from the right; True: it leaves to the left."""
    e = inout(p); lean = 260; x = (W + lean + 60) * (1 - e) - lean - 30; tri = lambda a, b: np.int32([[a + lean, -2], [b + lean, -2], [b, H + 2], [a, H + 2]]); far = W + 2 * lean
    a, b = (x, far) if not enter else (-far, x); edge = -1 if not enter else 1
    cv2.fillConvexPoly(fr, tri(a, b), (18, 13, 12), cv2.LINE_AA); c = tuple(int(v) for v in col[::-1]); cv2.fillConvexPoly(fr, tri(x, x + edge * 34), c, cv2.LINE_AA); cv2.fillConvexPoly(fr, tri(x + edge * 52, x + edge * 62), c, cv2.LINE_AA)

def slam(fr, t, a, b, big, small, col=(255, 255, 255), sz=300, above=False):
    """Big words in the middle that land hard."""
    if not a <= t < b: return
    p = out5(prog(t, a, .28)); o = 1 - prog(t, b - .16, .16); dim(fr, "centre", p * o); T1 = text(big, "big", fits(big, "big", sz, 1720), col); w, h = size(T1); y = 540 - h / 2 - (40 if small else 0); put(fr, T1, 960 - w / 2, y + 46 * (1 - p), p * o)
    if small: T2 = text(small, "mid", 74, track=6); put(fr, T2, 960 - size(T2)[0] / 2, (y - 50 if above else y + h + 4) + 30 * (1 - out5(prog(t, a + .1, .3))), out5(prog(t, a + .1, .3)) * o)

def stat(fr, t, a, b, big, small, col):
    if not a <= t < b: return
    p = out5(prog(t, a, .4)); o = 1 - prog(t, b - .3, .3); v = p * o; dim(fr, "right", v); T1, T2 = text(big, "big", 220, col), text(small, "mid", 58); x = 1800; put(fr, T1, x - size(T1)[0] + 70 * (1 - p), 380, v); put(fr, T2, x - size(T2)[0] + 100 * (1 - p), 380 + size(T1)[1] - 6, v); box(fr, x - 200 * p, 380 + size(T1)[1] + 82, 200 * p, 8, col, o)

def rows(fr, t, a, b, items, head, col):
    if not a <= t < b: return
    o = 1 - prog(t, b - .3, .3); dim(fr, "right", out3(prog(t, a, .4)) * o); T = text(head, "mid", 46, col); put(fr, T, 1800 - size(T)[0], 226, out3(prog(t, a, .4)) * o)
    for i, (n, v) in enumerate(items):
        p = out5(prog(t, a + .35 + i * .42, .35)) * o; y = 306 + i * 92; box(fr, 1190 + 60 * (1 - p), y + 84, 610, 2, (255, 255, 255), .25 * p); A, B = text(n, "mid", 50), text(v, "big", 58, col); put(fr, A, 1190 + 60 * (1 - p), y + 42 - size(A)[1] / 2, p); put(fr, B, 1800 - size(B)[0] + 60 * (1 - p), y + 42 - size(B)[1] / 2, p)

def subscribe(fr, t, a, click, end):
    if t < a: return
    p = prog(t, a, .4); k = 1 + 2.4 * (p - 1) ** 3 + 1.4 * (p - 1) ** 2; o = 1 - prog(t, end - .6, .25); done = t >= click; k *= 1 - .07 * np.exp(-((t - click) / .07) ** 2); w, h = int(620 * max(.05, k)), int(140 * max(.05, k)); x, y = 960 - w // 2, 820 - h // 2
    m = pill(w, h) * o; R = fr[y:y + h, x:x + w]; R[:] = (R * (1 - m) + np.float32((66, 62, 60) if done else (38, 28, 230)) * m).astype(np.uint8); T = text(("SUBSCRIBE", "SUBSCRIBED")[done], "mid", 84, shadow=False); k > .9 and put(fr, T, 960 - size(T)[0] / 2, 820 - size(T)[1] / 2 - 2, o)
    c = prog(t, click - .7, .6); q = inout(c); cx, cy = 1500 - 330 * q, 1010 - 160 * q
    if 0 < c and o > 0: pts = np.float32([[0, 0], [0, 58], [14, 46], [24, 68], [34, 63], [24, 42], [42, 42]]) * (1 - .12 * np.exp(-((t - click) / .07) ** 2)) + (cx, cy); cv2.fillPoly(fr, [np.int32(pts * 16)], (255, 255, 255), cv2.LINE_AA, 4); cv2.polylines(fr, [np.int32(pts * 16)], True, (20, 20, 20), 3, cv2.LINE_AA, 4)

def outro(S, lang, pipe):
    N = round(S["dur"] * FPS); cw, ch, gx, gy = 344, 194, 18, 58; x0, y0 = (W - 5 * cw - 4 * gx) // 2, 330; films = []
    for r in reversed(RANK):
        c, left, k, ks = [], S["dur"], 0, V.GRID[r[1]].split()
        while left > 1e-6: s = shot(r[1], ks[k % len(ks)]); d = min(left, 2.5, int((s["e"] - s["a"]) / .25) * .25); c.append(dict(src=s["src"], ss=s["a"], d=d, crop=s["crop"])); left -= d; k += 1
        films.append(Film(c, cw, ch))
    head, low = V.OUTRO; base = np.full((H, W, 3), (20, 14, 13), np.uint8)
    for i in range(N):
        t = i / FPS; fr = base.copy(); T = text(head, "big", 104); p = out5(prog(t, .3, .5)); put(fr, T, 960 - size(T)[0] / 2, 110 + 40 * (1 - p), p)
        for j, (r, f) in enumerate(zip(reversed(RANK), films)):
            pic = f.next(); q = out3(prog(t, .35 + .11 * (9 - j), .4)); x, y = x0 + j % 5 * (cw + gx), y0 + j // 5 * (ch + gy)
            if q <= 0: continue
            yy = int(y + 40 * (1 - q)); R = fr[yy:yy + ch, x:x + cw]; R[:] = (R * (1 - q) + pic * q).astype(np.uint8); lw = 5 if j == 0 else 0; lw and cv2.rectangle(fr, (x, yy), (x + cw, yy + ch), RANK[-1][5][::-1], lw, cv2.LINE_AA)
            n = text(r[0], "big", 40, (12, 12, 16), shadow=False); w = size(n)[0] + 24; box(fr, x, yy + ch - 26, w, 52, r[5], q); put(fr, n, x + 12, yy + ch - size(n)[1] / 2, q)
        T = text(low, "mid", 58, RANK[-1][5], track=5); p = out3(prog(t, 1.6, .5)); put(fr, T, 960 - size(T)[0] / 2, 880, p)
        if t < .3: wipe(fr, t / .3, True, RANK[-1][5])
        k = 1 - prog(t, S["dur"] - .9, .8); pipe.write((fr * k).astype(np.uint8).tobytes() if k < 1 else fr.tobytes())

def section(lang, sc):
    S = {s["sc"]: s for s in timeline(lang)[0]}; order = list(S); s = S[sc]; at = {l["id"]: l["at"] for l in s["lines"]}; end = {l["id"]: l["at"] + l["say"] for l in s["lines"]}; r = s["rank"]; dur = s["dur"]; N = round(dur * FPS)
    colour = lambda k: (S[k]["rank"] or (0,) * 5 + ((255, 70, 70),))[5]; nxt = order[order.index(sc) + 1] if sc != "outro" else None; mine = (255, 214, 110) if sc == "hook" else colour(sc); OUT = D / f"work/out/{lang}-{sc}.mp4"; OUT.parent.mkdir(parents=True, exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-threads", "4", "-g", "60", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", str(OUT) + ".part.mp4"], stdin=subprocess.PIPE)
    if sc == "outro": outro(s, lang, enc.stdin)
    else:
        film = Film(s["cuts"]); num = Number(r[0], r[5]) if r else Number("BONUS", mine) if sc == "bonus" else None; L = [l["id"] for l in s["lines"]]; z0 = (at[L[1]] - .12) if r else 1.55; wd = lambda i, k: next(l for l in s["lines"] if l["id"] == i)["at"] + next(l for l in s["lines"] if l["id"] == i)["words"][k][1]
        for i in range(N):
            t = i / FPS; fr = film.next().copy()
            if num: fr = num.draw(fr, t, z0)
            if r:
                gone = at[L[2]] - .15 if L[2] in V.STATS else s["talk"][0][0] - .45 if s["talk"] else end[L[1]] + 2.0; title(fr, t, z0 + .35, gone, r); tag(fr, t, gone + .5, dur, r[0], V.SHORT.get(r[1], r[2]), r[5])
            for k, q in V.STATS.items():
                if k in at: (rows if isinstance(q[0], list) else stat)(fr, t, at[k] + q[2], end[k] + q[3], q[0], q[1], (r or V.RANK[-1])[5])
            for a, _, q in s.get("talk", []): subtitle(fr, t, a, q)
            if sc == "extra": [title(fr, t, at[k] + .05, end[k] - .15, v) for k, v in V.NEAR.items()]
            if sc == "bonus": tag(fr, t, 3.2, at[V.BONUS["until"]], "BONUS", V.BONUS["tag"], mine)
            if sc == "hook":
                k, big, small, sz = V.TITLE; slam(fr, t, at[k] + .15, at[k] + 3.0, big, small, (255, 255, 255), sz)
            if sc == "sub": subscribe(fr, t, 1.6, 1.6 + (end[L[0]] - 1.6) * .62, dur)
            if t < .3 and sc not in ("open", "hook"): wipe(fr, t / .3, True, mine)
            if t > dur - .3 and sc != "open": wipe(fr, (t - dur + .3) / .3, False, colour(nxt) if nxt != "outro" else RANK[-1][5])
            enc.stdin.write(fr.tobytes())
        film.short > 2 and print("SHORT", lang, sc, film.short, "pictures held")
    enc.stdin.close(); assert enc.wait() == 0; (D / f"{OUT}.part.mp4").rename(OUT); print("made", OUT.name, N, flush=True)

if __name__ == "__main__":
    for sc in sys.argv[2:]: section(sys.argv[1], sc)
