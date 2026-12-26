# Picking the pictures

`prep.sh` cuts each trailer into single shots, throws away those with writing on them, that are nearly black or white, or shorter than .75 seconds, and makes numbered sheets (`work/shots/SHOW-p0.jpg`; two pictures per shot: near its start and near its end). Pick from the sheets by eye and write the numbers into `show.py`.

- `"22"` = shot 22 of this show. `"22+.5"` = start half a second into it. `"hero:22"` = from another show.
- Never use a shot twice in the countdown. `timeline.py` lists repeats.
- 4-8 shots per spoken line. Give each show a long `spare` list; Hindi lines are longer and take from it.

**The picture shows what is being said.** A name is said, that character is there. "She's blind" is not said over a street. If "Frieren!" is said, her face must be recognisable: a dark outline is not enough.

**The opening (`OPEN`)**: 7-9 of the best moments in the whole pile, 8-12 seconds together.
- Hold each long enough to enjoy: 1-2 seconds, never flashes. This is what the owner liked in the reference video (youtu.be/MBJOmoJnsQ0).
- Order: something quiet that breaks (a closed door, one sword cut), then bigger and bigger, the biggest just past the middle (`OPEN_BIG`), then a short fight.
- Movement that carries over a cut looks best: a leap to the right, then something flying in from the left.
- Look at the first and last picture of each shot at full size. No half-finished cuts, no letters.
- `OPEN_SFX` puts recorded sounds on exact moments (sword on metal, breaking wood). Find the moment in the picture first, then write the second. Files go in `sfx/`. Use only sounds you may use, such as CC0.

**Talking scenes.** The streaming channels post whole scenes of 1-3 minutes on YouTube. Some are in English with nothing written on them; those are the best. `talkfind.py` types every clip out and lists only the stretches with a clean picture. A scene must work without understanding the words: a hug, a shout, feeding somebody toast. Start it on a face, not on a title card, and stop before the picture jumps to something else. Channel logos and the copyright line are cut away with `LOGO`.

**The end grid (`GRID`)**: 3-4 calm shots with a clear face per show; they play very small.

**Channel logos** in a corner (a TV station, a streaming service): add the trailer to `LOGO` with the way the reader spells it and the part of the picture to keep. The shot is then cropped and enlarged a little instead of thrown away.

**The reader misses vertical, slanted and painted writing.** So `eyes.py` and your own eyes are not optional: open every sheet, and swap every shot that has writing.

**Titles** rise at the bottom left, numbers on the right (`STATS`). So choose shots with the face on the other side for those lines.

**Thumbnail:** one face, large, eyes to the viewer, on the right half. Two or three words on the left, never across the face. Look at it at the size of a phone list.
