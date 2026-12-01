#!/usr/bin/env python3
"""Write the one-line standup alibi to /output/entry.txt."""

import os

ENTRY = "A pigeon flew in through my window, stole my headset, and is now the scrum master."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
