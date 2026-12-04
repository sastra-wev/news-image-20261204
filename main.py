"""Entry point for the news-image-20261204 make.fun entry.

The graded program is deliberately tiny: the repository ships a finished
newspaper front page as entry.png (drawn at build time by draw.py), and
this program copies those exact bytes to the grader's output path.

Python 3.13, standard library only, no network. The copy is a plain byte
copy, so the two grading runs produce identical output files.
"""

import os
import shutil
from pathlib import Path

OUTPUT_NAME = "entry.png"


def output_dir() -> Path:
    """Where the image belongs: $MAKEFUN_OUTPUT_DIR if set, else /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    source = Path(__file__).resolve().parent / OUTPUT_NAME
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target_dir / OUTPUT_NAME)


if __name__ == "__main__":
    main()
