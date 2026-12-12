<<<<<<< HEAD
"""Dog's one-line Yelp review of living with you.

Reads entry.txt (one line, 1-199 characters), validates it, and writes
it to output/entry.txt. Stdlib only, no network.
"""

import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ENTRY = BASE / "entry.txt"
OUTPUT = BASE / "output" / "entry.txt"
MAX_CHARS = 199


def main() -> int:
    try:
        text = ENTRY.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("error: entry.txt not found", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry.txt is blank", file=sys.stderr)
        return 1
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if len(lines) != 1:
        print(f"error: entry.txt must contain exactly one non-blank line "
              f"(found {len(lines)})", file=sys.stderr)
        return 1
    line = lines[0].strip()
    count = len(line)
    if count > MAX_CHARS:
        print(f"error: entry is {count} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    print(f"OK: wrote {count} characters (limit {MAX_CHARS}) to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
=======
#!/usr/bin/env python3
"""Write the recommended entry to output/entry.txt.
This mirrors the make.fun pattern: a program writes the entry file.
Run from this folder:  python3 generate.py
"""
import os
ENTRY = open(os.path.join(os.path.dirname(__file__), "entry.txt"), encoding="utf-8").read()
out_dir = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote output/entry.txt ({len(ENTRY)} chars)")
>>>>>>> origin/main
