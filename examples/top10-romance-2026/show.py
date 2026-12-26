"""Everything that belongs to THIS video. The other files are the machine and stay the same from video to video.
Shots are named SHOW:NUMBER, or just NUMBER inside that show's own list. The numbers are on the picture sheets work/shots/SHOW-p0.jpg that shots.py makes. "22+.5" starts half a second into shot 22."""
NAME = "top-10-romance-anime-2026"  # file names in final/
LANGS = ("en", "hi")  # the columns of script.txt after the id, in this order
ORDER = "open hook 10 9 8 7 6 5 4 extra 3 2 sub 1 bonus outro".split()  # "extra" (almost made it), "sub", "bonus" may be left out

# ---- the ranking. section, short name of the show, title, genre, where to watch, colour (red, green, blue)
RANK = [
    ("10", "tamon", "TAMON'S B-SIDE", "ROMANCE  ·  COMEDY  ·  IDOLS", "Crunchyroll  ·  13 episodes", (196, 140, 255)),
    ("9", "botan", "BOTAN KAMIINA FULLY BLOSSOMS WHEN DRUNK", "GIRLS' LOVE  ·  SLICE OF LIFE", "Crunchyroll  ·  12 episodes", (255, 186, 90)),
    ("8", "hundred", "THE 100 GIRLFRIENDS WHO REALLY LOVE YOU", "ROMANCE  ·  COMEDY  ·  HAREM", "Crunchyroll  ·  Season 3  ·  12 episodes", (255, 120, 190)),
    ("7", "second", "I MADE FRIENDS WITH THE SECOND PRETTIEST GIRL", "ROMANCE  ·  COMEDY  ·  SCHOOL", "Crunchyroll  ·  12 episodes", (110, 200, 255)),
    ("6", "bluebox", "BLUE BOX", "ROMANCE  ·  SPORTS  ·  SCHOOL", "Netflix  ·  Season 2  ·  12 episodes", (90, 150, 255)),
    ("5", "prism", "LOVE THROUGH A PRISM", "ROMANCE  ·  DRAMA  ·  HISTORICAL", "Netflix  ·  20 episodes", (150, 170, 255)),
    ("4", "smoking", "SMOKING BEHIND THE SUPERMARKET WITH YOU", "ROMANCE  ·  COMEDY  ·  SLICE OF LIFE", "Crunchyroll  ·  12 episodes", (255, 104, 96)),
    ("3", "unseen", "LOVE UNSEEN BENEATH THE CLEAR NIGHT SKY", "ROMANCE  ·  DRAMA", "Crunchyroll  ·  12 episodes", (170, 150, 255)),
    ("2", "ice", "THE RAMPARTS OF ICE", "ROMANCE  ·  DRAMA  ·  SCHOOL", "Netflix  ·  2 seasons, complete", (104, 206, 255)),
    ("1", "polar", "YOU AND I ARE POLAR OPPOSITES", "ROMANCE  ·  COMEDY  ·  SCHOOL", "Crunchyroll  ·  2 seasons, complete", (255, 126, 170)),
]
DUB = dict(tamon=True, botan=False, hundred=True, second=False, bluebox=True, prism=True, smoking=True, unseen=False, ice=True, polar=True, nakamura=True, firefly=True, potion=False, klutzy=True)  # English dub, checked 26 Dec 2026
SHORT = dict(botan="BOTAN KAMIINA", hundred="100 GIRLFRIENDS", second="SECOND PRETTIEST GIRL", smoking="SMOKING BEHIND THE SUPERMARKET", unseen="LOVE UNSEEN", polar="POLAR OPPOSITES")  # long names, for the small corner label
NEAR = {  # "almost made it": line in script.txt -> the same facts
    "x2": ("", "nakamura", "GO FOR IT, NAKAMURA-KUN!!", "BOYS' LOVE  ·  COMEDY  ·  SCHOOL", "Crunchyroll  ·  13 episodes", (90, 220, 190)),
    "x3": ("", "firefly", "FIREFLY WEDDING", "ROMANCE  ·  DRAMA  ·  HISTORICAL", "Crunchyroll  ·  12 episodes", (255, 150, 70)),
    "x4": ("", "potion", "HELLO, I AM A WITCH", "ROMANCE  ·  FANTASY", "Crunchyroll  ·  12 episodes", (180, 150, 255)),
    "x5": ("", "klutzy", "THE KLUTZY CLASS MONITOR", "ROMANCE  ·  COMEDY  ·  SCHOOL", "Crunchyroll  ·  12 episodes", (255, 100, 130)),
}

