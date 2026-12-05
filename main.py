#!/usr/bin/env python3
"""Write one line answering whether gold or Bitcoin is the better store of value a year from today, and why, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    'Gold: when Bitcoin shed a quarter of its value in a week and $3.8B of leverage blew up in a day, gold just sat there holding its bid — a store of value should store value, not need a recovery rally to prove it.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
