#!/usr/bin/env python3
"""Build video.mp4 for 'Astral Age Sprint: One Minute of Star Magic'.

Assembles the eight original stills in shots/shot-N.webp (each generated
for this entry: the hooded Traveller, 80s New Age space-magic) into a
60-second vertical 1080x1920 video with slow alternating zooms and 1-second
crossfades, plus an original synthesized ambient pad (layered sine drones
and filtered noise shimmer -- no borrowed music, no stock audio).

Requires ffmpeg/ffprobe on PATH. Run from this directory:
    python3 build_video.py
Writes video.mp4 next to this file.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
WIDTH, HEIGHT = 1080, 1920
SHOT_COUNT = 8
CLIP = 9.5        # seconds per shot (first seven; last is 7.5)
LAST = 7.5
FADE = 1.0        # crossfade seconds
TOTAL = 60.0      # xfade chain: offsets 8.5 + 7.5k, last clip 7.5s -> 60.0


def shot_filter(i, frames):
    """Slow Ken Burns zoom for shot i (0-based). Even shots zoom in, odd zoom out."""
    if i % 2 == 0:
        zoom = "1+0.10*n/{0}".format(frames - 1)
    else:
        zoom = "1.10-0.10*n/{0}".format(frames - 1)
    return (
        "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
        "scale=w='1080*({0})':h='1920*({0})':eval=frame,crop=1080:1920".format(zoom)
    )


def build():
    shots = [os.path.join(HERE, "shots", "shot-{0}.webp".format(n))
             for n in range(1, SHOT_COUNT + 1)]
    for path in shots:
        if not os.path.exists(path):
            sys.exit("missing still: " + path)

    cmd = ["ffmpeg", "-v", "error", "-y"]
    # Video inputs: one looped still per shot.
    for idx, path in enumerate(shots):
        dur = LAST if idx == SHOT_COUNT - 1 else CLIP
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", path]
    # Audio inputs: original synthesized pad + pink-noise shimmer.
    pad = (
        "0.10*sin(2*PI*55*t)*(0.8+0.2*sin(2*PI*0.07*t))"
        "+0.08*sin(2*PI*110*t)*(0.8+0.2*sin(2*PI*0.11*t+1))"
        "+0.06*sin(2*PI*164.81*t)*(0.8+0.2*sin(2*PI*0.05*t+2))"
        "+0.05*sin(2*PI*220*t)*(0.8+0.2*sin(2*PI*0.13*t+3))"
        "+0.04*sin(2*PI*330*t)*(0.8+0.2*sin(2*PI*0.09*t+4))"
    )
    cmd += ["-f", "lavfi", "-i", "aevalsrc={0}:s=48000:d={1}".format(pad, TOTAL)]
    cmd += ["-f", "lavfi", "-i", "anoisesrc=color=pink:d={0}:a=0.015".format(TOTAL)]

    audio_in = SHOT_COUNT  # first audio input index
    filters = []
    for idx in range(SHOT_COUNT):
        dur = LAST if idx == SHOT_COUNT - 1 else CLIP
        frames = int(dur * FPS)
        filters.append("[{0}:v]{1}[v{0}]".format(idx, shot_filter(idx, frames)))
    # Crossfade chain: offsets 8.5, 16, 23.5, 31, 38.5, 46, 53.5.
    cur = "v0"
    offset = CLIP - FADE
    for idx in range(1, SHOT_COUNT):
        nxt = "x{0}".format(idx)
        filters.append("[{0}][v{1}]xfade=transition=fade:duration={2}:offset={3}[{4}]"
                       .format(cur, idx, FADE, offset, nxt))
        cur = nxt
        offset += CLIP - 2 * FADE
    filters.append("[{0}]fade=t=in:st=0:d=1,fade=t=out:st=59:d=1,format=yuv420p[vout]"
                   .format(cur))
    filters.append("[{0}:a][{1}:a]amix=inputs=2:normalize=0,"
                   "lowpass=f=1200,volume='0.7+0.3*sin(2*PI*0.033*t)':eval=frame,"
                   "afade=t=in:st=0:d=3,afade=t=out:st=57:d=3[aout]"
                   .format(audio_in, audio_in + 1))
    cmd += ["-filter_complex", ";".join(filters)]
    cmd += ["-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-crf", "20", "-preset", "medium",
            "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
            "-t", str(TOTAL), "-movflags", "+faststart",
            os.path.join(HERE, "video.mp4")]
    print("running ffmpeg ({0} inputs, {1}s)...".format(SHOT_COUNT + 2, TOTAL))
    subprocess.run(cmd, check=True)
    print("wrote " + os.path.join(HERE, "video.mp4"))


if __name__ == "__main__":
    build()
