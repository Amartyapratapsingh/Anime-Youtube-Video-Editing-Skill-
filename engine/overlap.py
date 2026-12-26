"""Finds pictures used twice in one section, or that show a piece of a talking scene."""
from timeline import timeline
import show as V
for l in V.LANGS:
    S, T = timeline(l); sc = [(q["src"], q["a"], q["a"] + q["d"], k) for k, q in V.SCENES.items()]
    for s in S:
        if s["sc"] in ("open", "hook", "sub"): continue
        for x, a in enumerate(s["cuts"]):
            if a["id"].startswith("scene"): continue
            for src, p, q, k in sc:
                if a["src"].endswith("/" + src + ".mp4") and a["ss"] < q - .2 and a["ss"] + a["d"] > p + .2: print(l, s["sc"], a["id"], "is part of the talking scene after", k)
            for b in s["cuts"][x + 1:]:
                if a["src"] == b["src"] and a["ss"] < b["ss"] + b["d"] - .1 and b["ss"] < a["ss"] + a["d"] - .1 and not b["id"].startswith("scene"): print(l, s["sc"], "same picture twice:", a["id"], b["id"])
