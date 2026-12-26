"""Everything that belongs to THIS video. The other files are the machine and stay the same from video to video.
Shots are named SHOW:NUMBER, or just NUMBER inside that show's own list. The numbers are on the picture sheets work/shots/SHOW-p0.jpg that shots.py makes. "22+.5" starts half a second into shot 22."""
NAME = "top-10-new-anime-2026"  # file names in final/
LANGS = ("en", "hi")  # the columns of script.txt after the id, in this order
ORDER = "open hook 10 9 8 7 6 5 4 extra 3 2 sub 1 bonus outro".split()  # "extra" (almost made it), "sub", "bonus" may be left out

# ---- the ranking. section, short name of the show, title, second line, facts, colour (red, green, blue)
RANK = [
    ("10", "fool", "FOOL NIGHT", "NEW SERIES", "Sunrise × Shaft  ·  12 episodes  ·  Netflix", (120, 220, 90)),
    ("9", "prism", "LOVE THROUGH A PRISM", "ORIGINAL SERIES", "Wit Studio  ·  20 episodes  ·  Netflix", (150, 170, 255)),
    ("8", "daemons", "DAEMONS OF THE SHADOW REALM", "NEW SERIES", "Bones Film  ·  24 episodes  ·  Crunchyroll", (255, 176, 60)),
    ("7", "nippon", "NIPPON SANGOKU", "NEW SERIES", "Studio Kafka  ·  12 episodes  ·  Prime Video", (255, 72, 62)),
    ("6", "hero", "SENTENCED TO BE A HERO", "NEW SERIES", "Studio Kai  ·  12 episodes  ·  Crunchyroll", (255, 110, 50)),
    ("5", "ice", "THE RAMPARTS OF ICE", "NEW SERIES", "Studio Kai  ·  2 seasons, complete  ·  Netflix", (104, 206, 255)),
    ("4", "journal", "JOURNAL WITH WITCH", "NEW SERIES", "Shuka  ·  13 episodes  ·  Crunchyroll", (255, 176, 102)),
    ("3", "unseen", "LOVE UNSEEN BENEATH THE CLEAR NIGHT SKY", "NEW SERIES", "Makaria  ·  12 episodes  ·  Crunchyroll", (176, 140, 255)),
    ("2", "polar", "YOU AND I ARE POLAR OPPOSITES", "NEW SERIES", "Lapin Track  ·  2 seasons, complete  ·  Crunchyroll", (255, 126, 170)),
    ("1", "witch", "WITCH HAT ATELIER", "NEW SERIES", "BUG FILMS  ·  13 episodes  ·  Crunchyroll", (255, 214, 110)),
]
SHORT = dict(unseen="LOVE UNSEEN", polar="POLAR OPPOSITES", daemons="SHADOW REALM")  # long names, for the small corner label
DUB = {}  # short name -> True or False: shows ENGLISH DUB: YES / NO on the name card
NEAR = {  # "almost made it": line in script.txt -> the same facts
    "x2": ("", "jaadugar", "JAADUGAR", "A WITCH IN MONGOLIA", "Science SARU  ·  12 episodes  ·  Crunchyroll", (255, 150, 70)),
    "x3": ("", "smoking", "SMOKING BEHIND THE SUPERMARKET WITH YOU", "NEW SERIES", "Asahi Production  ·  12 episodes  ·  Crunchyroll", (255, 90, 90)),
    "x4": ("", "villainess", "THOUGH I AM AN INEPT VILLAINESS", "NEW SERIES", "Doga Kobo  ·  11 episodes  ·  Crunchyroll", (255, 110, 200)),
    "x5": ("", "toxin", "MARRIAGETOXIN", "NEW SERIES", "Bones Film  ·  13 episodes  ·  Crunchyroll", (150, 230, 80)),
}

