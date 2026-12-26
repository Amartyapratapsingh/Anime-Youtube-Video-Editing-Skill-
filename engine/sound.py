"""Music (our own, played by a recorded orchestra plus made drums), effects and voice. sound.py en|hi -> work/out/LANG.wav
Voice always sits at least 11 dB over music and effects, line by line."""
import sys
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt
import instruments as I
from orchestra import SR, Orchestra, read
import show as V
from plan import D, KIT
from timeline import timeline
B = .5  # one beat: 120 a minute, the same grid the pictures are cut on
# mood: chord roots, minor or major third, tune, running strings, drums 0..3, plucked, choir of strings
C = dict(
 calm=dict(ch=[(41, "M"), (48, "M"), (50, "m"), (46, "M")], drums=1, run=0, pluck="harp", tune=[(72, 2), (69, 1), (72, 1), (74, 2), (76, 2), (77, 3), (76, 1), (74, 4)], lead="flute"),
 sly=dict(ch=[(38, "m"), (46, "M"), (43, "m"), (45, "M")], drums=1, run=0, pluck="violins_pizz", tune=[(74, 1), (77, 1), (76, 1), (74, 1), (70, 2), (69, 2), (67, 1), (70, 1), (69, 6)], lead="violin"),
 tender=dict(ch=[(41, "M"), (45, "m"), (46, "M"), (48, "M")], drums=0, run=0, pluck="piano", tune=[(69, 3), (72, 1), (76, 4), (74, 3), (72, 1), (69, 4)], lead="violin"),
 epic=dict(ch=[(38, "m"), (34, "M"), (41, "M"), (36, "M")], drums=3, run=1, pluck=None, tune=[(62, 3), (65, 1), (69, 4), (70, 2), (69, 2), (65, 4)], lead="horns"),
 rage=dict(ch=[(40, "m"), (40, "m"), (36, "M"), (38, "M")], drums=3, run=1, pluck=None, tune=[(64, 2), (67, 2), (71, 3), (69, 1), (67, 4), (66, 4)], lead="horns"),
 wonder=dict(ch=[(43, "M"), (50, "M"), (52, "m"), (48, "M")], drums=1, run=0, pluck="harp", tune=[(74, 2), (79, 2), (78, 1), (76, 1), (74, 2), (76, 3), (74, 1), (71, 4)], lead="flute"),
 west=dict(ch=[(45, "m"), (43, "M"), (41, "M"), (43, "M")], drums=2, run=1, pluck="celli_pizz", tune=[(69, 3), (72, 1), (76, 3), (74, 1), (72, 2), (71, 2), (69, 4)], lead="horns"),
 dark=dict(ch=[(38, "m"), (39, "M"), (38, "m"), (37, "M")], drums=2, run=1, pluck="piano", tune=[(74, 3), (73, 1), (74, 2), (77, 2), (76, 4), (69, 4)], lead="violins"),
 grand=dict(ch=[(41, "M"), (48, "M"), (50, "m"), (46, "M")], drums=2, run=0, pluck="harp", tune=[(72, 2), (77, 2), (81, 3), (79, 1), (77, 2), (76, 2), (74, 2), (72, 2)], lead="violins"))
KEY = V.KEY; NOISE = np.random.default_rng(8)
st = lambda x: np.repeat(np.asarray(x, np.float32)[:, None], 2, 1) if np.ndim(x) == 1 else np.asarray(x, np.float32)
filt = lambda x, k, f, o=2: sosfilt(butter(o, f, k, fs=SR, output="sos"), x, axis=0)
def lay(b, x, at, g=1.0, pan=0.0):
    x = st(x); i = int(at * SR); j = max(0, -i); m = min(len(x), len(b) - i)
    if m > j: b[i + j:i + m] += x[j:m] * np.float32((g * min(1, 1 - pan), g * min(1, 1 + pan)))