# ---- numbers on screen: line -> (big text, small text, seconds after the line starts, seconds after it ends). A list of rows gives a table.
STATS = dict(
    t7=("#2", "FANS' BEST ROMANCE  ·  WINTER", .3, -2.2),
    c6=("7,453", "WORDS IN ONE SPEECH  ·  WORLD RECORD", 1.4, .1),
    d7=("#1", "FANS' BEST ROMANCE  ·  SPRING", .4, .1),
    e6=("10M+", "MANGA COPIES", .5, -2.0),
    i7=("29.85%", "FANS' BEST ROMANCE  ·  SUMMER", .5, .2),
    m8=([("AniList viewers", "#2"), ("AniList score", "#2"), ("MyAnimeList score", "#2"), ("Fan vote", "#2")], "AMONG ROMANCE ANIME", .8, .3))
TITLE = ("h5", "TOP 10 ROMANCE ANIME", "OF 2026", 230)  # the only words in the hook: on which line, big, small, letter size
OUTRO = ("WHO IS YOUR FAVORITE COUPLE?", "TELL US IN THE COMMENTS")
BONUS = dict(tag="OUR OWN ANIME", until="q5", click="q3")  # corner label until this line; click: a click sound after this line (it is part of the story)

# ---- talking scenes: after which line the narrator is quiet and the characters speak. src: trailer, a: second in it, d: length (quarter seconds), sub: our own English lines (from, to, "one|two") when the clip has none
SCENES = dict(
    t2=dict(src="tamon-4", a=1.9, d=4.25), t5=dict(src="tamon-3", a=46.6, d=4.0),
    b2=dict(src="botan-1", a=18.75, d=5.75), b4=dict(src="botan-1", a=100.6, d=5.75),
    c2=dict(src="hundred-3", a=12.0, d=6.0), c4=dict(src="hundred-3", a=61.0, d=4.25),
    d2=dict(src="second-5", a=11.1, d=5.0), d5=dict(src="second-4", a=65.0, d=3.5),
    e2=dict(src="bluebox-9", a=13.4, d=5.0), e4=dict(src="bluebox-5", a=23.0, d=6.5),
    f2=dict(src="prism-9", a=37.0, d=7.5), f5=dict(src="prism-9", a=177.8, d=7.5),
    g2=dict(src="smoking-7", a=32.0, d=7.0), g5=dict(src="smoking-8", a=105.5, d=5.25),
    i2=dict(src="unseen-2", a=54.0, d=6.0), i5=dict(src="unseen-8", a=55.0, d=7.0),
    k2=dict(src="ice-11", a=24.2, d=5.5), k5=dict(src="ice-8", a=82.6, d=6.25),
    m2=dict(src="polar-13", a=61.9, d=6.5), m5=dict(src="polar-11", a=34.6, d=7.5))

# ---- the start: the best moments, whole scenes, no talking and no writing. (shot, seconds)
OPEN = [
    ("ice:20", 1.5), ("bluebox:17", 1.5), ("prism:56", 1.75), ("bluebox:16", 1.0), ("second:48", 1.25), ("tamon:91+2.2", 2.0), ("polar:21", 1.5), ("unseen:55+1.6", 1.5)]
OPEN_BIG = 5  # which of them is the biggest moment, counted from 0: the music stops just before it
OPEN_SOFT = True  # piano, harp and strings; False: drums and low strings
OPEN_SFX = []  # recorded sounds on exact moments: ("part of the file name", second, loudness, dict(speed=.8, d=1.2, high=500, low=900, pan=.2, rise=True)). Empty: made sounds on every cut

