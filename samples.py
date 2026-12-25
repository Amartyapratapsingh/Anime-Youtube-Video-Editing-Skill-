"""Downloads only the recordings the engine plays, from VSCO 2 Community Edition (public domain, CC0): github.com/sgossner/VSCO-2-CE"""
import json, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "engine")); sys.dont_write_bytecode = True
from orchestra import HITS, INST, S
R = "sgossner/VSCO-2-CE"; tree = json.load(urllib.request.urlopen(f"https://api.github.com/repos/{R}/git/trees/master?recursive=1", timeout=60))["tree"]; dirs = {v[0] for v in INST.values()}; hits = set(HITS.values())
want = [(t["path"], t["size"]) for t in tree if t["type"] == "blob" and t["path"].endswith(".wav") and (str(Path(t["path"]).parent) in dirs or t["path"] in hits)]
need = [(p, n) for p, n in want if not (S / p).exists() or (S / p).stat().st_size != n]
def get(j):
    p, n = j; f = S / p; f.parent.mkdir(parents=True, exist_ok=True)
    for i in range(4):
        try: b = urllib.request.urlopen(f"https://raw.githubusercontent.com/{R}/master/{urllib.parse.quote(p)}", timeout=60).read()
        except OSError: continue
        if len(b) == n: f.write_bytes(b); return 0
    print("FAILED", p); return 1
if __name__ == "__main__":
    lost = hits - {p for p, _ in want}; assert not lost, f"not in the collection: {lost}"
    print(len(want), "recordings,", round(sum(n for _, n in want) / 1e6), "MB; to download:", len(need), flush=True)
    if "--list" not in sys.argv:
        with ThreadPoolExecutor(12) as ex: sys.exit(1 if sum(ex.map(get, need)) else 0)
