#!/usr/bin/env python3
"""One-line excuse: the AI runs late.

Writes the chosen entry line to /output/entry.txt.
Pure standard library, fully deterministic.
"""

ENTRY = "Sorry \u2014 my calendar synced with a meeting from 2027, so I spent the morning preparing for a boss I haven't met yet."


def main():
    assert len(ENTRY) <= 140, "entry exceeds the 140-character limit"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