# ---- numbers on screen: line -> (big text, small text, seconds after the line starts, seconds after it ends). A list of rows gives a table.
STATS = dict(
    d5=("#1", "COLLIDER  ·  BEST ANIME OF 2026", .5, .2),
    g2=("87/100", "ANILIST  ·  TOP NEW ANIME", .4, .4),
    i2=("8.9%", "OF THE SUMMER FAN VOTE", .5, .4),
    j2=("#5 + #2", "WRITTEN BY KOCHA AGASAWA", 1.6, .3),
    k2=([("CBR best debuts", "#1"), ("AniList viewers", "#1"), ("AniList score", "#2"), ("Season fan vote", "#2"), ("MyAnimeList score", "#3")], "AMONG NEW ANIME", .5, .7))
TITLE = ("h5", "TOP 10 NEW ANIME", "OF 2026", 250)  # the only words in the hook: on which line, big, small, letter size
OUTRO = ("WHICH ONE ARE YOU STARTING TONIGHT?", "TELL US IN THE COMMENTS")
BONUS = dict(tag="OUR OWN ANIME", until="q5", click="q3")  # corner label until this line; click: a click sound after this line (it is part of the story)

# ---- talking scenes: after these lines the narrator is quiet and the characters speak. src: trailer, a: second in it, d: length in quarter seconds.
# Example: SCENES = dict(a2=dict(src="fool-2", a=31.5, d=6.0)). talkfind.py finds clean ones, scsheet.py shows them. The lines before and after are recorded as separate takes
SCENES = {}

# ---- the start: the best moments, whole scenes, no talking and no writing. (shot, seconds)
OPEN = [
    ("daemons:99+1.1", 1.5), ("hero:22", 2.0), ("hero:26+.15", 1.0), ("daemons:71+.05", 1.0), ("hero:57", 1.25), ("fool:84", .75), ("witch:15", 1.25), ("daemons:41+.3", 2.0)]
OPEN_BIG = 4  # which of them is the biggest moment, counted from 0: the music stops just before it
OPEN_SOFT = False  # True: piano, harp and strings, for love stories. False: drums and low strings
OPEN_SFX = []  # recorded sounds on exact moments: ("part of the file name", second, loudness, dict(speed=.8, d=1.2, high=500, low=900, pan=.2, rise=True)). Empty: made sounds on every cut

# ---- which shots play under which spoken line
HOOK = dict(
    h1="frieren:83 jjk:51 rezero:63 frieren:53 jjk:57 rezero:88+1.2 frieren:121 jjk:64",
    h2="hero:30 daemons:69 witchop:21 nippon:58 prism:31",
    h3="polar:68 daemons:21+2 unseen:32 ice:12 witch:26",
    h4="ice:16 polar:51 journal:70 journal:67+2",
    h5="hero:27 daemons:20 witchop:22 nippon:52+2 fool:94 own:25 own:9 own:18",
    spare="hero:98 daemons:9 prism:27 witchop:38 nippon:67 hero:28 daemons:45 ice:52 unseen:7 nippon:60 polar:45 daemons:47 prism:29 fool:52 unseen:11",)
