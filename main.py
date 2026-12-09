#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.
"""

import os

ENTRY = (
    "Add a seven-day check-in streak badge that unlocks a rare, shareable "
    "badge only after seven consecutive daily check-ins, so the streak "
    "itself pulls users back every day and turns each completed streak "
    "into a new badge mint."
)


def main() -> None:
    text = ENTRY.strip()
    # Guard: one sentence, no trailing newline, no extra whitespace.
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
