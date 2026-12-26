# The narrator

**Match a delivery with numbers, not with adjectives.** When the owner likes how somebody speaks, measure that voice and your own with `measure.py`, then change the direction until they are close. We copy the energy and never clone the person.

| | reference narrator | our first voice (calm) | now |
|---|---|---|---|
| middle pitch | 180 Hz | 144 Hz | 172 Hz |
| pitch swing (5-95 %) | 13.4 semitones | 11.2 | 12.4 |
| words a minute | 207 | slower | 205 |

What made the difference, in order:
1. another voice (`verse` in place of `cedar`),
2. a direction that says exactly what to do: "every sentence starts HIGH and excited and dives down hard on the last word",
3. shortening every pause to .17 seconds and playing 1.14 times faster (`pause`, `speed` in `show.py`),
4. recording five takes per section and keeping the liveliest (`pick.py`).

**One take per section**, not per line. Single lines sound chopped, and the voice changes between them. `record.py` cuts the take into lines at its pauses.

**The rank call is its own take** with a very short direction (`rank`). With the long direction the voice says "Number ten" two or three times. `pick.py` throws out calls that are too long; if none is good, raise the number in `TAKES`.

**Names.** Write how they sound in `_SAY` in `show.py`: "Atelier is at-ul-YAY". Every recording is typed back, and lines that do not match are printed as CHECK. A wrong spelling of a Japanese name there is normal; a missing word is not.

**Money.** Finished takes are kept under a name made from the text and the direction, so only changed sections are paid for again. Changing `how` by one letter records everything again.

**Another voice service** (for example a better Hindi voice): put `my_voice.py` in the skill folder or the video folder.
```python
def say(lang, text, how):
    if lang != "hi": return None          # None: use OpenAI
    return my_service(text)               # the sound file as bytes, any format ffmpeg reads
```
Also give that language a new `voice` name in `show.py` (any name). Finished takes are found by that name, so the old voice's takes would be used again.

The file is in `.gitignore`. Keep keys in the environment or a private file, never in the code, and never print them.

**The newest narrator (test, December 2026)** is in `examples/top10-romance-2026/energy-sound/newest-voice/`: `gpt-audio-1.5` with the voice `ballad`. Things learned: closing the gaps between sentences to 0.12 s does more for energy than raising the pitch; the accent changes from take to take, so record 8 or more and compare; the listening model is not reliable about accents.
