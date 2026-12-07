#!/usr/bin/env python3
"""Best AI Video Formula for Animation — THE LAST FRAME FIRST.

The formula: write the ending shot before anything else, then plan
every earlier shot as a setup that pays off in that final frame.
"""

import os

ENTRY = (
    "THE LAST FRAME FIRST \u2014 write the ending shot before anything else. "
    "One sentence: what is the final image, and what does it make you feel? "
    "Every earlier shot is a setup that pays off in that frame. "
    "1) Pick three objects in the final image and give each one an origin shot. "
    "2) Move the camera only toward the payoff \u2014 never sideways for decoration. "
    "3) In each shot, one thing moves, and it points at the next shot. "
    "4) Cut on motion, land the sound on the cut, never after it. "
    "5) If a shot does not set up the ending, delete it. "
    "Animation planned backwards never wanders: every second earns the last "
    "frame, and the last frame earns the rewatch."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

# Deterministic output: the same entry text is written on every run.