# ---- which shots play under which spoken line
HOOK = dict(
    h2="ice:12+1 bluebox:14 tamon:23+1 prism:51+3 botan:129",
    h3="hundred:55 second:10 bluebox:35 smoking:13 ice:78+1 prism:64 tamon:40",
    h5="tamon:24 ice:18 hundred:53 second:9 bluebox:19 prism:47 own:25 own:9 own:18",
    spare="bluebox:42 second:8 ice:4 hundred:4 botan:106 prism:59 smoking:36 tamon:18+1 bluebox:28 second:17 ice:10 prism:46 hundred:50 botan:18 tamon:22")
ON_WORD = {  # the picture changes exactly on a spoken word: [(word, shots, spare shots)...], the word where that ends, shots for the rest
    ("en", "h1"): ([(None, "unseen:13 unseen:16", "unseen:61"), ("guy", "hundred:15 hundred:43", "hundred:16 hundred:4 hundred:55"), ("love", "smoking:9", "smoking:2 smoking:22")], "cigarette", "smoking:31 smoking:5"),
    ("hi", "h1"): ([(None, "unseen:13 unseen:16 unseen:59", "unseen:61"), ("लड़का", "hundred:15 hundred:43", "hundred:16 hundred:4 hundred:55"), ("love", "smoking:9 smoking:2", "smoking:4 smoking:22")], "cigarette", "smoking:31 smoking:5"),
    ("en", "h4"): ([(None, "prism:1 prism:3 prism:2", "prism:61 prism:63"), ("needs", "unseen:63 ice:191", "unseen:60+7 unseen:66"), ("And", "bluebox:21", "bluebox:22 bluebox:23")], "They", "bluebox:25 second:47 second:16"),
    ("hi", "h4"): ([(None, "prism:1 prism:3 prism:2", "prism:61 prism:63"), ("tissue", "unseen:63 ice:191", "unseen:60+7 unseen:66"), ("number", "bluebox:21", "bluebox:22 bluebox:23")], "पहले", "bluebox:25 second:47 second:16")}
