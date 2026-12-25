"""Joins the drawn sections with the sound and writes subtitles: at most a short line at a time, never two at once."""
import subprocess, sys
import show as V
from plan import D
from timeline import timeline
L = sys.argv[1]; S, T = timeline(L); (D / "final").mkdir(exist_ok=True); out = D / f"final/{V.NAME}-{L}"; lost = [s["sc"] for s in S if not (D / f"work/out/{L}-{s['sc']}.mp4").exists()]; assert not lost, f"not drawn yet: {lost}"
old = [s["sc"] for s in S if abs(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(D / f"work/out/{L}-{s['sc']}.mp4")], capture_output=True, text=True).stdout) - s["dur"]) > .04]; assert not old, f"the voice changed after these were drawn, draw them again: {old}"
(D / f"work/out/{L}.list").write_text("".join(f"file '{L}-{s['sc']}.mp4'\n" for s in S))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(D / f"work/out/{L}.list"), "-i", str(D / f"work/out/{L}.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest", f"{out}.mp4"], check=True)
B = []
for s in S:
    for l in s["lines"]:
        W = l["words"]; g = []; a0 = s["start"] + l["at"]
        for i, w in enumerate(W):
            g.append(w); rest = next((j for j in range(i, len(W)) if W[j][0][-1] in ".?!।"), len(W) - 1) - i  # words left in the sentence
            if len(" ".join(x[0] for x in g)) > 34 and rest > 2 or rest == 0 and (len(g) > 1 or i == len(W) - 1): B.append([a0 + g[0][1], a0 + min(l["say"], max(g[-1][2], g[0][1] + .7)), " ".join(x[0] for x in g)]); g = []
for x, y in zip(B, B[1:]): x[1] = max(x[0] + .05, min(x[1], y[0]))
c = lambda t: "{:02d}:{:02d}:{:02d},{:03d}".format(*(lambda m: (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000))(round(t * 1000)))
open(f"{out}.srt", "w").write("\n".join(f"{i}\n{c(a)} --> {c(b)}\n{t}\n" for i, (a, b, t) in enumerate(B, 1)))
print(L, f"{T:.1f} s,", len(B), "subtitles ->", f"{out}.mp4")
