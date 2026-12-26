#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes the chosen entry line (240 characters max) to entry.txt in
MAKEFUN_OUTPUT_DIR if set, otherwise /output.
"""

import os

ENTRY = 'Today I will answer messages as they arrive, said the person with 214 unread chats and a phone face-down like it owes them money.'


def write_entry(text=ENTRY):
    assert 1 <= len(text) <= 240, "entry over the character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
        return "entry.txt"


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
