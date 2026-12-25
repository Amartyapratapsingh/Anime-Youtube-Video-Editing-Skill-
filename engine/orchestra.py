"""A small orchestra played from real recordings (Versilian Community Orchestra, VSCO 2 CE, public domain CC0; setup.sh downloads it).
O = Orchestra(bus, seed); O.play("celli", 38, at, seconds, loud 0..1). Every note is brought to the same loudness first, so 'loud' means the same for every instrument."""
import re, wave
from functools import lru_cache
from pathlib import Path
import numpy as np
SR = 48000; S = Path.home() / ".cache/anime-top10-video/samples"; N = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
P = "VSCO 1 Percussion/"
INST = {  # folder, octave of the file names, where it sits left to right, seconds of fade when let go
 "violins": ("Strings/Violin Section/susVib", 12, -.45, .45), "violins_pizz": ("Strings/Violin Section/Pizz", 12, -.45, .4),
 "violas": ("Strings/Viola Section/susvib", 12, .15, .45), "violas_spic": ("Strings/Viola Section/spic", 12, .15, .25), "celli": ("Strings/Cello Section/susvib", 12, .40, .5), "celli_spic": ("Strings/Cello Section/spic", 12, .40, .25), "celli_pizz": ("Strings/Cello Section/pizzT", 12, .40, .5),
 "bass": ("Strings/Solo Contrabass/SusVib", 12, .30, .5), "violin": ("Strings/Solo Violin/Arco Vib", 0, -.15, .35), "harp": ("Strings/Harp", 0, -.55, 1.2), "horns": ("Brass/F Horn/sus", 12, -.25, .3), "trombones": ("Brass/Tenor Trombone/sus", 12, .35, .3), "flute": ("Woodwinds/Flute/susvib", 12, .05, .3), "piano": ("Keys/Upright Piano", None, .05, .5)}
HITS = {"bass_drum": P + "drums/bass/bdrum_fff_2.wav", "bass_drum2": P + "drums/bass/bdrum3_fff_1.wav", "bass_soft": P + "drums/bass/bdrum_f_1.wav", "bass_muted": P + "drums/bass/bdrum_muted_mp_2.wav", "bass_roll": P + "drums/bass/bdrum_roll_short_1.wav", "gong": P + "varMetal/Gong/gong_hit_ff.wav", "gong_soft": P + "varMetal/Gong/gong_hit_mp.wav", "cymbal": P + "varMetal/Cymbals/susp/susp_hit_hardmall_fff.wav", "swell": P + "varMetal/Cymbals/susp/susp_hit_softmall_roll2_cresc.wav", "swell_big": P + "varMetal/Cymbals/susp/susp_hit_softmall_roll4_fff_long.wav", "scrape": P + "varMetal/Cymbals/susp/susp_FX_scrape_2.wav",
        "taiko": P + "drums/other/ethnic/giant/mallet/EthnicLargeMallet_hit_ff_2.wav", "taiko2": P + "drums/other/ethnic/giant/mallet/EthnicLargeMallet_hit_f_1.wav", "sticks": P + "drums/other/ethnic/giant/sticks/EthnicLargeSticks_hit_mf_1.wav", "tom": P + "drums/tenor/tenor_lower/tenor_f_1.wav"}


def read(f):
    w = wave.open(str(f)); n, c, b = w.getnframes(), w.getnchannels(), w.getsampwidth(); raw = np.frombuffer(w.readframes(n), np.uint8).reshape(-1, b)
    if b == 3: x = (raw[:, 0].astype(np.int32) << 8 | raw[:, 1].astype(np.int32) << 16 | raw[:, 2].astype(np.int32) << 24) / 2 ** 31
    else: x = np.frombuffer(raw.tobytes(), "<i2") / 32768
    x = x.reshape(-1, c); x = x if c == 2 else np.repeat(x[:, :1], 2, 1); r = w.getframerate()
    if r != SR: t = np.arange(int(len(x) * SR / r)) * r / SR; x = np.stack([np.interp(t, np.arange(len(x)), x[:, i]) for i in range(2)], 1)
    return x.astype(np.float32)


@lru_cache(None)
def shelf(name):
    """{note: {loudness layer: [files]}}"""
    d, up, _, _ = INST[name]; out = {}
    for f in sorted((S / d).glob("*.wav")):
        if name == "piano": m = re.search(r"dyn(\d)_rr1_(\d+)", f.name); k, v = 21 + 2 * int(m[2]), int(m[1])
        else: m = re.search(r"_([A-G])(#?)(-?\d)(?:_v(\d)|_(\w+))?", f.name); k = 12 * (int(m[3]) + 1) + N[m[1]] + bool(m[2]) + up; v = int(m[4]) if m[4] else {"p": 1, "mp": 1, "mf": 2, "f": 3}.get(m[5], 1)
        out.setdefault(k, {}).setdefault(v, []).append(f)
    return out


