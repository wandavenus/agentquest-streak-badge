#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence (1-240 chars) to /output/entry.txt.
"""
import os

SENTENCE = (
    "Give every daily check-in a streak badge that levels up after "
    "three consecutive check-ins and drops a level after a missed day, "
    "so each check-in visibly protects a badge you have already earned."
)

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
