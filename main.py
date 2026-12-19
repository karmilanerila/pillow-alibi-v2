#!/usr/bin/env python3
"""Pillow alibi entry: emit the pillow's one-line defense of the late morning.

The pillow's logic is a grudge only it could hold: it absorbed the owner's
tears at night, then watched the owner set an alarm as if they were
strangers. Keeping the owner in bed is its revenge, and its closing demand
turns the delay into a relationship ultimatum.
"""

import os

# 116 characters: inside the 160 cap with no padding and no second joke.
DEFENSE = (
    "Last night you cried into me; this morning you set an alarm like "
    "we'd never met. So I kept you. Pick a relationship."
)


def write_entry() -> None:
    # Gate from the bounty rules: UTF-8 text, 1-160 characters, one line.
    if not 1 <= len(DEFENSE) <= 160 or "\n" in DEFENSE or not DEFENSE.strip():
        raise ValueError("entry line outside the 1-160 character gate")
    folder = "/output" if os.path.isdir("/output") else os.getcwd()
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(DEFENSE + "\n")


if __name__ == "__main__":
    write_entry()
