# Anime-Youtube-Video-Editing-Skill-

A skill for [Claude Code](https://claude.com/claude-code) that makes a finished "Top 10 anime" YouTube video from a topic, in English and Hindi.

You get:
- a 1080p, 60 fps video that opens on the best scenes, then counts down from 10 to 1
- energetic narration, original music and subtitles
- a thumbnail for each language
- title, description with chapters, tags and ad breaks

## Install

You need a Mac, [Homebrew](https://brew.sh), and an OpenAI API key for the voices.

```bash
brew install ffmpeg yt-dlp uv fribidi
xcode-select --install
git clone https://github.com/Amartyapratapsingh/Anime-Youtube-Video-Editing-Skill-.git ~/.claude/skills/anime-top10-video
~/.claude/skills/anime-top10-video/setup.sh
```

`setup.sh` downloads about 900 MB of free orchestra recordings, once. Put `export OPENAI_API_KEY=...` in your `~/.zshrc`.

## Use

In Claude Code, ask for the video:

> Make a top 10 video about the best new anime of 2026, in English and Hindi.

## What is inside

| | |
|---|---|
| [SKILL.md](SKILL.md) | the steps Claude follows and the rules for the video |
| [references/](references) | research, script, picking shots, voice, lessons learned |
| [engine/](engine) | the code: cuts trailers into clean shots, records voices, draws the video, plays the music |
| [examples/top10-new-2026/](examples/top10-new-2026) | ranking, script and shot list of a finished video |

## Good to know

- There are no anime clips, voices or keys in this repository. Trailers are downloaded when you make a video and belong to their studios. YouTube may put a copyright claim on a video that uses them.
- The music is played by [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE), which is public domain (CC0). The fonts, Anton and Barlow Condensed, come from Google Fonts under the Open Font License.
