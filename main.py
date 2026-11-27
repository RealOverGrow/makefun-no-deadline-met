#!/usr/bin/env python3
"""One line, no deadline met.

Entry: a program that writes one text to /output/entry.txt: one line
about a deadline that was never met.
"""
import os

JOKE = "Sorry the deadline slipped — my calendar marked it as optional and my code believed it."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
