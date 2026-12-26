"""The chosen energetic takes: a little faster, compressed and brighter so the voice sits right at the front. Saved as take 60."""
import base64, json, subprocess, sys
import act as A, record as R
P = dict(A.P); T = json.load(open("takes.json")); A.P["10n"] = P["10n"]
[A.go(("10n", k)) for k in range(5)]
import listen, measure as M
best = None
for k in range(5):
    f = R.D / f"voice/en/x-10n-{k}.wav"; t, w = listen.times(f, "en"); d = w[-1][2] - w[0][1]; p, _ = M.f0(M.read(f), 16000); hz, sw = M.swing(p); ok = len(t.split()) == 2; print("number", k, t, round(d, 2), round(hz)); s = (0 if ok else -99) - abs(hz - 205) / 30 - abs(d - .8) * 3; best = max(best or (-999, 0), (s, k))
USE = {"10n": (best[1], 1.0), "10": (3, 1.10), "10b": (1, 1.17), "10c": (3, 1.13)}; print(USE)
for sc, (k, sp) in USE.items():
    o, _, _ = R.where("en", sc, P[sc], 60); o.with_suffix(".json").unlink(missing_ok=True); T["en/" + sc] = 60
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"voice/en/x-{sc}-{k}.wav", "-af", f"atempo={sp},highpass=85,equalizer=f=280:t=q:w=1:g=-2.5,equalizer=f=3400:t=q:w=1.1:g=3,treble=g=2.5:f=9000,acompressor=threshold=-20dB:ratio=3.5:attack=6:release=90:makeup=3,loudnorm=I=-16:TP=-2:LRA=6,aresample=48000", "-ac", "1", "-c:a", "pcm_s16le", str(o)], check=True)
json.dump(T, open("takes.json", "w"))
