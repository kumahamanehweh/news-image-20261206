#!/usr/bin/env python3
"""Copy the pre-rendered front page to the grader output directory.

Stdlib only. The image is rendered at build time by draw.py; this
entrypoint only copies entry.png next to this file into
$MAKEFUN_OUTPUT_DIR/entry.png, resolving paths from its own directory.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        sys.stderr.write("entry.png missing next to main.py\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
