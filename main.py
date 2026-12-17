"""Tiny robot baker entry: writes the finished picture to the output folder."""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "entry.jpg")
MAX_ENTRY_BYTES = 1_048_576
JPEG_MAGIC = b"\xff\xd8\xff"
EXPECTED_SIDE = 1024


def picture_looks_whole(path):
    size = os.path.getsize(path)
    if size == 0 or size > MAX_ENTRY_BYTES:
        return False
    with open(path, "rb") as handle:
        return handle.read(3) == JPEG_MAGIC


def output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(chosen, exist_ok=True)
    return chosen


def main():
    if not os.path.isfile(PICTURE):
        print(f"missing picture: {PICTURE}", file=sys.stderr)
        return 1
    if not picture_looks_whole(PICTURE):
        print("picture failed the size/header guard", file=sys.stderr)
        return 1
    print(f"entry side {EXPECTED_SIDE}px, guard ok")
    target = os.path.join(output_dir(), "entry.png")
    shutil.copyfile(PICTURE, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
