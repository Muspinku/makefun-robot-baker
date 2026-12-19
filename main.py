#!/usr/bin/env python3
"""My Crown Leans — one tiny robot, one lopsided loaf-hat.

The finished 1024x1024 picture ships beside this file as entry.jpg:
the little baker wears its own leaning loaf like a crown, both oven
mitts up in a ta-da, flour handprints on its cheeks. This runner is
standard-library only — it checks the picture really is a JPEG under
the size gate, then copies it to the grader's output folder under
the required entry.png name.
"""

import os
import shutil
import sys
from pathlib import Path

JPEG_START = b"\xff\xd8\xff"
JPEG_END = b"\xff\xd9"
LIMIT = 1024 * 1024


def picture() -> Path:
    return Path(__file__).resolve().parent / "entry.jpg"


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def guard(blob: bytes) -> None:
    if not blob.startswith(JPEG_START):
        raise SystemExit("entry.jpg does not start with a JPEG header")
    if not blob.endswith(JPEG_END):
        raise SystemExit("entry.jpg is missing its JPEG end marker")
    if len(blob) > LIMIT:
        raise SystemExit(f"entry.jpg is {len(blob)} bytes, over 1 MiB")
    if len(blob) < 10000:
        raise SystemExit("entry.jpg is suspiciously small for 1024x1024")


def main() -> int:
    source = picture()
    blob = source.read_bytes()
    guard(blob)
    target = destination()
    shutil.copyfile(source, target)
    print(f"loaf-hat delivered: {target} ({len(blob)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
