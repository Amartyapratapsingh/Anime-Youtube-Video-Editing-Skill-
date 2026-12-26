"""Finds where each script line starts from the typed-back words of the whole take, then writes voice/en.json."""
import json, listen, record as R
P = {"10" + p: L for p, L in R.parts("10", [x for x in R.script() if x["sc"] == "10"])}; out = []
for sc, L in P.items():
    f, _, _ = R.where("en", sc, L, 60); y, sr = listen.load(f); said, H = listen.times(f, "en"); W = [(i, w) for i, x in enumerate(L) for w in x["en"].split()]; t = R.when([w for _, w in W], H)
    for i, x in enumerate(L):
        q = [(w, a, b) for (j, w), (a, b) in zip(W, t) if j == i]; a = max(0, q[0][1] - .05); b = min(len(y) / sr, q[-1][2] + .06); out.append(dict(id=x["id"], sc="10", text=x["en"], take=str(f.relative_to(R.D)), a=round(a, 3), b=round(b, 3), wav="", say=round(b - a, 3), words=[(w, round(p - a, 2), round(r - a, 2)) for w, p, r in q], heard="", match=1)); print(x["id"], round(a, 2), round(b, 2), x["en"][:46])
json.dump(out, open("voice/en.json", "w"), ensure_ascii=False)
