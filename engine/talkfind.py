"""Finds stretches of a clip where characters speak and nothing is written on the picture. talkfind.py NAME... -> work/talk/NAME.json (words with times, language) and a list"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from plan import D, words
(D / "work/talk").mkdir(parents=True, exist_ok=True)
def hear(n):
    o = D / f"work/talk/{n}.json"
    if not o.exists():
        w = D / f"work/talk/{n}.mp3"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(D / f"trailers/{n}.mp4"), "-ac", "1", "-ar", "16000", "-b:a", "48k", str(w)], check=True)
        r = subprocess.run(["curl", "-sS", "--retry", "3", "https://api.openai.com/v1/audio/transcriptions", "-H", "@-", "--form-string", "model=whisper-1", "--form-string", "response_format=verbose_json", "--form-string", "timestamp_granularities[]=segment", "-F", f"file=@{w}"], input=f"Authorization: Bearer {os.environ['OPENAI_API_KEY']}", capture_output=True, text=True).stdout; o.write_text(r)
    return n, json.loads(o.read_text())
def clean(n):
    T = [l.rstrip("\n").split("\t") for l in (D / f"work/text/{n}.tsv").read_text().splitlines()]; out, a = [], None
    for p in T + [["00000.jpg", "", "stop here"]]:
        t = (int(p[0][-9:-4]) - 1) / 3; bad = len(re.sub(r"\W", "", words(n, p[2]))) >= 3
        if not bad and a is None: a = t
        if bad and a is not None:
            e = last + .33
            if e - a >= 3: out.append((round(a, 1), round(e, 1)))
            a = None
        last = t
    return out
if __name__ == "__main__":
    N = [n for n in sys.argv[1:] if (D / f"work/text/{n}.tsv").exists()]
    with ThreadPoolExecutor(6) as ex: H = list(ex.map(hear, N))
    for n, j in H:
        C = clean(n); print(f"\n## {n} {j.get('language')} clean:", C)
        for s in j.get("segments", []):
            if any(a - .2 <= s["start"] and s["end"] <= b + .4 for a, b in C): print(f"  {s['start']:.1f}-{s['end']:.1f} {s['text'].strip()[:110]}")
