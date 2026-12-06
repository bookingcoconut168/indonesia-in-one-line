#!/usr/bin/env python3
"""Indonesia in One Line — writes one promotional line to /output/entry.txt.

Design: one concrete dawn scene a reader can stand in (Mount Bromo's sea
of sand, the smoking crater, hot noodles from a roadside stall), ending on
an invitation, so a first-time reader feels the trip is close and worth it.
Python 3 stdlib only, deterministic: the same line on every run.
"""

import os

LINE = (
    "At dawn on Mount Bromo the fog lifts off a sea of sand, the crater "
    "smokes gold, and the air smells of sulphur and hot noodles from a "
    "roadside stall that taste like the "
    "mountain itself just woke up \u2014 book the ticket, the mountain is already awake."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
