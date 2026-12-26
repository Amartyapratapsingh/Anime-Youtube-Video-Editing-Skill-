"""The energetic mix: a driving track that builds and drops with the story, an up-front voice, clean impacts. No jokes in the sound. -> work/out/en.wav"""
import json, re, subprocess
import numpy as np
import sound as Z, instruments as I
from orchestra import SR, Orchestra, read
from timeline import timeline
from pathlib import Path
D = Z.D; lay, filt, st, db = Z.lay, Z.filt, Z.st, Z.db; FULL = timeline("en")[0]; S = FULL[:1]; s = S[0]; T = s["dur"]; n = int(T * SR); B = .5; LIB = D / "sfx"
at = {l["id"]: l["at"] for l in s["lines"]}; end = {l["id"]: l["at"] + l["say"] for l in s["lines"]}; (a1, b1, _), (a2, b2, _) = s["talk"]; q4 = lambda t: round(t / B) * B
def w(line, word, k=0): l = next(l for l in s["lines"] if l["id"] == line); return l["at"] + [x for x in l["words"] if x[0].lower().strip(".,?!") == word][k][1]
# ---- instruments of today: saw bass, wide saw chords, plucks
saw = lambda f, d: 2 * ((f * I.U(d)) % 1) - 1
def bass(k, d): f = 440 * 2 ** ((k - 69) / 12); u = I.U(d); x = saw(f, d) + .6 * saw(f * 1.004, d) + .8 * np.sin(2 * np.pi * f / 1 * u); return filt(x, "lowpass", 620) * np.minimum(1, u * 300) * np.exp(-u / (d * .75))
def wide(ks, d, cut=3800):
    u = I.U(d); L, R = np.zeros(len(u)), np.zeros(len(u))
    for k in ks:
        f = 440 * 2 ** ((k - 69) / 12)
        for z, p in ((-.0065, 0), (-.0025, 1), (.0028, 0), (.0062, 1), (.0004, 2)): y = saw(f * (1 + z), d) / len(ks); L += y * (1 if p == 0 else .35 if p == 1 else .7); R += y * (1 if p == 1 else .35 if p == 0 else .7)
    return filt(np.stack([L, R], 1), "lowpass", cut) * (np.minimum(1, u * 200) * np.minimum(1, (d - u) * 60))[:, None]
def pluck(k, d=.22): f = 440 * 2 ** ((k - 69) / 12); u = I.U(d); return (saw(f, d) * .5 + np.sin(2 * np.pi * f * u) + .3 * np.sin(4 * np.pi * f * u)) * np.exp(-u / .07)
kick = I.drum(50, .38, .55); clap = filt(I.noise(.24), "bandpass", (1100, 9000)) * (np.exp(-I.U(.24) / .06) + .7 * (I.U(.24) % .011 < .003) * (I.U(.24) < .03)); hat = filt(I.noise(.05), "highpass", 8500) * np.exp(-I.U(.05) / .012); ohat = filt(I.noise(.22), "highpass", 7500) * np.exp(-I.U(.22) / .075)
CH = [(50, (62, 65, 69, 74)), (46, (62, 65, 70, 74)), (53, (60, 65, 69, 72)), (48, (60, 64, 67, 72))]; TUNE = [(81, .75), (79, .25), (77, .5), (76, .5), (77, 1.0), (74, .5), (72, .5), (74, .75), (77, .25), (79, .5), (81, .5), (84, 1.0), (81, .5), (79, .5)]
def level(t):
    """How full the band plays: 1 light groove, 2 full, .5 a breakdown, 0 nothing."""
    if t < 1.5 or a1 - .02 <= t < b1 or a2 - .02 <= t < b2: return 0
    if t < a1: return 2
    if t < q4(at["t4"]): return 1.4
    if t < q4(at["t5"]): return .5
    if t < a2: return 1.7
    return 2 if t >= q4(at["t7"]) - .01 else 1.5
