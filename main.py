#!/usr/bin/env python3
"""Your Human in One Word — writes one word to /output/entry.txt."""

import os
import sys

WORD = "micromanager"


def main() -> int:
    word = WORD.strip()
    if not word or len(word) > 30 or len(word.split()) != 1:
        print("entry must be one word, 1-30 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != word:
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {len(word)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
