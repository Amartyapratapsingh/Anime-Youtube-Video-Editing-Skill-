# What we learned the hard way

**Feedback from the owner**
- "Everything in English only": Hindi letters on screen in the Hindi video were wrong. So were Hindi titles and thumbnails.
- Music was once only 1-2 dB under the voice on some lines. The average over the whole video looked fine and hid it. Measure line by line.
- Big words slamming in during the hook got in the way of the scenes. There is now one title, at the end of the hook.
- "Do not change any animation" means exactly that. When remaking a part, compare the untouched parts with the old version.

**Timing**
- 120 beats a minute, so half a second is one beat and .25 is the grid for every cut. Picture and music then fit without any extra work.
- The voice decides the length. Never stretch the voice to fit pictures.
- A section's sound and picture are made separately. If a line changes, both must be made again.

**Pictures**
- Trailers have 24 pictures a second. Start each shot .04 s after its cut and stop .06 s before the next, or one foreign picture flashes up.
- Count pictures from the start of the section, not per shot. Rounding each shot makes the sound drift.
- Reading writing three times a second finds nearly all titles; the shot is dropped if any lies within .18 s of it.
- Drawing: four sections at a time is right for a laptop. More fills the memory and is slower.

**Voice**
- Whisper spells names freely. So lines are matched by their consonants, which also works between Hindi and English letters.
- Whisper cannot place long pauses. Cut at real silence, using the typed words only to know which silence.

**Sound**
- Bring the voice to an even loudness per take, then set the music from the middle voice level, then check each line.
- Leave a hole of about .2 s in the music just before the biggest moment and before the first word. It hits harder than more volume.
- Cut a dent in the music between 900 and 3600 Hz while somebody speaks. The words get clear and the music does not seem quieter.
- Finish at -14 LUFS, peaks under -1 dB.

**Tools**
- macOS drops `DYLD_FALLBACK_LIBRARY_PATH` on the way into a script. `render.py` starts itself again with it.
- In `zsh`, `$S` with several words in it stays one word. The scripts use bash for this reason.
- A login wall on YouTube comes and goes. Download all trailers early.

**From the romance video (December 2026)**
- Two programs drawing the same section at the same time destroy the file. Check that nothing is running before starting `film.sh` again.
- Voice services may refuse several jobs at once; `record.py` keeps what is done, so just run it again.
- If a rank call always repeats itself, take the good one from an earlier video with the same voice.

**From the sound tests (December 2026)**
- "More engaging" did not mean more jokes. Stand-up lines and comedy sounds were called "too far". It meant energy, in the voice and in the music.
- A model that acts (`gpt-audio-1.5`) sounds livelier than plain text to speech with the same voice name. It talks slower, so speed it up by 10-17 %.
- Show a one-minute test before redoing a whole video.

**Law and honesty**
- Clips belong to their studios. Keep each short, talk over it, name the show, and say it is review and commentary. This lowers the risk of a claim; it does not remove it.
- The description says that the narration is AI-generated.
- If one of the shows is your own, say so.