SUB = "bluebox:43+1 second:13 unseen:57 ice:17 smoking:17 botan:126 hundred:41 prism:71 tamon:12 botan:130"
CLIPS = {
    "tamon": dict(t0="8", t1="7 45", t2="40 10",
        t3="2 53 54 64 77 70 74", t4="26 27 65 57 28+.5", t5="67 72 68 69",
        t6="23 18 25 66 35 56 76", t7="47 46 91+1 92 93 1 94",
        spare="58 55 0 3 4 5 6 11 12 13 14 15 16 17 19 20 21 22 24 29 30 31 32 33 34 36 37 41 42 43 44 48 49 50 51 52 71+1 73 75 78 83 84 85 88 95 97"),
    "botan": dict(b0="117", b1="29 45", b2="22 106",
        b3="18 26 27 24 107 110 21", b4="23 28 112 132 20 129",
        b5="128 32 41 36 123 133 141 37 131 146", b6="10 114 143 148 119 136 5 34 104",
        spare="0 8 14 16 19 9 12 13 44 102 103 105 108 109 111 118 121 122 125 126 135 137 139 140 144 145 147 4 6 7 17 25 30 33 101 115 116 124 127 142"),
    "hundred": dict(c0="15", c1="4 37 35", c2="43",
        c3="22 13 49+2 50 52 8 9", c4="18 19 20 1+5",
        c5="2 5 55 56 53", c6="16 14 3 54", c7="57 6 10 11 28 58",
        spare="21 12 30 34 44 45 42 41 29 1 60 39 32 51 0 38 40 47 33"),
    "second": dict(d0="48", d1="47 44", d2="5",
        d3="25 31 23 35 33 34", d4="82 85+2.4 22 30 40 89", d5="20+2 55 21 10",
        d6="28 92 90 87 16 17 1", d7="74 19 13 9 12 45+1",
        spare="7 8 4 2 37 36 24 29 39 38 26 27 14 51 50 80 88 91 94 96 98 99 57 43 42 6 11 41 46 52 53 61 64 66"),
    "bluebox": dict(e0="17", e1="37", e2="36 21",
        e3="59 54 61 56 68 53 88", e4="1 2 4 5 6",
        e5="57 58 63 65 22 75 86", e6="35 42 62 67 44 49", e7="14 16 18 19 25 28",
        spare="23 24 27 29 30 33 79 80 78 82 84 89 92 93 94 95 41 47 48 52 55 66 69 71 76 77 9 10 12 0 26 15 43 87 91 45 46"),
    "prism": dict(f0="56", f1="51+3", f2="2 3 17",
        f3="1 61 59 69 66 36 37", f4="84 78 19 53 13", f5="63 64 4 5 44 47",
        f6="9 52 46 55 72", f7="54 30 58+8 28 27 43 14 7",
        spare="40 42 45 41 60 62 65 67 68 70 71 73 74 76 15 16 18 20 21 23 25 29 32+4 34 35 49 48 50 82 88 89 95 94 96 98 26 11"),
    "smoking": dict(g0="5", g1="7 36", g2="10 63",
        g3="8 25 89 29 35 37 53 38 60", g4="92 96 33 9 30 31 27 28 56", g5="57 65 50 58",
        g6="44 95 24 11 15 14 13 52+1.5 90", g7="1 2 3 4 21 43 18",
        spare="16 17 22 23 40 41 42 45 47 48 61 62 70 73 74 76 77 84 85 86 94 19 20 49 51 54 59 32+1.7 72 75 83 87 6 0 12 55 63 64"),
    "unseen": dict(i0="16", i1="64 13", i2="7 41+1",
        i3="2 24+1 5 54+6 62 14 9 63", i4="61 8 59 17 11", i5="34 68 20 60+6 33 73",
        i6="19 74 21 39 26 10", i7="56 58 57 6 1", i8="35 36 38 70 23 66",
        spare="0 3 12 15 18 22 25 40 65 69 71 72 75 77 78 79 80 81 67+30 67+45 67+60 54+1 60+1"),
    "ice": dict(k0="16", k1="20 21", k2="2 55",
        k3="133 131 117 62 129+1.8 33 31", k4="59 66 68 112 146 61",
        k5="10 12+1 11 67 69 29 113", k6="144 145 147 150 154 139 140 141 160",
        k7="84+2 79+2.5 80 162 195 182 194 123 107",
        spare="1 3 4 6 8 9 14 15 17 18 19 22 24 25 26 27 32 34 35 57 60 64 65 70 73 74 100 105 106 108 109 110 115 116 118+1.2 128 134 135 137 148 149 152 153 156 161 168 169 171 174 175 176 198 183 187 78+1"),
    "polar": dict(m0="37", m1="38 43", m2="168 119",
        m3="0 34 35 32 33 30 36 40 116 117", m4="118 113 17 16 18 114 115", m5="3 2 28 27 112",
        m6="21 22 23 132 133 29 14", m7="169 199 171 172 167 42 135", m8="156 10 13 150 142 187 188 186",
        m9="19 15 11 12 197 162 163",
        spare="39 31 41 44 45 46 47 24 25 26 134 136 137 139 140 141 146 147 148 151 152 153 155 157 158 159 160 161 164 166 170 173 175 176 177 182 183 185 190 191 192 194 195 121 122 124 125 4 5"),
    "own": dict(q1="9 12 25 5", q2="26 31 32 29 36+.9 41", q3="45 43 46", q4="73 72 88 90 89 87 86", q5="101+2.45", spare="60 61 82+3 68 74 91 24 66 47"),
    "extra": dict(x1="nakamura:7 firefly:0 potion:1 klutzy:83", x2="nakamura:9 nakamura:17 nakamura:8 nakamura:14 nakamura:15 nakamura:31 nakamura:2 nakamura:4",
        x3="firefly:3 firefly:4 firefly:2 firefly:1 firefly:7 firefly:13 firefly:11", x4="potion:6+1 potion:4 potion:5 potion:16 potion:9 potion:18 potion:8",
        x5="klutzy:77 klutzy:68 klutzy:71 klutzy:78 klutzy:70 klutzy:84 klutzy:80", spare=""),
}
SPARE = dict(x1="nakamura:0 firefly:14 potion:3 klutzy:56", x2="nakamura:16 nakamura:18 nakamura:12 nakamura:10 nakamura:35 nakamura:32 nakamura:34", x3="firefly:14 firefly:10 firefly:5 firefly:16 firefly:6", x4="potion:2 potion:3 potion:7 potion:10 potion:12 potion:14 potion:11", x5="klutzy:69 klutzy:56 klutzy:0 klutzy:75 klutzy:79 klutzy:83+1")  # spare shots for lines that change show
HOLD = {"q5"}  # lines where one shot may stay as long as it likes
GRID = dict(tamon="56 47 20 8", botan="106 141 0 29", hundred="4 5 50 53", second="1 8 4 82", bluebox="30 35 19 75", prism="59 56 9 33", smoking="29 5 64 21", unseen="7 14 9 74", ice="10 21 12 144", polar="37 171 199 39")  # the ten small windows at the end