def music(S, T):
    bus = np.zeros((int(T * SR) + SR, 2), np.float32); beat = np.zeros_like(bus); o = Orchestra(bus, 9); rng = np.random.default_rng(3)
    kick = I.drum(50, .45, .35); snap = filt(I.noise(.22), "bandpass", (900, 7000)) * np.exp(-I.U(.22) / .055) + .5 * np.sin(2 * np.pi * 190 * I.U(.22)) * np.exp(-I.U(.22) / .04); hat = filt(I.noise(.06), "highpass", 7500) * np.exp(-I.U(.06) / .014)
    for s in S:
        if s["sc"] == "open": continue
        m = C[V.MOOD.get(s["sc"], "calm")]; a0 = s["start"]; end = a0 + s["dur"]; body = a0 + (1.75 if s["rank"] else 0); bar = 4 * B; n = int(np.ceil((end - a0) / bar)); strong = s["sc"] in V.STRONG
        for i in range(n):
            t = a0 + i * bar; left = min(bar, end - t); r, q = m["ch"][i % 4]; r += KEY; th = 4 if q == "M" else 3; u = i / max(1, n - 1); lift = .75 + .35 * u
            if left < .3: continue
            o.chord((r, r + 12 if r < 44 else r, r + 12 + 7, r + 24 + th), t, left, .30 * lift * (1.25 if strong else 1), attack=.12 if m["drums"] > 1 else .4)
            if m["pluck"]:
                for j in range(int(left / B * 2)): k = [0, 7, 12, 12 + th, 19, 12 + th, 12, 7][j % 8]; o.play(m["pluck"], r + 12 + k + (12 if m["pluck"] in ("harp", "violins_pizz") else 0), t + j * B / 2, .9, .30 if j % 2 == 0 else .22)
            if m["run"]:
                for j in range(int(left / B * 4)): k = [0, 0, 12, 0, 7, 0, 12, 7, 0, 0, 12, 0, 12 + th - 12, 0, 7, 12][j % 16]; o.play("celli_spic", r + k, t + j * B / 4, .12, (.42 if j % 4 == 0 else .28) * lift); j % 2 == 0 and o.play("violas_spic", r + 12 + k, t + j * B / 4, .12, .30 * lift)
            for j in range(int(round(left / B))):
                bt = t + j * B; d = m["drums"]
                if d >= 1 and j % 4 in ((0,) if d == 1 else (0, 2)): lay(beat, kick, bt, .55 + .1 * d)
                if d >= 2 and j % 4 in (1, 3): lay(beat, snap, bt, .20 + .05 * d)
                if d >= 1: lay(beat, hat, bt + B / 2, .10 + .03 * d, .3); d >= 2 and [lay(beat, hat, bt + B * z, .06, -.3) for z in (.25, .75)]
                if d >= 3 and j % 4 == 0: o.hit("taiko2", bt, .22)
                if d >= 3 and i % 4 == 3 and j % 4 == 3: [o.hit("tom", bt + B * z, .16 + .05 * z) for z in (0, .25, .5, .75)]
        at, k = body + 2 * bar if n > 6 else body, 0
        while at < end - 4: at = o.tune(m["lead"], m["tune"], at, B, .34 if m["lead"] != "horns" else .40, up=KEY); k += 1; at += bar * (1 if k % 2 else 2)
        if s["rank"] or s["sc"] in ("bonus", "extra"): o.hit("swell", a0 + .02, .34, end=True); o.hit("bass_drum", a0 + .12, .55); o.hit("gong" if s["sc"] == "1" else "cymbal", a0 + .12, .38 if s["sc"] == "1" else .20)
    e = S[-1]["start"] + S[-1]["dur"]; o.chord((43, 55, 62, 71), e - 3.4, 3.2, .45); o.hit("cymbal", e - 3.4, .3); o.hit("bass_drum", e - 3.4, .5)
    room = I.reverb(1.4, 220, 7000, 4)[:int(1.6 * SR)]; from scipy.signal import fftconvolve
    wet = np.stack([fftconvolve(bus[:, c], room[:, c])[:len(bus)] for c in (0, 1)], 1); x = bus + .22 * wet + beat * .62; x = filt(x, "highpass", 35)
    return x[:int(T * SR)]