@lru_cache(400)
def tone(f):
    x = read(f); e = np.abs(x).max(1); i = max(0, int(np.argmax(e > e.max() * .06)) - int(.004 * SR)); x = x[i:]; q = int(.05 * SR); p = np.sqrt((x[:len(x) // q * q] ** 2).mean(1).reshape(-1, q).mean(1)); return x / max(p[:24].max(), 1e-5) * .1


@lru_cache(3000)
def pitched(f, cents):
    x = tone(f)
    if abs(cents) < 3: return x
    r = 2 ** (cents / 1200); t = np.arange(int(len(x) / r) - 2) * r; i = t.astype(int); q = (t - i)[:, None].astype(np.float32); return x[i] * (1 - q) + x[i + 1] * q


class Orchestra:
    def __init__(s, bus, seed=1): s.b, s.n, s.R, s.rr = bus, len(bus), np.random.default_rng(seed), {}

    def put(s, x, a, g=1.0, pan=0.0):
        i = int(a * SR); j = max(0, -i); m = min(len(x), s.n - i)
        if m > j: s.b[i + j:i + m] += x[j:m] * np.float32((min(1, 1 - pan) * g, min(1, 1 + pan) * g))

    def play(s, name, k, a, d, v=.6, swell=None, attack=None):
        """swell: (loudness at the start, at the end) as shares of v."""
        lib = shelf(name); near = min(lib, key=lambda q: (abs(q - k), q)); L = lib[near]; lay = sorted(L); v = float(np.clip(v * s.R.uniform(.92, 1.06), .02, 1)); fs = L[lay[min(len(lay) - 1, int(v * len(lay)))]]; c = s.rr[name] = s.rr.get(name, 0) + 1
        x = pitched(fs[c % len(fs)], round((k - near) * 100)); _, _, pan, rel = INST[name]; short = name.endswith(("spic", "pizz")) or name in ("piano", "harp", "glock"); n = int((d + rel) * SR); a += s.R.uniform(-.006, .009)
        if len(x) < n and not short:  # turn the bow round and go on
            f = int(.5 * SR); u = np.linspace(0, 1, f, dtype=np.float32)[:, None]
            while len(x) < n: y = pitched(fs[c % len(fs)], round((k - near) * 100))[int(.35 * SR):]; x = np.concatenate([x[:-f], x[-f:] * np.cos(u * np.pi / 2) + y[:f] * np.sin(u * np.pi / 2), y[f:]])
        x = x[:n].copy(); m = len(x); r = min(int(rel * SR), m); e = np.ones(m, np.float32); e[m - r:] = np.cos(np.linspace(0, np.pi / 2, r)) ** 1.5
        if attack: q = min(m, int(attack * SR)); e[:q] *= np.sin(np.linspace(0, np.pi / 2, q)) ** 1.4
        if swell: e *= np.interp(np.arange(m) / SR, [0, d], swell).astype(np.float32)
        s.put(x * e[:, None], a, v ** 1.35, pan)

    def hit(s, name, a, v=.7, speed=1.0, end=False):
        """end: the sound's loudest moment lands on a (for swells)."""
        x = read(S / HITS[name]); x = x / np.abs(x).max()
        if speed != 1: t = np.arange(int(len(x) / speed) - 2) * speed; x = x[t.astype(int)]
        q = int(np.argmax(np.convolve(np.abs(x).max(1), np.ones(2400) / 2400, "same"))) if end else int(np.argmax(np.abs(x).max(1) > .25))
        if end: x = x[:q + int(.05 * SR)].copy(); x[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))[:, None]
        s.put(x, a - q / SR, v)

    # ---- ways of playing together
    def chord(s, ks, a, d, v, names=("bass", "celli", "violas", "violins"), **k):
        for i, q in enumerate(ks): s.play(names[min(i, len(names) - 1)], q, a, d, v, **k)

    def grid(s, a, b, beat):
        """A beat near the wanted one that ends a bar exactly where the scene ends."""
        return (b - a) / (4 * max(1, round((b - a) / (4 * beat))))

    def ostinato(s, a, b, beat, roots, shape, names, v0, v1, step=.25):
        """The restless running strings. roots: one per bar; shape: steps above the root, four or more to the beat."""
        beat = s.grid(a, b, beat); n = round((b - a) / (beat * step)); per = round(4 / step)
        for i in range(n):
            t = a + i * beat * step; q = shape[i % len(shape)]; u = i / n; r = roots[i // per % len(roots)]
            if q is None: continue
            for j, m in enumerate(names):
                if u >= j / len(names) * .75: s.play(m, r + q + (12 * j if j else 0), t, beat * step, (v0 + (v1 - v0) * u) * (1.0 if i % 4 == 0 else .72 if i % 2 == 0 else .6))
        return beat

    def tune(s, name, notes, a, beat, v, up=0, legato=1.08):
        """notes: (midi, beats)"""
        t = a
        for k, d in notes:
            if k: s.play(name, k + up, t, d * beat * legato, v, attack=.05 if name not in ("piano", "harp") else None)
            t += d * beat
        return t