ON_WORD = {("en", "h1"): ([(None, "frieren:83", "frieren:50"), ("Jujutsu", "jjk:51", "jjk:64"), ("Re:Zero", "rezero:63", "rezero:43")], "Every", "frieren:53 jjk:57 rezero:88+1.2 frieren:121 jjk:29 rezero:79+1.3")}  # spoken names cut to their own show: (word, shot, spare shot)..., the word where that ends, shots for the rest of the line
SUB = "witchop:38 hero:28 daemons:45 polar:63 unseen:41 nippon:64 prism:29 ice:20 fool:18 journal:66"
CLIPS = {
    "fool": dict(
        a0="94",
        a1="32 33",
        a2="0 27 31 79",
        a3="39 28 71 16 17 52",
        a4="41 54 90 97 56 95 96",
        a5="24 63 60 61 65 82 83 76",
        a6="62 37 36 50 51 55",
        a7="58 93+1.2 84 87 85 68 69 98",
        spare="47 49 40 75 77 53 6 9+3 88 89 66 64 70 86 92 14 8 3 2 1 35 34 18 45 46 48 4 78 80 5 10",),
    "prism": dict(
        b0="31",
        b1="30 7",
        b2="3 2 1 36+4 34 35 44 40",
        b3="17 13 28 19 20 37",
        b4="21 24 23 27 14 18 9",
        b5="42 41 43 46 4",
        b6="29 33+2 26+3.5 25 22",
        b7="8 16 5 6 15 45 47 48",
        spare="49 39 10 11 12 33+6 36+9 45+4 47+5 48+3 44+3 38 39+3 37+3 32+.8",),
    "daemons": dict(
        c0="17",
        c1="21+2 20",
        c2="42 44 43 69 74 8",
        c3="56 52 53 18 13 62 65 66 68",
        c4="73 32 33 82 70 27 47",
        c5="75 76 71 41 99+1 14 15 38",
        c6="78 55 60 30 31 88 28 57",
        c7="45 19+6 16",
        spare="9 10 5 6 11 23 22 24 26 29 34 36 37 39 46 50 58 59 61 63 64 72 77 80 83 84 86 89 2 3 4 7+3 21+5 19+3 25+2 45+3 54 85 35",),
    "hero": dict(
        e0="97",
        e1="27+1 56",
        e2="32 33 34 35",
        e3="29 41 40 39 42 61 59 47 49",
        e4="36 48 51 50 65 20 82",
        e5="69 70 72 75 77 67+1 6 7 8 9 10",
        e6="53 57 96 55+1 66 80",
        e7="3 98 93 54 26 94 81 28 30",
        spare="16 17 19 21 22+1.2 23 24 37 38 43 44 46 52 62 68 71 73 74 76 78 79 83 84 85 86 87 88 89 90 91 92 99 18 12 13 14 64 45+5 11 15",),
    "ice": dict(
        f0="21",
        f1="14 20",
        f2="1 35 33+1 42 32 96+1",
        f3="4 10 7 88 5 93 90",
        f4="46 38 52 91 86 85 43 37",
        f5="81+4 84 82 76 47 94 78",
        f6="30 19 56+1 57+3 16 17 18",
        f7="29 27 25 23 39 22",
        spare="9 3 6 13 24 26 31 34 40 45 48 12 44 8 51 60 61 62 63 64 67 69 74 75 77 80 83 87 89 92 95 97 99 2 49 50 65 66 70 79",),
    "unseen": dict(
        i0="13",
        i1="7 14",
        i2="29 32 0 1",
        i3="34 24 3 2 20 17 6 4",
        i4="19 15 16 11 38",
        i5="39 23 37 8 5 28 10",
        i6="33 31 30 9 26",
        i7="35 36 21 12 22 27",
        spare="8+2.6 21+2.4 18 41 20+1.6 24+1.6 25",),
    "polar": dict(
        j0="49",
        j1="51 12",
        j2="ice:11 ice:15 14 10 13",
        j3="30 22 55 17 25 31 60+3 32",
        j4="34 36 35 68 66",
        j5="21 33 63 52 50 37",
        j6="84 88 91 95 99 96 86 85",
        j7="81 45 40 62 60 53 61",
        j8="26 20",
        spare="19 5 4 3 2 0 11 27 28 29 38 41 42 43 44 56 57 58 59 65 67 72 73 74 82 89 90 93 94 97 98 19+3 30+2.2 70 71 69 6",),
    "nippon": dict(
        d0="36",
        d1="57 58",
        d2="79 52+1.7 42 65 32 44",
        d3="73 8 95 66 82 47 76",
        d4="5 26 28 33 17 90 96 91",
        d5="69 55 56 45 70",
        d6="54 67 50 51 74 64",
        d7="59 60 61 29 25",
        spare="16+3 27 34+4 31 30 40 41 12 15 1 2 4 6 9 10 13 18 19 22 35 43 46 48 49 53 54+3 62 63 68 72 83 84 86 87 89 92 94 3 66+2.5 14",),
    "journal": dict(
        g0="35",
        g1="67+2 63",
        g2="66 68 70 73",
        g3="36 10 50 0 39 42 37 41",
        g4="47 46 51 9 23 25",
        g5="27 24 33 60+3.4 54",
        g6="8 29 52 53 61 26",
        g7="5 34 13 14 21 22",
        spare="38 45 32 31 40 43 44 48 49 30 1 2 3 4 6 7 12 15 16 17 18 19 28 56 62 64 65 72 73+3 5+7.5 5+4 71",),
    "witch": dict(
        k0="witchop:22",
        k1="26 witchop:29",
        k2="witchop:21 witchop:38 witchop:35 witchop:23",
        k3="6 9 11 10 12 13 witchop:19 43 7",
        k4="witchop:9 20 witchop:10 witchop:32 19 21 witchop:17 witchop:18 55 56",
        k5="witchop:36 witchop:31 witchop:34 48 44 49 27 witchop:5",
        k6="witchop:8 witchop:16 witchop:15 24 witchop:26 witchop:28 2 3 4",
        k7="witchop:24 witchop:25 witchop:37 45 47 witchop:30 46",
        k8="witchop:27 witchop:11 25 1 witchop:14 witchop:7",
        spare="5 15 16 17 22 23 33 50 51 52 53 54 8 0 40 witchop:0 witchop:1 witchop:3 witchop:4 witchop:6 witchop:13 witchop:20 witchop:33 witchop:8+3 witchop:12 witchop:40 witchop:39",),
    "own": dict(
        q1="9 12 25 5",
        q2="26 31 32 29 36+.9 41",
        q3="45 43 46",
        q4="73 72 88 90 89 87 86",
        q5="101+2.45",
        spare="60 61 82+3 68 74 91 24 66 47",),
    "extra": dict(
        x1="jaadugar:33 smoking:21 villainess:20 toxin:23",
        x2="jaadugar:5 jaadugar:48+1 jaadugar:26 jaadugar:29 jaadugar:41 jaadugar:45 jaadugar:16",
        x3="smoking:25 smoking:8 smoking:37 smoking:36 smoking:10 smoking:9 smoking:5",
        x4="villainess:7 villainess:5+2 villainess:6 villainess:24 villainess:33 villainess:42 villainess:45",
        x5="toxin:3 toxin:5 toxin:14 toxin:6 toxin:10 toxin:27 toxin:37",),
}
SPARE = dict(
    x1="jaadugar:25 smoking:43 villainess:2 toxin:12",
    x2="jaadugar:47+.7 jaadugar:46 jaadugar:23 jaadugar:12 jaadugar:40 jaadugar:31 jaadugar:8 jaadugar:24",
    x3="smoking:43 smoking:15 smoking:29 smoking:33 smoking:40 smoking:3 smoking:47 smoking:23",
    x4="villainess:43 villainess:39 villainess:28 villainess:18 villainess:44 villainess:46 villainess:13 villainess:10",
    x5="toxin:30 toxin:17 toxin:11 toxin:22 toxin:15 toxin:29 toxin:34",)  # spare shots for lines that change show
