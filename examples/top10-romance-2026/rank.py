"""Romance anime of 2026 (series that aired in 2026, romance is the main story; two seasons in one year count as one show with the better number). Average place in four sources, checked 26 Dec 2026."""
MAL = dict(ice=8.59, polar=8.49, prism=8.44, unseen=8.43, bluebox=8.29, smoking=8.16, nakamura=8.14, botan=8.11, hundred=8.01, watanare=7.99, potion=7.90, tamon=7.78, firefly=7.75, second=7.74, klutzy=7.59)
ANI = dict(ice=85, polar=84, unseen=84, prism=84, bluebox=83, botan=82, smoking=81, hundred=80, nakamura=80, second=79, watanare=79, tamon=78, potion=78, firefly=77, klutzy=77)
SEEN = dict(smoking=144865, polar=140920, second=111917, ice=98724, firefly=72505, unseen=61529, bluebox=59578, tamon=50915, hundred=46908, potion=43796, prism=42852, klutzy=42458, botan=40994, nakamura=35890, watanare=24923)
ROM = dict(unseen=29.85, polar=27.19, tamon=20.82, second=20.09, ice=16.14, prism=7.77, klutzy=5.97)  # Anime Corner, Best Romance of the season. Only the summer winner is published there
NO_VOTE = {"bluebox", "firefly", "potion", "smoking", "hundred"}  # autumn: vote not out; summer: only the winner is published
def place(d, n): return 1 + sum(v > d[n] for v in d.values()) if n in d else len(d) + 1
def table(): return sorted((round(sum(P) / len(P), 2), n, P) for n in MAL for P in [[place(d, n) for d in [MAL, ANI, SEEN] + ([] if n in NO_VOTE else [ROM])]])
if __name__ == "__main__":
    for i, r in enumerate(table(), 1): print(i, r)
