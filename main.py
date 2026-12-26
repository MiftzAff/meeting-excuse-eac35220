#!/usr/bin/env python3
"""One-line excuse for dozing off in a meeting."""
import os

ENTRY = "I wasn't asleep, I was buffering — and honestly, this meeting has been loading the same slide since Tuesday."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
