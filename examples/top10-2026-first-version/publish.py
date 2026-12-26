"""YouTube text with chapters and places for ads, and the thumbnails. work/venv/bin/python publish.py -> final/"""
import os, sys
if "DYLD_FALLBACK_LIBRARY_PATH" not in os.environ: os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = "/opt/homebrew/lib"; os.execv(sys.executable, [sys.executable] + sys.argv)
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from plan import D, RANK, shot
from timeline import timeline
c = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
SRC = "AniList score and viewers (24 Dec 2026), MyAnimeList score (Nov 2026), CBR staff list, Furansu Japon list, anime-awards.org fan vote"
for l in ("en", "hi"):
    S, T = timeline(l); hi = l == "hi"; ch = []
    for s in S:
        r = s["rank"]; n = {"hook": "Intro", "extra": "Almost made it", "sub": None, "bonus": "Bonus: The Quiet Hour (our own anime)", "outro": None}.get(s["sc"], r and f"#{r[0]} {r[2].title() if r[1] not in ('jjk',) else 'Jujutsu Kaisen'} – {r[3].title()}")
        if n: ch.append(f"{c(s['start'])} {n.replace(chr(39) + "S", chr(39) + "s").replace("Jojo", "JoJo").replace(" With ", " with ")}")
    ads = [c(s["start"]) for s in S if s["sc"] in ("8", "5", "extra", "sub")]
    title = "Top 10 Best Anime of 2026" + (" in Hindi" if hi else "") + " (The Highest Rated Is NOT #1)"
    intro = "Around 250 new anime came out in 2026. We combined six different rankings to find the ten best. Stay till the end for a bonus: The Quiet Hour, our own original anime."
    watch = "Narrated in Hindi. " if hi else ""
    tags = "top 10 anime 2026, best anime 2026, best anime of the year, top anime 2026, anime of the year 2026, frieren season 2, re zero season 4, jujutsu kaisen season 3, steel ball run, witch hat atelier, black clover season 2, bleach thousand year blood war, apothecary diaries season 3, mushoku tensei season 3, anime recommendations, anime ranking, the quiet hour anime" + (", best anime in hindi, top 10 anime hindi, anime hindi" if hi else "")
    (D / f"final/youtube-{l}.txt").write_text(f"TITLE\n{title}\n\nDESCRIPTION\n{intro}\n{watch}Which one did we get wrong? Tell us in the comments.\n\n" + "\n".join(ch) + f"\n\nHow we ranked: average place across {SRC}.\nWhere to watch can differ by country.\n\nAnime clips belong to their studios and publishers and are used here for review and commentary. Music is original. The narration is AI-generated.\n\n#anime #top10anime #anime2026\n\nTAGS\n{tags}\n\nAD BREAKS\n{', '.join(ads)}\n")
    # thumbnail: one face, few words; the Hindi one has its own picture and a HINDI badge
    k = shot("jjk", "57") if hi else shot("frieren", "83"); f = D / f"work/chk/thumb-{l}.png"; subprocess.run(["ffmpeg", "-v", "fatal", "-y", "-ss", f"{k['a'] + .3:.2f}", "-i", k["src"], "-frames:v", "1", str(f)], check=True); im = Image.open(f).convert("RGB").resize((1920, 1080)).crop((250, 40, 1770, 895) if hi else (0, 150, 1360, 915)).resize((1280, 720), Image.LANCZOS)
    g = Image.new("L", (1280, 720)); d = ImageDraw.Draw(g); [d.line((x, 0, x, 720), fill=int(235 * max(0, 1 - x / 760) ** .8)) for x in range(1280)]; im.paste(Image.new("RGB", im.size, (14, 10, 24)), mask=g); d = ImageDraw.Draw(im); A = lambda s: ImageFont.truetype(str(D / "fonts/Anton-Regular.ttf"), s); y = -76 if hi else 0
    d.text((48, 96 + y), "TOP 10", font=A(214), fill="white", stroke_width=4, stroke_fill=(14, 10, 24)); d.text((52, 356 + y), "2026", font=A(214), fill=(255, 208, 80), stroke_width=4, stroke_fill=(14, 10, 24))
    if hi: d.rectangle((52, 566, 372, 690), fill=(230, 28, 38)); w = d.textlength("HINDI", font=A(96)); d.text((212 - w / 2, 628), "HINDI", font=A(96), fill="white", anchor="lm")
    im.save(D / f"final/thumbnail-{l}.png")
    print(open(D / f"final/youtube-{l}.txt").read() )
