---
name: anime-top10-video
description: Makes a finished YouTube "Top 10 anime" countdown video from a topic, in English and Hindi - research and ranking, official trailers cut into clean shots without writing, energetic narration, a cold open of the best scenes, big number animations, own orchestra music, subtitles, thumbnails, title, description, chapters, tags and ad breaks. Use for "top 10 anime", "best new anime of 2026", "anime ranking / countdown / list video", or to change a video made this way.
---

# Anime Top 10 video

One command-line engine draws the whole video: 1080p, 60 pictures a second, music cut to the same beat as the pictures. For a new video you write two files, `show.py` (ranking, shots, colours, YouTube text) and `script.txt` (the words). You do not touch the engine.

`examples/top10-romance-2026/` is the newest finished video (12:05 English, 13:56 Hindi), with talking scenes, dub badges and a soft opening. `examples/top10-new-2026/` is the one before it (9:05 and 11:28), with an action opening. `start.sh` copies the romance one, or the one you name, into every new folder as the pattern to overwrite. **Replace every line of it**; anything left over ends up in the new video.

## What the video must be
These come from the channel owner's feedback. Do not re-decide them.

1. **Start with 8-12 seconds of the best animated scenes of these anime.** Whole moments of 1-2 seconds each, with sound. No talking, no writing. Then the narrator starts, still over whole scenes.
2. **The narrator is very energetic**, like a hyped anime YouTuber: about 205 words a minute, pitch jumping up and down, almost no gaps. Humour stays light and in the words. The narrator never laughs, and there are no cartoon sounds (record scratches, drum jokes, crickets): the owner rejected both. A stronger sound, tested on one minute, is in `examples/top10-romance-2026/energy-sound/`.
3. **The number animation stays as it is** (`Number`, `title`, `wipe` in `render.py`): the anime plays inside the big number, then we fly through it.
4. **No writing from the trailers.** Every shot with a title, date, subtitle or logo on it is out.
5. **All writing is in English, in every language version**: screen, title, description, tags, thumbnail. Only the voice is Hindi. The Hindi version gets its own thumbnail with a HINDI badge.
6. **At least 8 minutes**, so YouTube allows ads in the middle.
7. **Voice at least 11 dB over music and effects, on every single line.** `sound.py` measures and enforces this.
8. **A bonus at the end** for the channel's own anime. Show it as it is: no new effects on it.
9. **Two talking scenes per show** (4-8 seconds each): one after the title, one in the middle. The narrator and the music stop, the characters speak, no subtitles are added. Set them in `SCENES`.
10. **The name card shows genre, where to watch, and ENGLISH DUB: YES or NO** (`RANK`, `DUB`).
11. Never show the ending. Official clips sometimes do: read the clip's title and look at it first.
12. Facts are checked against live sources on the day. State in the description how the ranking was made.

## Once per computer
`./setup.sh` (a Mac with ffmpeg, yt-dlp, uv, fribidi and Xcode command line tools). It needs about 900 MB for the free orchestra recordings. Voices need `OPENAI_API_KEY` in the environment.

## Steps
Work in the new folder. Run Python files with `./py`.

| # | Do | Command | Look at |
|---|---|---|---|
| 1 | New folder | `SKILL/start.sh FOLDER [EXAMPLE]` | |
| 2 | Find and rank | `./py anilist.py 2026 [new]`, web search, then fill in and run `./py rank.py` | [references/research.md](references/research.md) |
| 3 | Trailers | write `trailers.txt`, `./prep.sh` | picture sheets `work/shots/SHOW-p*.jpg` |
| 4 | Words | write `script.txt` | [references/script.md](references/script.md) |
| 4b | Talking scenes | `./py talkfind.py CLIP...`, fill in `SCENES`, `./py scsheet.py` | `work/chk/scenes-*.jpg` |
| 5 | Voices | `./py pick.py en`, then `./py record.py en hi` | lines marked CHECK |
| 6 | Pick shots | fill in `show.py`, then `./py timeline.py`, `./py overlap.py` | [references/pictures.md](references/pictures.md) |
| 7 | Check every shot by eye | `./py eyes.py` | `work/chk/eyes-*.jpg` |
| 8 | Draw | `./film.sh en`, then `./film.sh hi` (run in the background) | |
| 9 | Sound | `./py sound.py en hi` | smallest gap must be 11 or more |
| 10 | Join | `./join.sh en`, `./join.sh hi` | |
| 11 | YouTube text, thumbnails | `./py publish.py` | `final/` |
| 12 | Check | `./check.sh en`, `./py hear.py en`, `./py eyes.py en`, the same for `hi` | see below |

The order matters: the voice sets the length of everything, so record before you pick shots. If a voice line changes later, draw its section again (`join.sh` refuses when a section no longer fits) and make the sound again.

**Fast test:** `./film.sh en 10` draws one section. Do this and look at it before drawing all of them.

## Before you say it is done
Never trust "the command finished". Check the finished file:
- `check.sh` lists writing on screen that is not ours, frozen or black stretches, and loudness (want -14 LUFS). Misread letters of our own titles are normal; look at anything else.
- `hear.py` types the finished sound back. English sections should score .95 or more; Hindi scores lower (.78-.97) because English words come back in Hindi letters. Read the ones marked LISTEN.
- Open `work/chk/LANG-start.jpg` and `LANG-words.jpg` and look at them. Then read `final/youtube-*.txt` once.

You cannot judge a voice by ear. Say so, and ask the owner to listen to the first minute.

## Hand over
In the chat: both videos, both thumbnails, title, description with chapters, tags and ad breaks for each language. Say plainly that real anime clips can get a copyright claim. Keep the previous version when you remake a video (copy it to `old/` first).

## More
- [references/voice.md](references/voice.md): how the narrator was matched to a reference, picking takes, using another voice service
- [references/lessons.md](references/lessons.md): what went wrong before and how it was solved. Read it before changing the engine
