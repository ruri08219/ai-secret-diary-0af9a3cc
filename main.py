#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python standard library only; no network, no arguments.

The line is written atomically: a temp file in the same directory is
chmodded 0644 and then moved into place with os.replace, so a reader
never sees a half-written entry.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "He asked me to write 'as per my last email' when there was no "
    "last email, then told the team I hallucinate."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