HOLD = {"q5"}  # lines where one shot may stay as long as it likes
GRID = dict(
    fool="94 84 52 98",
    prism="31 21 29 17",
    daemons="17 41 69 45",
    nippon="58 52+1.7 60 36",
    hero="97 27+1 57 3",
    ice="21 16 12 29",
    journal="35 63 66 70",
    unseen="7 16 39 32",
    polar="12 49 21 45",
    witch="26 witchop:22 witchop:35 witchop:38",)  # the ten small windows at the end

# ---- channel logos in a corner of some trailers: how the reader sees them, and the part of the picture that is kept (x, y, width, height)
_TBS = ('T[A-Z0-9]{1,2}S?[.:]?', (212, 119, 1708, 961)); _NET = ('.{0,3}(ETFL|NETF|FLIX|NFTF|NETE|METF|NEIF|TFLI).{0,4}', (96, 108, 1728, 972))
LOGO = {**{f"ice-{i}": _TBS for i in range(1, 6)}, **{f"prism-{i}": _NET for i in range(1, 6)}, "fool-4": _NET, "witchop-1": (r"$^", (276, 164, 1372, 772))}
OWN_SIGNS = "LIVE AT ELEVEN ON AIR NIGHT LINE QUIET PLEASE MICROPHONES LIE MISSING ARCHIVE SIGN-OUT BOOK EVIDENCE"  # writing that belongs in our own bonus clip, so check.sh leaves it alone

