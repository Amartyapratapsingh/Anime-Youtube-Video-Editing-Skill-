"""Which clean shot plays under which spoken line. Numbers are shot numbers on work/shots/NAME-p*.jpg; '7+2' starts 2 s into the shot; w = Witch Hat opening."""
import json
from pathlib import Path
D = Path(__file__).resolve().parent
RANK = [  # section, name, title, second line, facts, colour (RGB)
 ("10", "mushoku", "MUSHOKU TENSEI", "SEASON 3", "Studio Bind  ·  14 episodes  ·  Crunchyroll", (112, 188, 255)),
 ("9", "apoth", "THE APOTHECARY DIARIES", "SEASON 3", "OLM  ·  12 episodes  ·  Crunchyroll", (84, 222, 160)),
 ("8", "journal", "JOURNAL WITH WITCH", "NEW SERIES", "Shuka  ·  13 episodes  ·  Crunchyroll", (255, 176, 102)),
 ("7", "bleach", "BLEACH: THOUSAND-YEAR BLOOD WAR", "THE CALAMITY", "Pierrot Films  ·  10 episodes  ·  Hulu / Disney+", (255, 70, 130)),
 ("6", "clover", "BLACK CLOVER", "SEASON 2", "Studio Pierrot  ·  still airing  ·  Crunchyroll", (255, 64, 58)),
 ("5", "witch", "WITCH HAT ATELIER", "NEW SERIES", "BUG FILMS  ·  13 episodes  ·  Crunchyroll", (70, 220, 205)),
 ("4", "sbr", "STEEL BALL RUN", "JOJO'S BIZARRE ADVENTURE", "David Production  ·  Netflix", (255, 150, 215)),
 ("3", "jjk", "JUJUTSU KAISEN", "SEASON 3: THE CULLING GAME", "MAPPA  ·  12 episodes  ·  Crunchyroll", (186, 120, 255)),
 ("2", "rezero", "RE:ZERO", "SEASON 4", "White Fox  ·  19 episodes  ·  Crunchyroll", (255, 134, 58)),
 ("1", "frieren", "FRIEREN: BEYOND JOURNEY'S END", "SEASON 2", "Madhouse  ·  10 episodes  ·  Crunchyroll", (255, 214, 110)),
]
P = {
 "mushoku": dict(a0="43", a1="0+2 42", a2="1 4 46 23 47 36", a3="7 12 16", a4="18 97 90 8 98", a5="75 79 83 84 92 80 78 91", a6="5 106 105 104 102", spare="19 96 94 71 95 99 82 74 27 37 29 21 72 100 101 103 73+2 70+3 89 86 85 25 24 45"),
 "apoth": dict(b0="86+1.5", b1="89 93", b2="54 77 14 32", b3="63 98 17 5 39+1 16+1 95", b4="67 72 68 66 62", b5="70 50 26 73 74 71", b6="92 4 99 37 38 33", b7="94 55 56 58", spare="87 29 59 96 97 84 13 19 9 12 0 10 8 15 27 36 28 40 42 60 52 64 57"),
 "journal": dict(c0="35", c1="67+2 63", c2="66 68 36", c3="39 41 37 42 47 49 25 26", c5="51 45 38 33 32 57", c4="52 53 54 61 8 50 70", c6="55 22 60+3.4 24 23 64 65 13 21", c7="29 9 11 27 56 30", spare="7 44 43 46 48 12 14 15 16 17 18 4 6 5+4 34 1 2 31"),
 "bleach": dict(d0="109", d1="130 125 111", d2="51 37 69 53 137+4 52", d5="106 107 117 132 119 113 115 122 120", d3="27 66 62 47 116 43", d6="124 128 136 103", d4="108 102 139 134", d7="133 7+2 123+1 105", spare="60 61 64 126 29 30 114 26 36 42 112 100 2 32 135 118 110 22 46 33 28 131 129 67 65 40 41"),
 "clover": dict(e0="14", e1="27 47 117", e2="137 139 140 96+1 131+.8 129+1.4", e3="114 68 77 36 120 92", e5="104 134 135 136 105", e4="30+1.2 62 56 88 111 86 107 83 100 21 46", e6="43 145 10 50 24 73 82 81", e7="13 118 38 148+1 64", spare="18 9 22 108 6 63 89 91 25 101 110 119 80 78 57 52 54 40 45 44 19 20 5 8 7 0 3 28+1 94 95 97 32 33 147 144"),
 "witch": dict(f0="w22", f1="w29 26", f2="w21 w38", f3="6 9 w5 11 10 w36", f4="12 13 w9 w23 27", f5="w19 43 40", f6="w27 5 w35 45 w30", f7="w34 w31 w20 24+.7 w17 w18 25 w32 w33", f8="w7 1 w37 47 w24 w25 w28 w10", spare="46 15 55 50 56 w1 w16 w15 w14 w13 w0 w40 3 2 4 7 8 44 48 49 51 52 54 17 22 23 33"),
 "sbr": dict(g0="2 71", g1="52 73 67", g2="47 49 66 63 68 78 46+1", g3="45 88 54 31 8 55 33 56", g5="29 30 61 24 16 14 10", g4="69 64 3 82 11 85", g6="76+.7 77 86 12 83 87+1", g7="79+.6 58 84 94 95 92", spare="7 23 40 9 22 42 53 57 4 62 60 51 74 75 80 81 93 87+4 18 19 20 21+1.5 25 26 28 32 34 35 37 39 41 43 44"),
 "jjk": dict(i0="15", i1="51 34 29", i2="79 47 78 70", i3="57 53 56 61 77 45+1", i4="64 44 20 91 92 71 65 3", i5="99 21 67 73 86 98", i6="72 84 36 38 37 88 90 93", spare="74 54 49+2.4 19 14 0 2 18 16 17 82 83 75 76 80 81+.5 95 96 89 35 39 69+3 69+6 52 55 60 46 48 68+3"),
 "rezero": dict(j0="85", j1="73 79+1.3", j2="43 63 51", j3="36 40 35 10 72 67+1.4 56 84", j4="89 98 99 17+2 12 65 82 66", j6="29 28 46 47 59 60 61 3 94", j7="75 76 93 96 97 81 92 91 90", j5="74 88+1.2", spare="5 8 64 39 0 37 41 42 44 45 26 27 25 22 23 13 80 78 77 69 71 70 83 87 86 68 4 6 14 15 34 30 31 62 58"),
 "frieren": dict(k0="12", k1="83 14", k2="68 45 46 39", k3="57 75 73 77 78+2 79 72 74", k6="64 92 69 71 70 66 80 87 88 89 90", k4="19 40 93 23 38 20 29 43", k7="50 53 121 51 108 109 116 115 52 112 28 117", k8="7 8 15 81 82 91", k5="67 63 33", spare="18 58 59 5 16 17 65 47 56 6 3 2 41 42 44 61 84 94 101 103 105 106 110 113 118 120 26 104 24 31 32"),
 "own": dict(q1="18 9 12 25", q2="26 34 30 36+.9 39", q3="38 45 44", q4="46 48 56 82+3 83 85", q5="101+2.45", spare="60 91 61 13 5 24 74 90"),
 "extra": dict(x1="oshi:44 hells:22 nippon:43 edgec:26", x2="oshi:37 oshi:41 oshi:35 oshi:42 oshi:28 oshi:31 oshi:47+1 oshi:34", x3="hells:35+2 hells:45 hells:41 hells:46 hells:38 hells:17 hells:26", x4="nippon:39 nippon:8 nippon:44 nippon:47 nippon:48 nippon:18+3 nippon:34 nippon:5 nippon:31 nippon:30", x5="edgec:11 edgec:2 edgec:13 edgec:43 edgec:16 edgec:27", spare=""),
}
SPARE_X = dict(x1="oshi:39 hells:43 nippon:20 oshi:26 nippon:46", x2="oshi:36 oshi:49 oshi:24 oshi:19 oshi:14 oshi:8 oshi:45", x3="hells:7 hells:16 hells:21+7 hells:10 hells:2 hells:27 hells:47", x4="nippon:37+4 nippon:24 nippon:2 nippon:6 nippon:28 nippon:33 nippon:36 nippon:12", x5="edgec:34 edgec:6 edgec:28 edgec:30 edgec:23 edgec:35 edgec:15")
NEAR = {  # the four that just missed the list
 "x2": ("", "oshi", "OSHI NO KO", "SEASON 3", "Doga Kobo  ·  11 episodes  ·  Crunchyroll", (255, 110, 190)),
 "x3": ("", "hells", "HELL'S PARADISE", "SEASON 2", "MAPPA  ·  12 episodes  ·  Crunchyroll", (255, 120, 70)),
 "x4": ("", "nippon", "NIPPON SANGOKU", "NEW SERIES", "Studio Kafka  ·  12 episodes  ·  Prime Video", (255, 80, 70)),
 "x5": ("", "edgec", "CYBERPUNK: EDGERUNNERS 2", "NEW STORY", "Studio Trigger  ·  10 episodes  ·  Netflix", (250, 235, 70)),
}
HOOK = dict(  # section:shot
 h1="frieren:53 jjk:29 bleach:27 clover:62 sbr:71 rezero:63 witch:w22 mushoku:18 apoth:50+1 journal:63 bleach:125 jjk:92 frieren:121",
 h2="clover:68 rezero:51 sbr:56 bleach:108 witch:26+.6 frieren:83 jjk:57",
 h3="apoth:93 mushoku:43 journal:53 bleach:60 clover:27 witch:w23 rezero:43 sbr:64 jjk:51 frieren:45 mushoku:96 apoth:92",
 h4="rezero:35 rezero:40 rezero:88+1.4 bleach:130 clover:117",
 h5="frieren:50 jjk:15 bleach:51 sbr:49 witch:15 clover:114 mushoku:1 rezero:79+1.5 apoth:89 journal:70 own:25 own:9 own:18",
 spare="bleach:66 jjk:64 sbr:70 frieren:51 clover:86 rezero:36 bleach:126 jjk:20 clover:111 sbr:69 frieren:12 witch:w17 rezero:61")