# ---- channel logos in a corner of some trailers: how the reader sees them, and the part of the picture that is kept (x, y, width, height)
_TBS = ('T[A-Z0-9]{1,2}S?[.:]?', (212, 119, 1708, 961)); _NET = ('.{0,3}(ETFL|NETF|FLIX|NFTF|NETE|METF|NEIF|TFLI).{0,4}', (96, 108, 1728, 972))
_CR = (r"(?i).{0,4}(CRUNCH|UNCHYR|CHYROL).*|.*(COMMITTEE|COMMITTE|PARTNERS|SHUEISHA|SHUEI|CREATIVE CORP|KAKEKOI|PROJECT|HAKUSENSHA|KADOKAWA|SQUARE ENIX|AKITA|VERTEX|FUTABASHA|OVERLAP|©).*", (136, 98, 1648, 927))
LOGO = {**{f"ice-{i}": _TBS for i in (1, 2, 3, 4, 5, 8, 9, 10)}, **{f"prism-{i}": _NET for i in range(1, 12)}, **{f"ice-{i}": _NET for i in (6, 7, 11, 12)}, **{f"bluebox-{i}": _NET for i in (5, 6, 7, 8, 9)},
        **{f"{n}-{i}": _CR for n, k in dict(polar=(7, 8, 10, 11, 12), unseen=(7, 8, 9, 10), smoking=(4, 5, 7, 8), hundred=(5, 7), botan=(3, 4, 5, 7), tamon=(5, 6, 7, 8), firefly=(2,), potion=(2,), klutzy=(2, 3, 4, 5), nakamura=(3,)).items() for i in k}}
LOGO.update({f"klutzy-{i}": (r"(?s).*", (266, 104, 1387, 780)) for i in (2, 4, 5)})  # subtitles all the way through: keep only the picture above them
OWN_SIGNS = "LIVE AT ELEVEN ON AIR NIGHT LINE QUIET PLEASE MICROPHONES LIE MISSING ARCHIVE SIGN-OUT BOOK EVIDENCE"  # writing that belongs in our own bonus clip, so check.sh leaves it alone