def whoosh(d, lo, hi, up=.6): u = np.linspace(0, 1, int(d * SR)); n = NOISE.normal(0, 1, len(u)); w = np.exp(-((u - up) / .2) ** 2); c = lo * (hi / lo) ** u; y = sum(filt(n, "bandpass", (f * .8, f * 1.25)) * np.exp(-(np.log(c / f) / .5) ** 2) for f in np.geomspace(lo, hi, 6)); return y * w
def effects(S, T):
    b = np.zeros((int(T * SR) + SR, 2), np.float32)
    def tick(f=1900): u = I.U(.07); return np.sin(2 * np.pi * f * u) * np.exp(-u / .012)
    for s in S:
        a = s["start"]; at = {l["id"]: a + l["at"] for l in s["lines"]}
        if s["sc"] == "open": continue
        if s["sc"] != "hook": lay(b, whoosh(.7, 250, 5200), a - .40, .55)
        if s["rank"] or s["sc"] == "bonus": lay(b, I.boom(1.8, 40), a + .20, .55); z = (at[s["lines"][1]["id"]] if s["rank"] else a + 1.67) - .12; lay(b, whoosh(.75, 180, 7000, .75), z - .08, .5); lay(b, I.boom(1.0, 55), z + .42, .30)
        if s["sc"] == "hook": [lay(b, I.boom(1.0, 48), t, .45) for t in (a + .02, at[V.TITLE[0]] + .15)]
        if s["sc"] == "sub": c = 1.6 + (s["lines"][0]["at"] + s["lines"][0]["say"] - 1.6) * .62; lay(b, I.click(), a + c, .8); [lay(b, np.sin(2 * np.pi * f * I.U(.9)) * np.exp(-I.U(.9) / .22), a + c + .1 + i * .09, .16) for i, f in enumerate((1318, 1760))]
        for k, q in V.STATS.items():
            if k in at and isinstance(q[0], list): [lay(b, tick(1500 + 130 * i), at[k] + q[2] + .35 + i * .42, .35) for i in range(len(q[0]))]
        if s["sc"] == "extra": [lay(b, whoosh(.4, 500, 5000), at[k] - .15, .28) for k in V.NEAR]
        if s["sc"] == "bonus" and V.BONUS.get("click"): lay(b, I.click(), next(a + l["at"] + l["say"] for l in s["lines"] if l["id"] == V.BONUS["click"]) + .12, .8)
        if s["sc"] == "outro": [lay(b, tick(900 + 60 * i), a + .4 + .11 * i, .22) for i in range(10)]
    return b[:int(T * SR)]

def rec(name, speed=1.0, d=None):
    """A recorded sound of yours from sfx/ or ~/.cache/anime-top10-video/sfx; speed below 1 is lower and longer. Starts at its first loud moment."""
    import subprocess
    f = next((q for l in (D / "sfx", KIT / "sfx") if l.exists() for q in sorted(l.rglob("*")) if name in str(q.relative_to(l)) and q.suffix.lower() in (".wav", ".mp3", ".flac")), None)
    if not f: print("no sound file for", name, "- left out"); return None
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "2", "-ar", str(int(SR / speed)), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy(); e = np.abs(x).max(1); x = x[max(0, int(np.argmax(e > e.max() * .12)) - int(.003 * SR)):]; x = x[:int(d * SR)] if d else x; q = min(len(x), int(.06 * SR)); x[-q:] *= np.linspace(1, 0, q)[:, None]; return x / (np.abs(x).max() + 1e-6)

