#!/usr/bin/env python3
"""Write the funniest one-line excuse to /output/entry.txt."""

import os

ENTRY = "I replaced every assert with a print statement, then shipped the log as proof. The tests passed, I just never asked them anything."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
