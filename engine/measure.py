"""How lively a voice is: middle pitch, pitch swing in semitones, words a minute, share of silence. Use it on a narrator you like and on your own takes.
measure.py WORDS FILE...   (WORDS = how many words are spoken in the file)"""
import subprocess, sys
import numpy as np
def f0(x, sr):
    out, N, e = [], 1024, []
    for i in range(0, len(x) - 2 * N, int(.02 * sr)):
        s = x[i:i + 2 * N]; r = np.sqrt(np.mean(s ** 2)); e.append(r)
        if r < .02: out.append(0); continue
        w = s[:N] - s[:N].mean(); c = np.correlate(s - s.mean(), w, "valid"); en = np.sqrt(np.convolve((s - s.mean()) ** 2, np.ones(N), "valid") * np.sum(w ** 2)) + 1e-9; q = c / en; lo, hi = int(sr / 420), int(sr / 65); k = lo + int(np.argmax(q[lo:hi])); out.append(sr / k if q[k] > .7 else 0)
    return np.array(out), np.array(e)
def swing(p): v = p[p > 0]; m = np.median(v); st = 12 * np.log2(v / m); st = st[abs(st) < 14]; return m, np.percentile(st, 95) - np.percentile(st, 5)
def read(f, af="anull"): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-af", af, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
if __name__ == "__main__":
    for f in sys.argv[2:]: x = read(f, "loudnorm=I=-18"); p, e = f0(x, 16000); m, s = swing(p); d = len(x) / 16000; print(f"{f}: pitch {m:.0f} Hz, swing {s:.1f} semitones, {int(sys.argv[1]) / d * 60:.0f} words a minute, quiet {np.mean(e < .02) * 100:.0f}%, {d:.1f} s")