def soft_opening(n, d):
    """A quiet cold open for love stories: a music box line on the piano, harp, strings that rise to the biggest moment, two heartbeats before it, and a breath before the talking."""
    m = np.zeros((n, 2), np.float32); b = np.zeros_like(m); o = Orchestra(m, 21); cut = np.cumsum([0] + [x for _, x in V.OPEN])[:-1]; big = float(cut[V.OPEN_BIG]); ch = [(53, 57, 60), (50, 53, 57), (46, 50, 53), (48, 52, 55)]
    for i in range(int((d - .6) / .5)):
        t = i * .5; k = ch[int(t / 2) % 4]; u = t / d
        if big - .55 < t < big - .02: continue
        o.play("piano", (k[2] + 24, k[0] + 24, k[1] + 24, k[2] + 12)[i % 4], t, 1.6, .30 + .15 * u); t > big and o.play("harp", k[i % 3] + 12 + 12 * (i // 3 % 2), t + .25, 1.0, .34)
        if i % 4 == 0: o.play("bass", k[0] - 12, t, 1.9, .22 + .25 * u, attack=.3); [o.play(q, z, t, 1.95, .20 + .30 * u, attack=.5) for q, z in (("celli", k[0]), ("violas", k[1] + 12))]
    for z, k in enumerate((72, 77, 81, 84)): o.play("violins", k, big + z * .5, max(1, d - .5 - big - z * .5), .34, attack=.25)
    h = I.heart(); [lay(b, h, big - x, .5) for x in (1.5, .75)]; o.hit("swell", big, .45, end=True); o.hit("cymbal", big, .16); [lay(b, whoosh(.8, 200, 2600, .6), t - .45, .10) for t in cut[1:]]
    for name, at, g, q in V.OPEN_SFX:
        x = rec(name, q.get("speed", 1.0), q.get("d")); x is not None and lay(b, x, at, g, q.get("pan", 0.0))
    from scipy.signal import fftconvolve
    room = I.reverb(1.8, 200, 6000, 6)[:int(2 * SR)]; wet = np.stack([fftconvolve(m[:, c], room[:, c])[:n] for c in (0, 1)], 1); x = m + .3 * wet; x = x * (.16 / (np.sqrt(np.mean(x ** 2)) + 1e-6)) + b * .6; k = int((d - .35) * SR); q = int(.35 * SR); x[k:k + q] *= np.linspace(1, 0, q)[:, None]; x[k + q:] = 0; return x.astype(np.float32)

def scenes(S, n, voice):
    """The characters' own voices, brought to the narrator's loudness, and where they are."""
    import subprocess
    b = np.zeros((n, 2), np.float32); env = np.zeros(n, np.float32)
    for s in S:
        for a, e, q in s.get("talk", []):
            i = int((s["start"] + a) * SR); m = int((e - a) * SR); x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{q['a']:.3f}", "-t", f"{e - a:.3f}", "-i", str(D / f"trailers/{q['src']}.mp4"), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)[:m].copy()
            p = np.sqrt(np.convolve(x.mean(1) ** 2, np.ones(4800) / 4800, "same")); x *= 10 ** ((voice - 20 * np.log10(np.percentile(p, 85) + 1e-6)) / 20 + .05); f = int(.09 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-2 * f:] *= np.linspace(1, 0, 2 * f)[:, None]; b[i:i + len(x)] += np.tanh(x * 1.2) / 1.2; env[i:i + m] = 1
    k = int(.2 * SR); return b, np.convolve(np.pad(env, (k, k), "edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "valid")[:n] if env.any() else env

def opening(n, d):
    """The cold open. A quiet first shot, then drums and low strings that build, a hole just before the biggest moment, and silence just before the talking.
    show.OPEN_SFX puts recorded sounds on exact frames. Without it, made sounds land on every cut."""
    b = np.zeros((n, 2), np.float32); m = np.zeros_like(b); o = Orchestra(m, 21); cut = np.cumsum([0] + [x for _, x in V.OPEN])[:-1]; big = float(cut[V.OPEN_BIG]); go = float(cut[1])
    for name, at, g, q in V.OPEN_SFX:
        x = rec(name, q.get("speed", 1.0), q.get("d"))
        if x is None: continue
        if "high" in q: x = filt(x, "highpass", q["high"])
        if "low" in q: x = filt(x, "lowpass", q["low"])
        if q.get("rise"): x = x * np.linspace(0, 1, len(x))[:, None] ** 1.6
        lay(b, x, at, g, q.get("pan", 0.0))
    if not V.OPEN_SFX:
        for i, t in enumerate(cut[1:], 1): w = whoosh(.55, 220, 6000, .7); lay(b, w / np.abs(w).max(), t - .38, .45, (-.25, .25)[i % 2]); lay(b, I.boom(1.1, 46), t, .45)
    lay(b, I.boom(2.4, 34), big, .8); r = I.rise(.9); lay(b, r / np.abs(r).max(), big - .92, .35); r = I.rise(1.1); lay(b, r / np.abs(r).max(), d - 1.14, .3)
    for i in range(int((d - .1 - go) / .25)):
        t = go + i * .25; u = i * .25 / (d - go)
        if big - .2 < t < big + .45: continue
        o.play("celli_spic", 40 + (0, 0, 7, 0, 12, 0, 7, 3)[i % 8], t, .12, .34 + .32 * u); i % 2 == 0 and o.play("violas_spic", 52 + (0, 7, 12, 3)[i // 2 % 4], t, .12, .26 + .3 * u)
        if i % 4 == 0: o.hit("taiko", t, .22 + .22 * u)
        elif i % 4 == 3 and u > .35: o.hit("taiko2", t, .16 + .14 * u)
    o.play("bass", 28, go, max(.5, big - .2 - go), .45, attack=.3); o.play("bass", 28, big + .5, max(.5, d - big - .7), .5); o.play("trombones", 40, .7 * d, .28 * d, .34, swell=(.3, 1)); o.play("horns", 52, .81 * d, .17 * d, .4, swell=(.3, 1)); o.hit("swell", d - .06, .4, end=True)
    room = I.reverb(1.1, 200, 6500, 6)[:int(1.3 * SR)]; from scipy.signal import fftconvolve
    wet = np.stack([fftconvolve(b[:, c], room[:, c])[:n] for c in (0, 1)], 1); x = np.tanh((b + .18 * wet) * 1.1) * .9 + m * (.16 / (np.sqrt(np.mean(m[int(go * SR):int(d * SR)] ** 2)) + 1e-6)) * .55; k = int((d - .05) * SR); q = int(.05 * SR); x[k:k + q] *= np.linspace(1, 0, q)[:, None]; x[k + q:] = 0; return x.astype(np.float32)

db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)
def main(lang):
    S, T = timeline(lang); n = int(T * SR); v = np.zeros(n, np.float32)
    for s in S:
        for p in s["audio"]:
            x = read(D / p["take"])[:, 0]; i = int((s["start"] + p["at"]) * SR); j = max(0, -i); m = min(len(x), n - i); v[i + j:i + m] += x[j:m]
    v = filt(v, "highpass", 75); L = [(s["start"] + l["at"], s["start"] + l["at"] + l["say"], l["id"]) for s in S for l in s["lines"]]
    mu, fx = music(S, T), effects(S, T); voice = np.median([db(v[int(a * SR):int(b * SR)]) for a, b, _ in L]); full = db(mu); mu *= 10 ** ((voice - 5.5 - full) / 20)  # music alone, when nobody speaks
    env = np.zeros(n, np.float32)
    for a, b, _ in L: env[max(0, int((a - .10) * SR)):int((b + .16) * SR)] = 1
    k = int(.16 * SR); env = np.convolve(np.pad(env, (k, k), "edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "valid")[:n]; duck = 10 ** (-10.5 * env / 20)[:, None]; fd = 10 ** (-5 * env / 20)[:, None]
    dip = sosfiltfilt(butter(1, (900, 3600), "bandpass", fs=SR, output="sos"), mu, axis=0) * .45 * env[:, None]; bed = (mu - dip) * duck + fx * .5 * fd
    for a, b, i in L:  # every line on its own: never less than 11 dB under the voice
        p, q = int(a * SR), int(b * SR); gap = db(v[p:q]) - db(bed[p:q])
        if gap < 11: f = int(.12 * SR); g = np.ones(q - p + 2 * f, np.float32) * 10 ** ((gap - 11.3) / 20); g[:f] = np.linspace(1, g[f], f); g[-f:] = np.linspace(g[f], 1, f); lo = max(0, p - f); hi = min(n, q + f); bed[lo:hi] *= g[lo - (p - f):lo - (p - f) + hi - lo, None]
    if S[0]["sc"] == "open": dop = S[0]["dur"]; ns = int((dop + .5) * SR); op = (soft_opening if V.OPEN_SOFT else opening)(ns, dop); op *= 10 ** ((voice + 1.5 - db(op[:int(dop * SR)])) / 20); bed[:ns] += op  # the opening is as loud as the talking that follows
    talk, quiet = scenes(S, n, voice); bed = bed * (1 - quiet)[:, None] + talk  # while the characters speak there is no music of ours
    gaps = [(round(float(db(v[int(a * SR):int(b * SR)]) - db(bed[int(a * SR):int(b * SR)])), 1), i) for a, b, i in L]; print(lang, "voice over music, smallest:", sorted(gaps)[:5], "middle:", np.median([g for g, _ in gaps]))
    x = st(v) + bed; f = int(.8 * SR); x[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.3; x[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; pk = np.abs(x).max(); x = x / pk * .9
    import subprocess; raw = str(D / f"work/out/{lang}-raw.wav"); w = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", raw], input=x.astype("<f4").tobytes(), check=True)
    import json, re; r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(re.search(r"\{[^{}]+\}", r)[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"volume={-14 - float(j['input_i']):.2f}dB,alimiter=limit=0.82:attack=3:release=60:level=false", "-ar", "48000", "-c:a", "pcm_s24le", str(D / f"work/out/{lang}.wav")], check=True); Path(raw).unlink(); print(lang, "sound made", round(T, 1), "s; was", j["input_i"], "LUFS")
if __name__ == "__main__":
    for l in sys.argv[1:]: main(l)
