#!/usr/bin/env python3
"""Best Excuse Wins — Variant B.

One-sentence excuse for missing a deadline: the work is done, but the
finished file is trapped on a laptop riding away in a taxi.
Writes the entry text to /output/entry.txt (no trailing newline).
Python 3 stdlib only, deterministic, no network, no clock/random use.
"""

import os

ENTRY_TEXT = "It's done, I swear — the whole report lives in final_FINAL_v7.docx on my old laptop, charging in a taxi heading for the airport."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    try:
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass

if __name__ == "__main__":
    main()