# ---- voices. pause: longest silence kept; speed: played faster by this much; aim: (middle pitch in Hz, fewest, most words a minute) for pick.py
_SAY = "Re:Zero is ray-ZERO, Frieren is FREE-ren, Atelier is at-ul-YAY, Aoteru is ah-oh-TEH-roo, Nippon Sangoku is nee-POHN sahn-GOH-koo, Koyuki is koh-YOO-kee, Kocha Agasawa is KOH-cha ah-gah-SAH-wah, Kakeru is kah-KEH-roo, Koharu is koh-HAH-roo, Makio is mah-KEE-oh, Yuru is YOO-roo, Xylo is ZYE-loh, Daemons is DEE-munz, Hiromu Arakawa is hee-ROH-moo ah-rah-KAH-wah, Eli is EE-lye."
VOICE = dict(
    en=dict(voice="verse", pause=.17, speed=1.14, aim=(178, 195, 235), rank="Hyped anime YouTuber, twenties, American accent. Loud, bright, excited. Read the text exactly one time, quickly, then stop.",
        how="Voice: a hyped anime YouTuber in his twenties, American accent, close to the microphone, talking at top speed because he cannot wait to tell you. Pace: VERY FAST, no slower than 210 words a minute, words run together, almost no gap between sentences, never pause for drama. Pitch: every sentence starts HIGH and excited and dives down hard on the last word, like dropping a punchline. Emotion: huge enthusiasm, cheeky, dry jokes said with a smirk, real amazement at the wild parts, honest feeling at the sad parts without ever slowing down. Never calm, never soft, never slow, never a documentary narrator. Same voice and same distance to the microphone all the way. Names: " + _SAY),
    hi=dict(voice="ash", pause=.3, speed=1.05, aim=(150, 150, 215), rank="Energetic Hindi YouTuber from Delhi. Loud, bright. Read the text exactly one time, quickly, then stop.",
        how="Voice: a young Hindi YouTuber from Delhi talking to friends, natural spoken Hindi with English words said the Indian way. Quick, warm, excited, never a news reader. Same voice all the way."))
TAKES = {"10n": 26, "6n": 26}  # sections that need more tries than usual

# ---- music: a mood per section (calm sly tender epic rage wonder west dark grand, see sound.py), which ones play strong, and how many half tones higher
MOOD = {"hook": "rage", "10": "dark", "9": "wonder", "8": "epic", "7": "west", "6": "rage", "5": "sly", "4": "tender", "extra": "sly", "3": "tender", "2": "calm", "sub": "wonder", "1": "grand", "bonus": "dark", "outro": "calm"}
STRONG = {"hook", "1", "8", "7", "6"}
KEY = 2

# ---- YouTube. All writing in English, for every language of narration
YOUTUBE = dict(
    title=dict(en="Top 10 NEW Anime of 2026 (No Sequels, All Start at Episode 1)", hi="Top 10 NEW Anime of 2026 in Hindi (No Sequels, All Start at Episode 1)"),
    intro="No season 2s, no season 3s. These are the ten best brand new anime of 2026, and you can start any of them tonight. Stay till the end for a bonus: The Quiet Hour, our own original anime.",
    ask="Which one are you starting tonight? Tell us in the comments.",
    ranked="average place across MyAnimeList score, AniList score and AniList viewers (25 Dec 2026), CBR best debuts list, and Anime Corner season votes (autumn shows are ranked without the vote, which is not out yet)",
    bonus="Bonus: The Quiet Hour (our own anime)", hashtags="#anime #top10anime #anime2026",
    tags="top 10 new anime 2026, new anime 2026, best new anime 2026, best anime to start, anime for beginners, new anime series 2026, witch hat atelier, you and i are polar opposites, love unseen beneath the clear night sky, journal with witch, ramparts of ice, sentenced to be a hero, nippon sangoku, daemons of the shadow realm, love through a prism, fool night, the quiet hour anime",
    more_tags=dict(hi="new anime in hindi, top 10 anime hindi"))
ADS = ("8", "5", "extra", "sub")  # an ad break at the start of these sections
THUMB = dict(en=dict(shot="witchop:36", big="TOP 10", small="NEW 2026"), hi=dict(shot="hero:36", big="TOP 10", small="NEW 2026", badge="HINDI"))  # one face, on the right side of the shot; the words go on the left
