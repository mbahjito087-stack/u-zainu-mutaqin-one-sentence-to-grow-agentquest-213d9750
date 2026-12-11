#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.
The idea: turn the daily check-in streak itself into a collectible
that only completes when the user comes back tomorrow.
"""

import os

ENTRY_PATH = "/output/entry.txt"

# The growth pitch: one sentence, kept short enough for the gate
# (1-240 characters) and clear on a single reading.
SENTENCE = (
    "Give every daily check-in a collectible streak shard that fuses "
    "into a rare 7-day streak badge after seven consecutive check-ins, "
    "so skipping a day breaks the fuse and returning tomorrow is what "
    "completes the badge."
)


def main() -> None:
    text = " ".join(SENTENCE.split())
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-240")
    # The gate wants exactly one sentence: a single terminal full stop.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} chars to {ENTRY_PATH}")


if __name__ == "__main__":
    main()
