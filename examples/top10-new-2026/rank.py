"""New series of 2026 only (no earlier season or older anime of the same story): average place in five sources, checked 25 Dec 2026. A show missing from a list gets the place after its last one."""
MAL = dict(journal=8.70, nippon=8.51, witch=8.46, prism=8.44, unseen=8.43, jaadugar=8.34, fool=8.26, polar=8.25, ice=8.25, villainess=8.17, smoking=8.16, botan=8.11, hero=8.11, akane=7.92, overgeared=7.83, daemons=7.79, tamon=7.78, second=7.74, seasons=7.72, firefly=7.72, toxin=7.55)
ANI = dict(journal=87, witch=85, nippon=84, unseen=84, prism=84, ice=83, jaadugar=83, polar=82, fool=82, botan=82, smoking=81, villainess=81, hero=80, overgeared=80, second=79, akane=79, daemons=78, tamon=78, firefly=77, toxin=76, seasons=76)
SEEN = dict(witch=247365, hero=174367, daemons=150984, smoking=144723, polar=140752, second=111823, toxin=100189, ice=98335, overgeared=97028, firefly=72185, nippon=65076, fool=64511, unseen=61430, villainess=57697, journal=55911, jaadugar=51059, tamon=50871, seasons=50849, akane=42920, prism=42801, botan=40949)
CBR = ["witch", "journal", "hero", "daemons", "polar", "ice", "prism", "firefly", "fool", "overgeared"]
VOTE = {}  # Anime Corner, share of the vote in its best finished season
VOTE.update(witch=6.64, second=4.11, daemons=3.92, toxin=3.69, ice=3.30, seasons=3.22, akane=2.55, nippon=2.52, unseen=8.90, villainess=4.23, jaadugar=3.78, smoking=3.29, polar=4.38, tamon=4.07, hero=3.64, journal=2.43, prism=1.41)
NO_VOTE_YET = {"fool", "overgeared", "firefly"}  # autumn shows: that season's vote is not out, so they are judged on the other four
def place(d, n):
    if isinstance(d, list): return d.index(n) + 1 if n in d else len(d) + 1
    return 1 + sum(v > d[n] for v in d.values()) if n in d else len(d) + 1
def table():
    out = []
    for n in MAL:
        S = [MAL, ANI, SEEN, CBR] + ([] if n in NO_VOTE_YET else [VOTE]); P = [min(place(d, n), 15) for d in S]; out.append((round(sum(P) / len(P), 1), n, P))
    return sorted(out)
if __name__ == "__main__":
    for i, r in enumerate(table(), 1): print(i, r)
