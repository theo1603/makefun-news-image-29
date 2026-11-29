#!/usr/bin/env python3
"""Entry point for the 29 November 2026 world-news image.

Copies the front page this repository ships (entry.png, drawn by
draw_poster.py) to the output directory make.fun grades.

The program is deterministic: it copies the same shipped bytes every
time, so repeated runs write byte-identical output. Standard library
only, no network.
"""
import os
import shutil
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")
    print("wrote", out_dir / "entry.png")


if __name__ == "__main__":
    sys.exit(main())
