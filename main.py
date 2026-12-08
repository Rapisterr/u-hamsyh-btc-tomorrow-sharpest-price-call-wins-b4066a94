#!/usr/bin/env python3
"""BTC Tomorrow entry: print the call stored in entry.txt.

The call lives in entry.txt next to this file. This program only reads
that file (via this file's own location, never the working directory)
and prints its exact contents. It writes nothing anywhere.
"""

import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    text = ENTRY.read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit("entry.txt is empty")
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
