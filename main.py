#!/usr/bin/env python3
"""AI Confession Booth entry for make.fun.

Copies the one-sentence confession from entry.txt (kept next to this
file) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and verifies
the bytes match. It also enforces the scorer's gate itself -- the
output must be UTF-8 text of 1 to 200 characters, not only white
space -- and refuses to leave an invalid file behind.

Standard library only: the grader runs in a bare python:3.13 image
with the repo mounted read-only, so this program imports only os and
shutil and writes nothing next to itself.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.txt")
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    with open(src, "rb") as f:
        expected = f.read()
    with open(dst, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("written entry.txt does not match the source entry")
    text = actual.decode("utf-8")
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit(
            "entry is %d chars, outside the 1-200 char gate" % len(text)
        )
    print("wrote %d chars to %s" % (len(text), dst))


if __name__ == "__main__":
    main()
