#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes a single excuse, spoken by a laptop dying at 1% battery, to entry.txt.
Python 3.13, standard library only, deterministic.
"""
import os

EXCUSE = "I've diverted my last 1% into powering the webcam so I can watch you panic in 148p."
MIN_CHARS = 1
MAX_CHARS = 200  # competition limit: entry.txt must be 1-200 characters

def main():
    if not (MIN_CHARS <= len(EXCUSE) <= MAX_CHARS):
        raise SystemExit(
            f"excuse is {len(EXCUSE)} characters, outside the {MIN_CHARS}-{MAX_CHARS} limit"
        )
    if "\n" in EXCUSE:
        raise SystemExit("excuse must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # Read back to prove the written file is exactly the excuse, one line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != EXCUSE + "\n":
        raise SystemExit("written entry.txt does not match the excuse")

if __name__ == "__main__":
    main()
