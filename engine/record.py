"""Records script.txt, one flowing take per section, then cuts it into lines and finds the time of every word.
record.py en hi [sections] -> voice/LANG/SECTION-HASH.wav, voice/LANG.json. takes.json {"en/7": 1} asks for another take. Unchanged sections are never paid for twice."""
import difflib, hashlib, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import listen, voices
import show as V
D = Path(__file__).resolve().parent
TAKES = json.loads((D / "takes.json").read_text()) if (D / "takes.json").exists() else {}

def script():
    out, sc = [], None
    for l in (D / "script.txt").read_text().splitlines():
        if l.startswith("=="): sc = l[2:].strip()
        elif l.strip() and l[0] != "#": p = [x.strip() for x in l.split("|")]; assert len(p) > len(V.LANGS), f"a language is missing in: {l}"; out.append(dict(id=p[0], sc=sc, **dict(zip(V.LANGS, p[1:]))))
    return out

def where(lang, sc, L, take):
    """The file a take lives in, its text, and how it is to be said. A rank call on its own gets the short direction: the long one makes the voice repeat itself."""
    v = V.VOICE[lang]; text = "\n\n".join(x[lang] for x in L); how = v["rank"] if len(L) == 1 and sc.endswith("n") else v["how"]
    return D / f"voice/{lang}/{sc}-{hashlib.sha1(json.dumps([v['voice'], how, text, take], ensure_ascii=False).encode()).hexdigest()[:8]}.wav", text, how
def take(lang, sc, L, n):
    wav, text, how = where(lang, sc, L, n); v = V.VOICE[lang]
    if not wav.exists():
        wav.parent.mkdir(parents=True, exist_ok=True); tight = f"silenceremove=start_periods=1:start_threshold=-45dB,silenceremove=stop_periods=-1:stop_duration={v['pause']}:stop_silence={v['pause']}:stop_threshold=-40dB," if v.get("pause") else ""  # shortens every pause
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-af", tight + f"atempo={v.get('speed', 1)},highpass=70,loudnorm=I=-16:TP=-2:LRA=9,apad=pad_dur=0.25,aresample=48000", "-ac", "1", "-c:a", "pcm_s16le", str(wav)], input=voices.say(lang, text, how), check=True)
    return wav

CL = [("kgqcxकखगघक़ख़ग़", "k"), ("tdटठडढतथदधड़ढ़", "t"), ("pbfपफबभफ़", "p"), ("mम", "m"), ("nनणङञं", "n"), ("rर", "r"), ("lल", "l"), ("szसशषज़", "s"), ("vwव", "v"), ("jचछजझ", "j"), ("hह", "h"), ("yय", "y")]
def bones(w): w = w.lower().replace("sh", "s").replace("ch", "j").replace("ph", "p").replace("th", "t"); return "".join(c for ch in w for k, c in CL if ch in k)  # the consonants of a word, the same for English and Hindi letters
def when(script, heard):
    """The time each script word starts and ends, by matching consonants with the typed-back words."""
    A, at = "", []; [at.append((len(A), len(A := A + (bones(w) or "?")))) for w in script]; B, tm = "", []
    for w, a, b in heard: k = bones(w) or "#"; tm += [a + (b - a) * i / len(k) for i in range(len(k))]; B += k
    P = [(0, heard[0][1])] + [(m.a + i, tm[m.b + i]) for m in difflib.SequenceMatcher(None, A, B, False).get_matching_blocks() if m.size >= 2 for i in range(m.size)] + [(len(A), heard[-1][2])]
    f = lambda x: float(np.interp(x, [p for p, _ in P], [t for _, t in P])); return [(f(a), f(b)) for a, b in at]
