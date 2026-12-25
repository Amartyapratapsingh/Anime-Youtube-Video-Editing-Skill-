"""Records several takes of each section and keeps the liveliest: wide pitch swing, bright, quick. pick.py [en] [sections] -> takes.json, then run record.py.
Costs several times one recording. A section that still repeats words or sounds flat: raise its number in show.TAKES."""
import json, sys
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import numpy as np
import show as V, record as R, measure as M
def score(j):
    lang, sc, L, t = j; f, text, _ = R.where(lang, sc, L, t); x = M.read(f); d = len(x) / 16000 - .25; p, _ = M.f0(x, 16000); hz, rng = M.swing(p); wpm = len(text.split()) / d * 60; aim, lo, hi = V.VOICE[lang]["aim"]
    if len(L) == 1 and sc.endswith("n"): return lang, sc, t, (rng if .5 < d < 1.15 else -99) - abs(hz - aim - 12) / 12, round(d, 2), round(hz), round(rng, 1), round(wpm)  # a rank call: too long means it said it twice
    return lang, sc, t, rng - abs(hz - aim) / 9 - max(0, lo - wpm) / 8 - max(0, wpm - hi) / 8, round(d, 1), round(hz), round(rng, 1), round(wpm)
if __name__ == "__main__":
    S = R.script(); order = list(dict.fromkeys(x["sc"] for x in S)); langs = [a for a in sys.argv[1:] if a in V.LANGS] or ["en"]; only = [a for a in sys.argv[1:] if a in order]
    J = [(l, sc + p, q) for l in langs for sc in order if not only or sc in only for p, q in R.parts(sc, [x for x in S if x["sc"] == sc])]; A = [(l, sc, L, t) for l, sc, L in J for t in range(V.TAKES.get(sc, 9 if sc.endswith("n") and sc[0].isdigit() else 5))]
    with ThreadPoolExecutor(12) as ex: list(ex.map(lambda j: R.take(*j), A))
    with ProcessPoolExecutor(6) as ex: Q = list(ex.map(score, A))
    f = R.D / "takes.json"; T = json.loads(f.read_text()) if f.exists() else {}
    for l, sc, _ in J: q = [q for q in Q if q[:2] == (l, sc)]; b = max(q, key=lambda q: q[3]); T[f"{l}/{sc}"] = b[2]; print(l, sc, "take", b[2], "| seconds, Hz, swing, words a minute:", *b[4:], "| others", [round(float(x[3]), 1) for x in q])
    f.write_text(json.dumps(T))
