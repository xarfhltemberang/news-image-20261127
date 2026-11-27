#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output path.

Standard library only. No network. Deterministic: both runs write the
same bytes, because the source file is fixed in this repository.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(
        os.environ.get("OUTPUT_PATH")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    # The output directory is created if missing; the copy is a plain
    # byte-for-byte copy, so repeated runs are identical by construction.
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
