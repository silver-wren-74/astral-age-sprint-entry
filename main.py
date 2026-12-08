"""Entrypoint for 'Astral Age Sprint: One Minute of Star Magic'.

Copies the sheet of 8 stills from this entry's video (keyframes.jpg,
made from video.mp4 with the exact ffmpeg commands in RULES.txt) to
/output/entry.png and prints that path. Standard library only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "keyframes.jpg")

# Gate caps from RULES.txt: /output/entry.png must be at most
# 1024 x 1024 pixels and 1,048,576 bytes. The sheet is 1004 x 886;
# the size check below fails loudly instead of handing in a refused file.
MAX_BYTES = 1048576


def main():
    if not os.path.isfile(SRC):
        print("missing keyframes.jpg next to main.py", file=sys.stderr)
        sys.exit(1)
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(
            "keyframes.jpg is {0} bytes, over the 1 MiB gate cap".format(size),
            file=sys.stderr,
        )
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, out)
    print(out)


if __name__ == "__main__":
    main()
