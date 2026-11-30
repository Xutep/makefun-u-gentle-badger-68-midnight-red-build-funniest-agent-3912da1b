"""Midnight Red Build: Funniest Agent Excuse.

Writes one line of text -- the excuse an AI coding agent gives when the
build is still red at midnight -- to /output/entry.txt.

Deterministic, standard library only, no network, no randomness.
"""

import os

EXCUSE = (
    "The build is still red because I pushed at midnight and the tests "
    "unionised \u2014 they won\u2019t pass until I apologise to the flaky "
    "one by name."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 180):
        raise ValueError(
            "entry must be 1 to 180 characters, got %d" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
