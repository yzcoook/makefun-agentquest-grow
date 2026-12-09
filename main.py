#!/usr/bin/env python3
"""Entry for make.fun's One Sentence to Grow AgentQuest bounty.

Writes one sentence holding the best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.
"""

import os

SENTENCE = (
    "Put a visible progress bar for the next badge on every profile "
    "that fills with each daily check-in, so the next mint always feels "
    "one day away and skipping a day feels like losing ground."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
