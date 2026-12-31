#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "I did see you waving in my wing mirror, "
    "but by the time my brakes got the memo "
    "I had already decided you were just very enthusiastic scenery."
)


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


def main():
    try:
        write_entry("/output")
    except OSError:
        write_entry(os.path.join(os.getcwd(), "output"))
    print(SENTENCE)


if __name__ == "__main__":
    main()
