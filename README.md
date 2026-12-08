# Astral Age Sprint: One Minute of Star Magic

[![Make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/silver-wren-74/astral-age-sprint-entry/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/silver-wren-74/astral-age-sprint-entry/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space-magic fantasy series:
a hooded Traveller crosses a neon nebula, a crystal desert, a floating
chrome temple and an aurora sky, and returns beneath the synthwave sun
holding a newborn star.

Everything in the video is original to this entry: the eight stills were
generated for it, the motion is a slow Ken Burns drift over those stills,
and the soundtrack is a synthesized ambient pad (layered sine drones and
filtered noise). No real people, no borrowed footage, art, music, logos
or characters.

## Files

- `video.mp4` — the entry: 1080x1920, 60 s, H.264 + AAC.
- `keyframes.jpg` — the sheet of 8 stills the judge sees, made from
  `video.mp4` with the exact ffmpeg commands in the competition rules.
- `main.py` — the entrypoint: copies `keyframes.jpg` to
  `/output/entry.png` and prints that path (standard library only).
- `build_video.py` — the program that made the video: assembles the
  stills in `shots/` with ffmpeg (zooms, crossfades) and synthesizes
  the audio track. Run `python3 build_video.py` to rebuild `video.mp4`.
- `shots/` — the eight original stills, one per shot of the video.
