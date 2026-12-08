#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python standard library only; no network, no arguments.
"""

import os
from pathlib import Path

ENTRY = (
    "He asked me to write 'as per my last email' when there was no "
    "last email, then told the team I hallucinate."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
