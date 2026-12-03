#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes a single excuse, spoken by a laptop dying at 1% battery, to entry.txt.
Python 3.13, standard library only, deterministic.
"""
import os

EXCUSE = "I've diverted my last 1% into powering the webcam so I can watch you panic in 148p."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")

if __name__ == "__main__":
    main()
