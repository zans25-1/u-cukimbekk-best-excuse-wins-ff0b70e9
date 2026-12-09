#!/usr/bin/env python3
"""Best Excuse Wins — a program that writes one killer excuse.

The program writes exactly one line to /output/entry.txt: a single
sentence, specific and sayable out loud, offering the funniest excuse
for missing a deadline. The output is fully deterministic: the same
bytes on every run.

Why this line: "January-me" is a specific voice, not a generic
future self — everyone knows that version of themselves. The turn
("ghosted us both") is a surprise that lands on first reading, and
the joke needs no extra context: the excuse failed because the
person it was handed to is the same unreliable one making it.
"""

import os

# The line is built from two parts so each half earns its keep:
# SETUP names a concrete, relatable handoff ("January-me"),
# TURN lands the surprise — the handoff failed, and it failed us both.
SETUP = "I left the deadline with January-me, who swore he'd changed"
TURN = "and he ghosted us both."

LINE = f"{SETUP}, {TURN}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
