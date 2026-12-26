"""Consensus ranking: average place across six 2026 sources (checked 24 Dec 2026). Not in a source's top 10 = place 11."""
S = {
 "AniList score (24 Dec)":        ["rezero", "clover=", "bleach=", "frieren=", "sbr=", "journal=", "oshi=", "mushoku=", "jjk=", "witch"],
 "MyAnimeList score (skdesu, Nov)": ["rezero", "sbr", "bleach", "clover", "frieren", "journal", "oshi", "witch", "mushoku", "jjk"],
 "CBR staff top 10":              ["witch", "apoth", "jjk", "frieren", "nippon", "sbr", "fool", "clover", "gits", "journal"],
 "Furansu Japon ranking":         ["frieren", "sbr", "witch", "rezero", "jjk", "bleach", "journal", "oshi", "apoth", "clover"],
 "AniList viewers (24 Dec)":      ["jjk", "witch", "frieren", "hells", "mushoku", "hero", "rezero", "slime", "daemons", "smoking"],
 "anime-awards.org fan vote":     ["rezero", "jjk", "clover", "sbr", "frieren", "edge", "bleach", "apoth", "mushoku", "bluebox"],
}
names = {n.strip("=") for v in S.values() for n in v}
al = dict(rezero=1, clover=2, bleach=2, frieren=4, sbr=4, journal=4, oshi=7, mushoku=7, jjk=7, witch=10)  # ties share a place
def place(src, n):
    if src.startswith("AniList score"): return al.get(n, 11)
    v = S[src]; return v.index(n) + 1 if n in v else 11
R = sorted(names, key=lambda n: sum(place(s, n) for s in S))
for i, n in enumerate(R, 1): print(i, n, round(sum(place(s, n) for s in S) / len(S), 1), [place(s, n) for s in S])