SUB = "frieren:64 rezero:88 jjk:34 bleach:112 witch:w35 sbr:82 frieren:28 clover:128 apoth:99 mushoku:5"
GRID = {"mushoku": "5 1 43 96", "apoth": "89 92 87 84", "journal": "35 63 61 36", "bleach": "51 137+3 112 7+2", "clover": "92 14 114 13", "witch": "26 w22 w35 w38", "sbr": "49 2 82 88", "jjk": "15 29 53 54", "rezero": "85 88 65 36", "frieren": "83 12 68 73"}
ECROP = (96, 108, 1728, 972)  # and the Netflix mark
WCROP = (276, 164, 1372, 772)  # cuts away the small credits in the corners of the Witch Hat opening
_S = {}
def shot(name, k):
    if ":" in k: name, k = k.split(":")
    w = k[0] == "w"; k = k.lstrip("w"); n, _, off = k.partition("+"); f = "witchop" if w else name
    s = _S.setdefault(f, json.loads((D / f"work/shots/{f}.json").read_text()))[int(n)]
    return dict(src=str(D / f"trailers/{s['src']}.mp4"), a=round(s["a"] + float(off or 0), 3), e=s["e"], crop=WCROP if w else ECROP if f == 'edgec' else None, id=f"{name}:{'w' if w else ''}{k}")
