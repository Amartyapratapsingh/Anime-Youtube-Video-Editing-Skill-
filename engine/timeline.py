"""Times everything from the recorded voices. timeline(lang) -> sections with voice lines and picture cuts. Every cut lands on a quarter of a second, which is half a beat of the music."""
import json, math
import show as V
from plan import D, crop, shot
U = .25

def fill(ids, spare, span, name, least=3, most=10):
    """Shares a stretch of time between shots, in quarter seconds; borrows spare shots when the line is long."""
    need = round(span / U); S = [shot(name, i) for i in ids]; cap = lambda s: min(most, int((s["e"] - s["a"] + .012) / U))
    S = [s for s in S if cap(s) >= 2]
    while sum(map(cap, S)) < need and spare: s = shot(name, spare.pop(0)); cap(s) >= 2 and S.append(s)
    while sum(min(least, cap(s)) for s in S) > need and sum(map(cap, S[:-1])) >= need: S.pop()
    n = [min(least, cap(s)) for s in S]
    while sum(n) > need: n[n.index(max(n))] -= 1
    while sum(n) < need:
        c = [i for i, s in enumerate(S) if n[i] < cap(s)]
        assert c, f"not enough footage for {name} {ids}: {sum(n)} of {need} quarter seconds. Add shots or a spare list in show.py"
        n[min(c, key=lambda i: n[i] / cap(S[i]))] += 1
    return [dict(src=s["src"], ss=s["a"], d=k * U, crop=s["crop"], id=s["id"]) for s, k in zip(S, n) if k]

def timeline(lang):
    L_ = {}; [L_.setdefault(x["sc"], []).append(x) for x in json.loads((D / f"voice/{lang}.json").read_text())]
    q = lambda t: round(t / U) * U; up = lambda t, g=.5: math.ceil(t / g - 1e-6) * g; out, T = [], 0.0
    for sc in V.ORDER:
        r = next((r for r in V.RANK if r[0] == sc), None)
        if sc == "open":  # whole scenes, no talking
            c = [(shot("", k), d) for k, d in V.OPEN]; short = [(s["id"], round(s["e"] - s["a"], 2), d) for s, d in c if s["e"] - s["a"] + .02 < d]; assert not short, f"shots shorter than asked: {short}"
            dur = sum(d for _, d in V.OPEN); out.append(dict(sc=sc, start=T, dur=dur, lines=[], audio=[], rank=None, cuts=[dict(src=s["src"], ss=s["a"], d=d, crop=s["crop"], id=s["id"]) for s, d in c])); T += dur; continue
        t = .2 if sc != "hook" else .1; lines, audio = [], []  # audio: whole takes, never cut into words
        talk = []  # scenes where the characters speak and the narrator is quiet: (start, end, scene)
        for x in L_[sc]:
            if not audio or audio[-1]["take"] != x["take"]: t = max(1.75, lines[-1]["at"] + lines[-1]["say"] + .35, talk[-1][1] + .15 if talk else 0) if lines else t; audio.append(dict(take=x["take"], at=round(t - x["a"], 3)))
            assert not talk or talk[-1][1] <= x["a"] + audio[-1]["at"] + .2, f"{x['id']}: record.py must run again, a scene stands in the middle of its take"
            lines.append(dict(id=x["id"], at=round(x["a"] + audio[-1]["at"], 3), say=round(x["b"] - x["a"], 3), text=x["text"], words=x["words"]))
            if x["id"] in V.SCENES: s0 = up(lines[-1]["at"] + lines[-1]["say"] + .1, U); talk.append((s0, s0 + V.SCENES[x["id"]]["d"], V.SCENES[x["id"]]))
        end = max([lines[-1]["at"] + lines[-1]["say"]] + [b - .35 for _, b, _ in talk]); dur = up(end + {"outro": 5.0, "bonus": 1.4}.get(sc, .6)); b = [0.0] + [q(x["at"] - .05) for x in lines[1:]] + [dur]; cuts = []
        if sc != "outro":
            name = {"bonus": "own"}.get(sc, r[1] if r else ""); pl = None if sc == "sub" else V.HOOK if sc == "hook" else V.CLIPS[name or sc]; spare = pl.get("spare", "").split() if pl else V.SUB.split()[4:]
            for x, a, e in zip(lines, b, b[1:]):
                sc_ = next((q for q in talk if a < q[0] < e + 1e-6), None); a = max([a] + [q[1] for q in talk if q[1] > a and q[0] < a + 1e-6]); e = sc_[0] if sc_ else e
                if x["id"] in V.SPARE: spare = V.SPARE[x["id"]].split()
                if (lang, x["id"]) in V.ON_WORD:  # each name lands on its own show
                    names, then, rest = V.ON_WORD[lang, x["id"]]; when = lambda w: a if w is None else q(x["at"] + next(s for n, s, _ in x["words"] if n.startswith(w))); m = [when(w) for w, *_ in names] + [when(then)]
                    for (_, k, k2), u, v in zip(names, m, m[1:]): cuts += fill(k.split(), k2.split(), v - u, name, 1, 10)
                    cuts += fill(rest.split(), spare, e - m[-1], name, 3, 7)
                else: cuts += fill(pl[x["id"]].split() if pl else V.SUB.split()[:4], spare, e - a, name, 2 if sc == "hook" else 3, 7 if sc == "hook" else 40 if x["id"] in V.HOLD else 10)
                if sc_: z = sc_[2]; cuts.append(dict(src=str(D / f"trailers/{z['src']}.mp4"), ss=z["a"], d=z["d"], crop=z.get("crop") or crop(z["src"]), id="scene:" + z["src"]))
            assert abs(sum(c["d"] for c in cuts) - dur) < 1e-6, (sc, dur, sum(c["d"] for c in cuts))
        out.append(dict(sc=sc, start=T, dur=dur, lines=lines, audio=audio, cuts=cuts, rank=r, talk=[(a, b, q) for a, b, q in talk])); T += dur
    return out, T

if __name__ == "__main__":
    for lang in V.LANGS:
        S, T = timeline(lang); ids = [c["id"] for s in S if s["sc"] not in ("open", "hook", "sub") for c in s["cuts"]]
        print(lang, f"{T // 60:.0f}:{T % 60:04.1f}", "| cuts", sum(len(s["cuts"]) for s in S), "| used twice in the list:", sorted({i for i in ids if ids.count(i) > 1}), "" if T >= 480 else "| UNDER 8 MINUTES: no ads in the middle")
        for s in S: print("   ", f"{s['start'] // 60:.0f}:{s['start'] % 60:04.1f}", s["sc"], (s["rank"] or ("", ""))[1])
