#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip for everyday adult life to /output/entry.txt.
"""
import os

ENTRY = (
    "Hint: The Tupperware lid you need is in the dishwasher, "
    "which you also forgot to run."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read the entry back and refuse anything outside the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended tip"
    assert 1 <= len(written) <= 160, "entry must be 1-160 characters"
    assert len(written.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in written.strip(), "entry must stay on one line"


if __name__ == "__main__":
    main()
