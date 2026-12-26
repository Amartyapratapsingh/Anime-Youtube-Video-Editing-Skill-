"""The chosen takes: gaps closed, pace evened out, clear and close like a good YouTube microphone. Saved as take 60."""
import json, subprocess
import act as A, record as R, measure as M
C = json.load(open("chosen.json")); T = json.load(open("takes.json")); SP = {"10n": 1.0, "10": 1.13, "10b": 1.0, "10c": .97}
GAP = "loudnorm=I=-18,silenceremove=start_periods=1:start_threshold=-45dB,silenceremove=stop_periods=-1:stop_duration=0.12:stop_silence=0.12:stop_threshold=-38dB"
EQ = "highpass=90,equalizer=f=170:t=q:w=.9:g=-3,equalizer=f=3300:t=q:w=.7:g=5.5,treble=g=4:f=7500,acompressor=threshold=-20dB:ratio=3.5:attack=5:release=80:makeup=3,deesser=i=.25"
for sc, k in C.items():
    o, _, _ = R.where("en", sc, A.P[sc], 60); o.with_suffix(".json").unlink(missing_ok=True); T["en/" + sc] = 60
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"voice/en/x-{sc}-{k}.wav", "-af", f"{GAP},atempo={SP[sc]},{EQ},loudnorm=I=-16:TP=-2:LRA=5,aresample=48000", "-ac", "1", "-c:a", "pcm_s16le", str(o)], check=True)
    x = M.read(o); print(sc, k, round(len(x) / 16000, 2), "s,", round(sum(len(l["en"].split()) for l in A.P[sc]) / len(x) * 960000), "wpm")
json.dump(T, open("takes.json", "w"))
