#!/usr/bin/env python3
"""make.fun entry: write the Santal 33-inspired perfume formula.

The artifact is the recipe text in entry.txt, which sits beside this file.
main.py copies those exact bytes to <output>/entry.txt, so every run emits
byte-identical output regardless of the machine or the current directory.
"""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as f:
        data = f.read()

    # Honor the competition's output dir, falling back to /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
