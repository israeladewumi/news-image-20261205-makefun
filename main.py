"""Entry program for the make.fun bounty news-image-20261205.

The repository holds the finished front page as entry.png, composed by
compose.py from the artwork in art/. This program copies that file to
the output directory. It uses only the Python standard library and
writes the same bytes on every run.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8\xff"
MAX_BYTES = 1048576
MAX_EDGE = 1024


def destination():
    """Return the output folder, honouring the local override variable."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def warn_if_over_limits(path):
    """Print a warning when the picture would fail the size gate."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes; the limit is {MAX_BYTES}", file=sys.stderr)
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] == PNG_SIGNATURE and header[12:16] == b"IHDR":
        width = int.from_bytes(header[16:20], "big")
        height = int.from_bytes(header[20:24], "big")
        if width > MAX_EDGE or height > MAX_EDGE:
            print(f"entry.png is {width}x{height}; the limit is 1024x1024", file=sys.stderr)
    elif header[:3] != JPEG_SIGNATURE:
        print("entry.png is neither PNG nor JPEG by its first bytes", file=sys.stderr)


def run():
    """Copy entry.png beside this file into the output folder."""
    folder = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(folder, "entry.png")
    target_dir = destination()
    os.makedirs(target_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(target_dir, "entry.png"))
    warn_if_over_limits(source)
    return 0


if __name__ == "__main__":
    sys.exit(run())