# ---- voices. pause: longest silence kept; speed: played faster by this much; aim: (middle pitch in Hz, fewest, most words a minute) for pick.py
_SAY = "Tamon is TAH-mohn, Utage is oo-TAH-gay, Botan is BOH-tahn, Kamiina is kah-mee-EE-nah, Ibuki is ee-BOO-kee, Rentaro is REN-tah-roh, Maki is MAH-kee, Umi is OO-mee, Taiki is TIE-kee, Chinatsu is chee-NAHT-soo, Lili is LEE-lee, Yoko Kamio is YOH-koh kah-MEE-oh, Sasaki is sah-SAH-kee, Yamada is yah-MAH-dah, Nakamura is nah-kah-MOO-rah, Kakeru is kah-KEH-roo, Koharu is koh-HAH-roo, Koyuki is koh-YOO-kee, Minato is mee-NAH-toh, Kocha Agasawa is KOH-cha ah-gah-SAH-wah, Tani is TAH-nee, Eli is EE-lye."
VOICE = dict(
    en=dict(voice="verse", pause=.18, speed=1.12, aim=(176, 188, 230), rank="Hyped anime YouTuber, twenties, American accent. Loud, bright, excited. Read the text exactly one time, quickly, then stop.",
        how="Voice: a hyped anime YouTuber in his twenties, American accent, close to the microphone, telling his best friend about the love stories he adores. Pace: VERY FAST, about 205 words a minute, words run together, almost no gap between sentences. Pitch: sentences start HIGH and excited and dive down on the last word, like dropping a punchline. Emotion: huge enthusiasm and a big warm smile you can hear, cheeky jokes said with a smirk, real tenderness when a line is sweet or sad, without slowing down. Never calm, never slow, never a documentary narrator. Same voice and same distance to the microphone all the way. Names: " + _SAY),
    hi=dict(voice="own", pause=.3, speed=1.05, aim=(150, 150, 215), rank="", how=""))
TAKES = {"6n": 24, "2n": 24, "5n": 20, "8n": 14, "9b": 10, "7b": 10, "6": 9, "6b": 10, "5b": 10, "4": 9, "4b": 10, "3": 9, "3b": 10, "2": 9, "2b": 10, "1": 9, "bonus": 9}  # sections that need more tries than usual

# ---- music: a mood per section (calm sly tender epic rage wonder west dark grand, see sound.py), which ones play strong, and how many half tones higher
MOOD = {"hook": "wonder", "10": "sly", "9": "calm", "8": "sly", "7": "wonder", "6": "west", "5": "grand", "4": "calm", "extra": "sly", "3": "tender", "2": "tender", "sub": "wonder", "1": "grand", "bonus": "dark", "outro": "calm"}
STRONG = {"hook", "8", "6", "1"}
KEY = 0

# ---- YouTube. All writing in English, for every language of narration
YOUTUBE = dict(
    title=dict(en="Top 10 Romance Anime of 2026 (Where to Watch + English Dub)", hi="Top 10 Romance Anime of 2026 in Hindi (Where to Watch + English Dub)"),
    intro="The ten best romance anime of 2026, ranked by scores and fan votes. For every anime you will see the genre, where to watch it, and if it has an English dub. Stay till the end for a bonus: The Quiet Hour, our own original anime.",
    ask="Who is your favorite couple of the year? Tell us in the comments.",
    ranked="average place across MyAnimeList score, AniList score, AniList viewers (26 Dec 2026) and Anime Corner's Best Romance votes of each season (autumn votes are not out yet, and for summer only the winner is published, so those shows are ranked without it). Two seasons in one year count as one anime",
    bonus="Bonus: The Quiet Hour (our own anime)", hashtags="#anime #romanceanime #top10anime",
    tags="top 10 romance anime 2026, romance anime 2026, best romance anime, best romance anime 2026, new romance anime, romance anime english dub, high school romance anime, romcom anime, you and i are polar opposites, the ramparts of ice, love unseen beneath the clear night sky, smoking behind the supermarket with you, love through a prism, blue box season 2, 100 girlfriends season 3, tamons b side, the quiet hour anime",
    more_tags=dict(hi="romance anime in hindi, top 10 anime hindi"))
ADS = ("8", "5", "extra", "sub")  # an ad break at the start of these sections
THUMB = dict(en=dict(shot="bluebox:18+1", big="TOP 10", small="ROMANCE"), hi=dict(shot="unseen:9", big="TOP 10", small="ROMANCE", badge="HINDI"))  # one face, on the right side of the shot; the words go on the left
