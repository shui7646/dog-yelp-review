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
