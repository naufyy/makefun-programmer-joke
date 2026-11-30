#!/usr/bin/env python3
"""Write the entry: one line of programmer comedy, capped at 140 characters."""
import os

TEXT = "I told standup my ticket was 'almost done' \u2014 that was 14 standups ago, and the ticket has since been promoted to epic."
# One line, 118 chars, no trailing newline: the gate counts 1-140 chars
# and the judge reads the entry exactly as written.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