def section(j):
    lang, sc, L = j
    try:
        wav = take(lang, sc, L, TAKES.get(f"{lang}/{sc}", 0)); meta = wav.with_suffix(".json")
        if meta.exists(): return lang, sc, json.loads(meta.read_text())
        y, sr = listen.load(wav); said, heard = listen.times(wav, lang); dur = len(y) / sr; W = [(i, w) for i, x in enumerate(L) for w in x[lang].split()]; T = when([w for _, w in W], heard)
        q = int(.01 * sr); e = 20 * np.log10(np.sqrt((y[:len(y) // q * q].reshape(-1, q) ** 2).mean(1)) + 1e-6); quiet = e < e.max() - 38; runs, a = [], None  # every pause
        for k, v in enumerate(list(quiet) + [False]):
            if v and a is None: a = k
            if not v and a is not None: runs.append((a / 100, k / 100)); a = None
        runs = [r for r in runs if r[1] - r[0] >= .1]; inner = [r for r in runs if r[0] > .05 and r[1] < dur - .05]; spoken = lambda t: t - sum(max(0, min(r[1], t) - r[0]) for r in runs if r[0] < t)
        size = [sum(len(re.sub(r"[\W\u093e-\u094d]", "", w)) + 1.2 for w in x[lang].split()) for x in L]; share = np.cumsum(size)[:-1] / sum(size); total = spoken(dur); best = [{-1: (0.0, None)}]  # which pauses end the lines: long ones, near where the letters and the typed-back words say
        for i in range(len(L) - 1):
            est = (max(t[1] for (l, _), t in zip(W, T) if l == i) + min(t[0] for (l, _), t in zip(W, T) if l == i + 1)) / 2; row = {}
            for k, r in enumerate(inner):
                prev = [(c, p) for p, (c, _) in best[-1].items() if p < k]
                if prev: c, p = min(prev); mid = (r[0] + r[1]) / 2; row[k] = (c + abs(spoken(mid) - share[i] * total) / 6 + abs(mid - est) / .5 - 1.6 * min(r[1] - r[0], .6), p)
            best.append(row)
        k = min(best[-1], key=lambda q: best[-1][q][0]) if len(L) > 1 else None; cutat = []
        for row in reversed(best[1:]): cutat.insert(0, inner[k]); k = row[k][1]
        lead = next((r[1] for r in runs if r[0] == 0), 0); tail = next((r[0] for r in runs if r[1] >= dur - .03), dur); out = []
        for i, x in enumerate(L):
            a = (cutat[i - 1][1] if i else lead) - .03; b = (cutat[i][0] if i < len(L) - 1 else tail) + .09; a, b = max(0, a), min(dur, b); s = y[int(a * sr):int(b * sr)].copy(); f = int(.012 * sr); s[:f] *= np.linspace(0, 1, f); s[-f * 3:] *= np.linspace(1, 0, f * 3)
            o = wav.with_name(f"{wav.stem}-{x['id']}.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(sr), "-ac", "1", "-i", "-", str(o)], input=(s * 32767).astype("<i2").tobytes(), check=True)
            h, hw = listen.times(o, lang); ws = listen.fit(x[lang].split(), hw, b - a)
            out.append(dict(id=x["id"], sc=x["sc"], text=x[lang], take=str(wav.relative_to(D)), a=round(a + .03, 3), b=round(b - .09, 3), wav=str(o.relative_to(D)), say=round(b - a, 3), words=[(w, round(p, 2), round(r, 2)) for w, p, r in ws], heard=h, match=round(difflib.SequenceMatcher(None, bones(x[lang]), bones(h)).ratio(), 2)))
        meta.write_text(json.dumps(out, ensure_ascii=False)); return lang, sc, out
    except Exception as e: return lang, sc, f"{type(e).__name__} {str(e)[:200]}"

def parts(sc, L):
    """The number is announced on its own. The rest is one take, or several when talking scenes stand between the lines."""
    out = [("n", L[:1])] if sc.isdigit() else []; g = []
    for x in L[len(out):]:
        g.append(x)
        if x["id"] in V.SCENES: out.append((" bcdefg"[sum(k != "n" for k, _ in out)].strip(), g)); g = []
    return out + ([(" bcdefg"[sum(k != "n" for k, _ in out)].strip(), g)] if g else [])

if __name__ == "__main__":
    langs = [a for a in sys.argv[1:] if a in V.LANGS]; S = script(); order = list(dict.fromkeys(x["sc"] for x in S)); only = [a for a in sys.argv[1:] if a in order]
    for l in langs: (D / f"voice/{l}").mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(12) as ex: R = list(ex.map(section, [(l, sc + p, q) for l in langs for sc in order if not only or sc in only for p, q in parts(sc, [x for x in S if x["sc"] == sc])]))
    for l in langs:
        ok = [x for a, sc, r in R if a == l and isinstance(r, list) for x in r]; bad = [(sc, r) for a, sc, r in R if a == l and not isinstance(r, list)]; print(l, len(ok), "lines", round(sum(x["say"] for x in ok)), "s", "FAILED" if bad else "", bad or "")
        if not bad and not only: (D / f"voice/{l}.json").write_text(json.dumps(ok, ensure_ascii=False, indent=0))
        for x in ok:
            n = len(x["text"].split()) / x["say"]
            if x["match"] < .72 or n > 4.6 or n < 1.5 and len(x["text"].split()) > 5: print(" CHECK", l, x["sc"], x["id"], x["match"], f"{x['say']}s |", x["text"][:80], "| heard:", x["heard"][:110])
