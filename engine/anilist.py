"""Every anime that started in a year, from AniList, with score, viewers and trailer. anilist.py 2026 [new] -> work/anilist.json. new: only stories with no earlier season."""
import json, sys, time, urllib.request
from pathlib import Path
Y = int(sys.argv[1]); Q = '''query($p:Int,$s:[MediaSort],$a:FuzzyDateInt,$b:FuzzyDateInt){Page(page:$p,perPage:50){media(type:ANIME,startDate_greater:$a,startDate_lesser:$b,sort:$s,isAdult:false,format_in:[TV,ONA,TV_SHORT]){id idMal title{romaji english} format status episodes startDate{month day} averageScore popularity studios(isMain:true){nodes{name}} trailer{id site} source countryOfOrigin relations{edges{relationType node{type title{romaji}}}}}}}'''
seen = {}
for s in ("POPULARITY_DESC", "SCORE_DESC"):
    for p in (1, 2, 3):
        r = urllib.request.Request("https://graphql.anilist.co", json.dumps({"query": Q, "variables": {"p": p, "s": [s], "a": (Y - 1) * 10000 + 1231, "b": (Y + 1) * 10000 + 101}}).encode(), {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
        for m in json.load(urllib.request.urlopen(r, timeout=30))["data"]["Page"]["media"]: seen[m["id"]] = m
        time.sleep(.8)
old = lambda m: [e["node"]["title"]["romaji"] for e in m["relations"]["edges"] if e["node"]["type"] == "ANIME" and e["relationType"] in ("PREQUEL", "PARENT", "ALTERNATIVE", "SPIN_OFF")]
new = "new" in sys.argv; L = [m for m in seen.values() if not new or not old(m)]; Path("work").mkdir(exist_ok=True); json.dump(L, open("work/anilist.json", "w"))
title = lambda m: m["title"]["english"] or m["title"]["romaji"]
def show(m): print(m["averageScore"], m["popularity"], m["format"], m["status"], m["episodes"], f"{m['startDate']['month']}/{m['startDate']['day']}", "|", title(m), "|", ",".join(n["name"] for n in m["studios"]["nodes"]), "|", m["countryOfOrigin"], "MAL", m["idMal"], "trailer", (m["trailer"] or {}).get("id"))
print(len(seen), "found,", len(L), "kept\n== by score"); [show(m) for m in sorted(L, key=lambda m: -(m["averageScore"] or 0))[:32]]
print("== by viewers"); [show(m) for m in sorted(L, key=lambda m: -m["popularity"])[:32]]
if new: print("== set aside, related to something older. Check these by hand:"); [print(m["averageScore"], m["popularity"], title(m), "<-", old(m)[:2]) for m in sorted(seen.values(), key=lambda m: -m["popularity"])[:80] if old(m)]
