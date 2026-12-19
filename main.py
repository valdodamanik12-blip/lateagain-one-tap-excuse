#!/usr/bin/env python3
"""Write the one-line entry: a funny late-to-work excuse pitched as an app.

The line is built to satisfy both readings of the brief at once:
it is a single funny excuse for being late (at most 160 characters),
and it opens like a store listing -- what the app does, the concrete
tap/pick/copy/send flow, a sample excuse, and a download invitation.
"""

import os

# Candidate excuses considered while writing this entry (all one line):
# - "Sorry, my GPS rerouted me through my childhood and traffic was emotional."
# - "Sorry, my alarm and I are in couples therapy; it needed space."
# - "My bus took the scenic route through Monday."
# - "My cat hid my keys, then judged me for looking."
# The alarm-divorce line won: instantly visual, blames no one real,
# and the snooze-button detail gives it a second beat.

ENTRY = (
    "LateAgain crafts a funny, boss-ready late excuse in one tap "
    "\u2014 pick a tone, copy, send: "
    "'My alarm filed for divorce and kept the snooze button.' Download free!"
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
