"""YouTube text with chapters and places for ads, and the thumbnails -> final/"""
import subprocess
from PIL import Image, ImageDraw, ImageFont
import show as V
from plan import D, KIT, shot
from timeline import timeline
c = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"; Y = V.YOUTUBE; small = {"A", "An", "The", "Of", "With", "And", "To", "In", "On", "For"}
def name(s): w = s.title().replace("'S", "'s").split(); return " ".join(x.lower() if i and x in small else x for i, x in enumerate(w))
DARK = (14, 10, 24); A = lambda s: ImageFont.truetype(str(KIT / "fonts/Anton-Regular.ttf"), s)
for l in V.LANGS:
    S, T = timeline(l); ch = []
    for s in S:
        r = s["rank"]; n = {"open": "Intro", "extra": "Almost made it", "bonus": Y["bonus"]}.get(s["sc"], r and f"#{r[0]} {name(r[2])} – {name(r[3])}") or ("Intro" if s["sc"] == "hook" and "open" not in V.ORDER else None)
        if n: ch.append(f"{c(s['start'])} {n}")
    tags = ", ".join(x for x in (Y["tags"], Y["more_tags"].get(l)) if x); assert len(tags) <= 500, "YouTube allows 500 letters of tags"; assert len(Y["title"][l]) <= 100, "title too long"
    (D / f"final/youtube-{l}.txt").write_text(f"TITLE\n{Y['title'][l]}\n\nDESCRIPTION\n{Y['intro']}\n{'Narrated in Hindi. ' if l == 'hi' else ''}{Y['ask']}\n\n" + "\n".join(ch) + f"\n\nHow we ranked: {Y['ranked']}.\nWhere to watch can differ by country.\n\nAnime clips belong to their studios and publishers and are used here for review and commentary. Music is original. The narration is AI-generated.\n\n{Y['hashtags']}\n\nTAGS\n{tags}\n\nAD BREAKS\n{', '.join(c(s['start']) for s in S if s['sc'] in V.ADS)}\n")
    # thumbnail: one face on the right, few words on the left; a second language gets its own picture and a badge
    q = V.THUMB[l]; k = shot("", q["shot"]); f = D / f"work/chk/thumb-{l}.png"; f.parent.mkdir(parents=True, exist_ok=True); subprocess.run(["ffmpeg", "-v", "fatal", "-y", "-ss", f"{k['a'] + .3:.2f}", "-i", k["src"], "-frames:v", "1"] + (["-vf", "crop={2}:{3}:{0}:{1}".format(*k["crop"])] if k["crop"] else []) + [str(f)], check=True); im = Image.open(f).convert("RGB").resize((1280, 720), Image.LANCZOS)
    g = Image.new("L", (1280, 720)); d = ImageDraw.Draw(g); [d.line((x, 0, x, 720), fill=int(235 * max(0, 1 - x / 760) ** .8)) for x in range(1280)]; im.paste(Image.new("RGB", im.size, DARK), mask=g); d = ImageDraw.Draw(im); b = q.get("badge"); y = -76 if b else 0
    d.text((48, 96 + y), q["big"], font=A(200), fill="white", stroke_width=4, stroke_fill=DARK); d.text((50, 346 + y), q["small"], font=A(126 if b else 150), fill=(255, 208, 80), stroke_width=4, stroke_fill=DARK)
    if b: w = d.textlength(b, font=A(96)); d.rectangle((52, 520, 52 + w + 80, 644), fill=(230, 28, 38)); d.text((92, 582), b, font=A(96), fill="white", anchor="lm")
    im.save(D / f"final/thumbnail-{l}.png"); print(f"final/youtube-{l}.txt, final/thumbnail-{l}.png")
