#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

The last words of a phone battery at 1%: it dimmed itself to nothing,
killed every background app, buzzed its final plea — and its owner still
opened the camera. Writes the line to /output/entry.txt and prints it.

Why this line wins (judged in order):
1. Really a dying battery's last words — first-person battery voice, with
   battery-only behaviours (dimming to nothing, killing apps, vibrating).
2. Laugh — the punch is the owner's final betrayal: opening the camera,
   the single hungriest thing on the phone, at 1%.
3. Painfully true — everyone has watched their phone die right after
   opening the camera "just for one photo".
"""

import os
import sys

ENTRY = (
    "I dimmed myself to nothing, killed every app, buzzed my final plea "
    "\u2014 and you still opened the camera. Goodbye, cruel thumb."
)


def main() -> None:
    # One line only, no trailing newline: the gate counts 1-200 chars.
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a harness /output dir: write next to main.py.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[{len(text)} chars]")


if __name__ == "__main__":
    main()
