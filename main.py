"""Friday deploy one-liner for the make.fun bounty (128 of 140 characters)."""

import os
from pathlib import Path

OPENING = "I deployed on Friday so the bug could have the whole weekend "
ENDING = "to find a wife, start a family, and name the first outage after me."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(OPENING + ENDING, encoding="utf-8")


if __name__ == "__main__":
    main()
