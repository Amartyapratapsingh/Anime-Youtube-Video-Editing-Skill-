"""Finds the footage behind each shot name used in show.py. 'hero:22' = clean shot 22 of the show called hero; 'hero:22+.5' starts half a second into it."""
import json, re
from functools import lru_cache
from pathlib import Path
import show as V
D = Path(__file__).resolve().parent; KIT = Path.home() / ".cache/anime-top10-video"
def words(src, line):
    """The writing on a trailer picture, without the channel logo that sits in its corner."""
    p = [x for x in line.split(" / ") if x.strip()]; return " / ".join(x for x in p if not (src in V.LOGO and re.fullmatch(V.LOGO[src][0], x.strip().upper())))
def crop(src): return V.LOGO[src][1] if src in V.LOGO else None
@lru_cache(None)
def shelf(name): return json.loads((D / f"work/shots/{name}.json").read_text())
def shot(name, k):
    if ":" in k: name, k = k.split(":")
    n, _, off = k.partition("+"); s = shelf(name)[int(n)]
    return dict(src=str(D / f"trailers/{s['src']}.mp4"), a=round(s["a"] + float(off or 0), 3), e=s["e"], crop=crop(s["src"]), id=f"{name}:{k}")
