"""Types the finished soundtrack back, section by section, and compares it with the script. hear.py en|hi. Below about .95 (English) or .85 (Hindi): listen to that section."""
import difflib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import listen
from record import D, bones
from timeline import timeline
l = sys.argv[1]; S, T = timeline(l); (D / "work/chk").mkdir(parents=True, exist_ok=True)
def one(s):
    o = D / f"work/chk/hear-{l}-{s['sc']}.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['start']}", "-t", f"{s['dur']}", "-i", str(D / f"work/out/{l}.wav"), "-ac", "1", "-ar", "16000", str(o)], check=True)
    said, _ = listen.times(o, l); want = " ".join(x["text"] for x in s["lines"]); return s["sc"], round(difflib.SequenceMatcher(None, bones(want), bones(said), False).ratio(), 3), said
with ThreadPoolExecutor(6) as ex:
    for sc, m, said in ex.map(one, [s for s in S if s["lines"]]): print(l, sc, m, "" if m >= (.93 if l == "en" else .85) else "LISTEN | " + said)
