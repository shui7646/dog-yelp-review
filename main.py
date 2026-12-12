"""Dog's one-line Yelp review of living with you.

Reads entry.txt (one line, 1-199 characters), validates it, and writes
it to output/entry.txt. Stdlib only, no network.
"""

import os
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ENTRY = BASE / "entry.txt"
# The grader runs the repo read-only at /bot and gives a writable
# output dir in MAKEFUN_OUTPUT_DIR; write there when present.
OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", BASE / "output")) / "entry.txt"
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
    os.chmod(OUTPUT, 0o644)
    print(f"OK: wrote {count} characters (limit {MAX_CHARS}) to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
