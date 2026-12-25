"""Splits each trailer into single shots and keeps the ones without writing. python3 shots.py ANIME... -> work/shots/ANIME.json and picture sheets"""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from plan import D, KIT, crop, words
W = D / "work"; (W / "shots").mkdir(parents=True, exist_ok=True)
FONT = ImageFont.truetype(str(KIT / "fonts/BarlowCondensed-Bold.ttf"), 22)

def cuts(n):
    f = W / f"shots/{n}.scd"
    if not f.exists():
        r = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-i", str(D / f"trailers/{n}.mp4"), "-vf", "scale=320:-2,scdet=threshold=0:sc_pass=0,signalstats,metadata=print:file=-", "-an", "-f", "null", "-"], capture_output=True, text=True, check=True).stdout
        rows, t = [], None
        for l in r.splitlines():
            if m := re.search(r"pts_time:([\d.]+)", l): t = float(m[1]); rows.append([t, 0, 0, 0])
            elif "scd.score=" in l: rows[-1][1] = float(l.split("=")[1])
            elif "signalstats.YAVG=" in l: rows[-1][2] = float(l.split("=")[1])
            elif "signalstats.YDIF=" in l: rows[-1][3] = float(l.split("=")[1])
        f.write_text(json.dumps(rows))
    return json.loads(f.read_text())

def shots(n):
    R = cuts(n); T = [l.split("\t") for l in (W / f"text/{n}.tsv").read_text().splitlines()]
    text = [((int(p[0][-9:-4]) - 1) / 3, len(re.sub(r"\W", "", words(n, p[2])))) for p in T]
    b = [0.0] + [r[0] for i, r in enumerate(R) if i and r[1] > 9 and r[1] >= max(x[1] for x in R[max(0, i - 3):i + 4])] + [R[-1][0]]
    out = []
    for a, e in zip(b, b[1:]):
        if e - a < .75: continue
        rows = [r for r in R if a + .05 <= r[0] < e - .05]; y = [r[2] for r in rows]
        if any(c >= 2 and a - .18 <= t <= e + .18 for t, c in text): continue
        if min(y) < 14 and sorted(y)[len(y) // 2] < 22 or sorted(y)[len(y) // 2] > 225: continue
        out.append(dict(src=n, a=round(a + .04, 3), e=round(e - .06, 3), move=round(sum(r[3] for r in rows) / len(rows), 1), y=round(sum(y) / len(y))))
    return out

def frame(j):
    s, t = j; r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(D / f"trailers/{s}.mp4"), "-frames:v", "1", "-vf", ("crop={2}:{3}:{0}:{1},".format(*crop(s)) if crop(s) else "") + "scale=256:144:force_original_aspect_ratio=decrease,pad=256:144:-1:-1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (256, 144), r) if len(r) == 256 * 144 * 3 else Image.new("RGB", (256, 144))

if __name__ == "__main__":
    for an in sys.argv[1:]:
        N = sorted(p.stem for p in (D / "trailers").glob(f"{an}-*.mp4") if (W / f"text/{p.stem}.tsv").exists())
        with ThreadPoolExecutor(4) as ex:
            S = [s for x in ex.map(shots, N) for s in x]
            (W / f"shots/{an}.json").write_text(json.dumps(S))
            F = list(ex.map(frame, [(s["src"], s["a"] + (s["e"] - s["a"]) * k) for s in S for k in (.12, .85)]))
        print(an, N, len(S), "clean shots", round(sum(s["e"] - s["a"] for s in S)), "s")
        for pg in range(0, len(S), 50):
            im = Image.new("RGB", (5 * 520, 10 * 148), "black"); d = ImageDraw.Draw(im)
            for i, s in enumerate(S[pg:pg + 50]):
                x, y = i % 5 * 520, i // 5 * 148; im.paste(F[2 * (pg + i)], (x, y)); im.paste(F[2 * (pg + i) + 1], (x + 256, y))
                d.text((x + 4, y + 2), f"{pg + i}  {s['src'][-1]}:{s['a']:.0f}s  {s['e'] - s['a']:.1f}s", font=FONT, fill="yellow", stroke_width=3, stroke_fill="black")
            im.save(W / f"shots/{an}-p{pg // 50}.jpg", quality=88)
