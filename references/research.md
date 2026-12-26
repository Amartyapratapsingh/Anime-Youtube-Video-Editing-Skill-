# Research and ranking

**Decide the topic exactly.** "New anime of 2026" was read as: first season only, no sequels, no remake of an older anime. Say the rule in the video; it is also a good hook ("every one starts at episode one").

**Never rank from memory.** Use sources that can be checked today:
- AniList: score and number of viewers (`anilist.py YEAR`, add `new` to leave out sequels). Read its "set aside" list by hand; some spin-offs are really new stories.
- MyAnimeList score
- one or two editor lists (CBR, Collider)
- fan votes (Anime Corner season votes)
- Reddit and X posts, to learn *why* people love a show. This is for the script, not for the ranking.

**Take the average place, not the average score.** `rank.py` gives each show its place in each source and averages the places. A show missing from a list gets the place after the last one. A source that has not judged a show yet (an autumn show whose vote is not out) is left out for that show, not counted as bad. Places stop at 15, so one odd source cannot sink a show.

**Look for the story in the numbers.** The best lines came from there: the highest-scored show was only number four; two shows on the list had the same writer; one show was in the top three of every ranking.

**Check for every show:** studio, number of episodes, where to watch, whether it is finished, writer. These go on screen, so each needs a source. Put the date of the numbers in the description.

**English dub.** Season line-up posts only say what is dubbed at the start; many dubs come weeks later. So search each show by name, and look for named English actors (Anime News Network, Crunchyroll news). No actors listed anywhere: write NO.

**Genre votes.** Anime Corner publishes "Best Romance", "Best Comedy" and so on for each season, with percentages.

**Trailers.** Take official ones from the studio, publisher or streaming channel, 3-6 per show: about 90 seconds of clean shots are needed for a 40-second section in two languages. Title-free openings ("creditless", "NCOP") are the best source: long, beautiful, no writing. `trailers.txt` holds `show-1=YouTubeID`.

If YouTube answers "Sign in to confirm you're not a bot", stop and tell the owner. Do not use their browser login or cookies unless they say yes. Trailers already on disk, or files they download themselves (put them in `trailers/` as `show-7.mp4`), work just as well.