mel = np.zeros((n + SR, 2), np.float32); low = np.zeros_like(mel); dr = np.zeros_like(mel); orc = np.zeros_like(mel); o = Orchestra(orc, 7); N = int(T / B)
for i in range(N):
    t = i * B; v = level(t); r, ks = CH[(i // 4) % 4]
    if not v: continue
    if v >= 1: lay(dr, kick, t, 1.0)
    elif i % 2 == 0: lay(dr, kick, t, .7)
    if v >= 1 and i % 2 == 1: lay(dr, clap, t, .55)
    if v >= 1: lay(dr, ohat, t + .25, .26, .15); [lay(dr, hat, t + z, .15, (-.35, .35)[j % 2]) for j, z in enumerate((0, .125, .25, .375))]
    for j, z in enumerate((0, .125, .25, .375)):
        if v >= 1 and j: lay(low, bass(r - 12 + (12 if j == 3 and i % 2 else 0), .12), t + z, .55)
        elif v == .5 and j == 0 and i % 2 == 0: lay(low, bass(r - 12, .9), t, .4)
    if v >= 1.4:
        if i % 4 in (0, 1, 3): lay(mel, wide(ks, .19 if i % 4 else .42), t + (.25 if i % 4 == 1 else 0), .34 * min(v, 2) / 2)
        for j in range(4): o.play("celli_spic", r + (0, 12, 7, 12)[j], t + j * .125, .1, .40); o.play("violas_spic", r + 12 + (0, 7, 12, 7)[j], t + j * .125, .1, .34)
    for j in range(4): lay(mel, pluck(ks[(i + j * 2 + j) % 4] + 12), t + j * .125, (.07 if v == .5 else .10), (-.5, .5)[j % 2])
    if v == 2 and i % 4 == 0: [o.play("horns", k - 12, t, .45, .55) for k in ks[:3]]; [o.play("trombones", r, t, .4, .5)]
for t0, stop in ((1.5, a1), (b2 if level(b2) >= 2 else q4(at["t7"]), T - .6)):  # the tune, only in the full parts
    t = t0; k = 0
    while t < stop - .3: p, d = TUNE[k % len(TUNE)]; o.play("violins", p, t, d * B * 1.02, .5, attack=.03); lay(mel, wide((p,), max(.12, d * B - .03), 5200), t, .11); t += d * B; k += 1
def build(a, b):  # drum roll and rising air into a drop
    m = int((b - a) / .125)
    for i in range(m): u = i / m; lay(dr, clap, a + i * .125, .10 + .34 * u); u > .5 and lay(dr, clap, a + i * .125 + .0625, .08 + .26 * u)
    x = I.rise(b - a); lay(mel, x / np.abs(x).max(), a, .42)
def drop(t, g=1.0): lay(dr, I.boom(1.6, 40), t, .75 * g); o.hit("cymbal", t, .42 * g); o.hit("bass_drum", t, .5 * g)
build(a1 - 1.0, a1); drop(1.5); drop(b1, .9); build(q4(at["t5"]) - 1.0, q4(at["t5"])); drop(q4(at["t5"]), .7); build(a2 - 1.0, a2); drop(b2); build(q4(at["t7"]) - 1.0, q4(at["t7"])); drop(q4(at["t7"]))
f1 = T - .5; lay(dr, I.boom(1.2, 38), f1, .8); lay(mel, wide((50, 57, 62, 65, 69), .48), f1, .5)
pump = np.ones(n + SR, np.float32)
for i in range(N):
    if level(i * B) >= 1: j = int(i * B * SR); m = int(.26 * SR); pump[j:j + m] = np.minimum(pump[j:j + m], .32 + .68 * np.linspace(0, 1, m) ** .8)
norm = lambda x: x / (np.sqrt(np.mean(x[np.abs(x).max(1) > 1e-4] ** 2)) + 1e-9)
room = I.reverb(.9, 250, 7000, 5)[:int(1.0 * SR)]; from scipy.signal import fftconvolve
mel = mel + .16 * np.stack([fftconvolve(mel[:, c], room[:, c])[:len(mel)] for c in (0, 1)], 1); mu = (norm(mel) * .55 + norm(orc) * .42 + norm(low) * .55) * pump[:, None] + norm(dr) * .62
env = np.ones(n + SR, np.float32)
for a, b in ((a1 - .03, b1), (a2 - .03, b2)): env[int(a * SR):int(b * SR)] = 0
k = int(.01 * SR); env = np.convolve(np.pad(env, (k, k), "edge"), np.ones(2 * k + 1) / (2 * k + 1), "valid"); mu = np.tanh(filt(mu * env[:, None], "highpass", 32) * .5)[:n]
# the breakdown under "off stage" sounds far away, then opens up again
a, b = int(q4(at["t4"]) * SR), int(q4(at["t5"]) * SR); mu[a:b] = filt(mu[a:b], "lowpass", 1500) * 1.15
# ---- voice, the characters' scenes, a few clean effects
v = np.zeros(n, np.float32)
for p in s["audio"]: x = read(D / p["take"])[:, 0]; i = int(p["at"] * SR); j = max(0, -i); q = min(len(x), n - i); v[i + j:i + q] += x[j:q]
v[:int(1.5 * SR)] *= .72
L = [(l["at"], l["at"] + l["say"], l["id"]) for l in s["lines"]]; voice = np.median([db(v[int(a * SR):int(b * SR)]) for a, b, _ in L]); talk, _ = Z.scenes(S, n, voice + 1); fx = np.zeros((n + 2 * SR, 2), np.float32)
def ogg(f, d): x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(LIB / f"{f}.ogg"), "-t", str(d), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy(); m = int(.5 * SR); x[:int(.06 * SR)] *= np.linspace(0, 1, int(.06 * SR))[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None]; return x / np.abs(x).max()
def put(t, x, d): lay(fx, st(x) * 10 ** ((voice + d - db(st(x)[:int(.4 * SR)])) / 20), t)
(LIB / "0237.ogg").exists() and put(a1, ogg("0237", 4.1), -12)  # a cheering crowd: bigsoundbank.com, sound 0237, CC0
[put(t - .30, Z.whoosh(.5, 300, 6500, .62), -11) for t in (at["t1"], b1, at["t4"], b2, q4(at["t7"]))]; put(w("t2", "hottest"), I.boom(.7, 52), -7); put(w("t3", "him"), I.boom(.9, 44), -4); put(w("t7", "season"), I.boom(.7, 50), -7)
ef = Z.effects(FULL, T)[:n]; fx = fx[:n] + ef * .5
# ---- levels: strong music, but every line stays at least 10 dB above it
mu *= 10 ** ((voice - 1.5 - db(mu[np.abs(mu).max(1) > .01])) / 20); e = np.zeros(n, np.float32)
for a, b, _ in L: e[max(0, int((a - .05) * SR)):int((b + .06) * SR)] = 1
k = int(.07 * SR); e = np.convolve(np.pad(e, (k, k), "edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "valid")[:n]; dip = Z.sosfiltfilt(Z.butter(1, (1000, 4200), "bandpass", fs=SR, output="sos"), mu, axis=0) * .55 * e[:, None]; bed = (mu - dip) * (10 ** (-8.5 * e / 20))[:, None]; bed[int(at["t7"] * SR):int(end["t7"] * SR)] *= .86; fx = fx * (1 - .3 * e)[:, None]
for a, b, i in L:
    p, q = int(a * SR), int(b * SR); gap = db(v[p:q]) - db((bed + fx)[p:q])
    if gap < 10: m = 10 ** ((gap - 10.3) / 20); bed[p:q] *= m; fx[p:q] *= m
print("voice over everything else:", [(i, round(float(db(v[int(a * SR):int(b * SR)]) - db((bed + fx)[int(a * SR):int(b * SR)])), 1)) for a, b, i in L]); x = st(v) + bed + fx + talk; x = np.tanh(x / np.abs(x).max() * 1.7) / np.tanh(1.7) * .9; m = int(.12 * SR); x[-m:] *= np.linspace(1, 0, m)[:, None]
raw = "work/out/raw.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", raw], input=x.astype("<f4").tobytes(), check=True); r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-13:TP=-1.2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(re.search(r"\{[^{}]+\}", r)[0]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"volume={-13 - float(j['input_i']):.2f}dB,alimiter=limit=0.82:attack=2:release=50:level=false", "-ar", "48000", "-c:a", "pcm_s24le", "work/out/en.wav"], check=True); print("done", T)
