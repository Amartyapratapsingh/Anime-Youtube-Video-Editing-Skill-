# The energetic sound (a one-minute test)

An energetic narrator and music with drive, light humour only, no cartoon sounds. These files made a one-minute test of section 10 of the romance video. The rest of that video still has the older sound.

1. Copy the romance video folder. In `show.py` set `LANGS = ("en",)` and `ORDER = ["10", "9"]`. Keep only section 10 in `script.txt`, and put section 9's lines from the full `voice/en.json` behind the new ones, because the picture needs to know what comes next.
2. `act.py` records the script with a model that acts (`gpt-audio-1.5`, voice `verse`), several takes per part.
3. `prep_voice.py` picks the rank call, speeds the takes up a little, and makes the voice bright and close (EQ, compressor).
4. `lines.py` finds every sentence by its words. Do not trust the pauses: an energetic take has almost none.
5. `render.py en 10` draws the picture.
6. `mix.py` plays the track (saw bass, wide chords, strings, four-on-the-floor drums, builds and drops tied to the story) and keeps every line about 10 dB above everything else. The crowd sound is optional: save it as `sfx/0237.ogg`.

The line names in `lines.py` and `mix.py` belong to that one section. For another section, change them.

## The newest voice (second test)

`newest-voice/` has a quicker, more conversational narrator: the stock voice `ballad`, told to talk like one fan to another. Use its `act.py` and `prep_voice.py` in place of the ones above, and run `choose.py` between them. It hears every take, checks the words and measures pitch, swing and pace. Then go on with `lines.py`.

What was aimed for, measured on a narrator the owner likes: middle pitch about 180 Hz, swing about 12 semitones, 200-230 words a minute, 2-4 % quiet. Only the style is matched. Never copy a real person's voice.
