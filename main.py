#!/usr/bin/env python3
"""One Image: Rain Starts the Second the Laundry Goes Out.

The joke in one frame: the sun is still shining on the left, but one
smug storm cloud has parked itself exactly over the fresh clothesline
and let go of the first fat drops. The owner is frozen mid peg, one
hand still on the last clothespin, the other palm up catching a drop,
staring at the sky like it waited all morning for this.

The finished 1024 by 1024 picture ships in this repo as entry.png.
This program copies it to the output path using only the Python
standard library, so every run writes the same bytes.

Where the image goes: the first command-line argument wins, then the
OUTPUT_PATH environment variable, then /output/entry.png.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

DEFAULT_PATH = "/output/entry.png"
SIZE = 1024
MAX_BYTES = 1_048_576  # the gate refuses an image over 1 MiB


def resolve_output_path():
    args = sys.argv[1:]
    if args:
        return Path(args[0])
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return Path(from_env)
    return Path(DEFAULT_PATH)


def verify_png_dimensions(source):
    """Check the shipped file really is a SIZE x SIZE PNG."""
    data = source.read_bytes()[:33]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (SIZE, SIZE):
        raise SystemExit(f"entry.png is {width}x{height}, want {SIZE}x{SIZE}")
    size = source.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    verify_png_dimensions(source)
    target = resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
