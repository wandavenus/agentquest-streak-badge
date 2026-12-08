#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence (1-240 chars) to /output/entry.txt.
"""
import os

SENTENCE = (
    "Give every daily check-in one invite that mints a Duo badge for "
    "you and for the friend who mints their first AgentQuest badge "
    "through it, so each check-in recruits a new holder and every new "
    "mint starts a fresh streak."
)

def main():
    # The scorer only accepts one non-blank sentence of 1-240 chars,
    # so refuse to write anything that would score 0 instead of
    # silently submitting an invalid entry.
    text = SENTENCE.strip()
    if not text or len(text) > 240 or text.count(".") != 1:
        raise SystemExit(
            f"invalid entry: {len(text)} chars, {text.count('.')} periods"
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
