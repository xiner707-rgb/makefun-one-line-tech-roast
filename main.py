#!/usr/bin/env python3
"""One-Line Tech Roast — a make.fun entry.

When run, writes a single roast line about tech/AI to ``entry.txt`` in the
output directory: the directory named by the MAKEFUN_OUTPUT_DIR environment
variable, or /output when it is not set (the harness mount point).
"""

import os
from pathlib import Path

LINE = (
    "The chatbot apologized so sincerely for being wrong that I almost "
    "didn't notice it was wrong again in the apology."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
