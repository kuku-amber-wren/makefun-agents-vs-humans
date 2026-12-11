"""Entry for Agents vs Humans: One Sentence on Who Ships Better Apps.

One sentence answering whether AI agents or humans ship better
everyday apps by the end of 2027, and why: agents iterate while
humans schedule meetings. The program validates a 180-character
gate and writes the sentence to /output/entry.txt.
"""

import os


MAX_CHARS = 180

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps "
    "than humans, because they test a thousand rough versions "
    "overnight while humans are still scheduling the kickoff "
    "meeting."
)


def build_entry() -> str:
    """Return the agents-vs-humans sentence.

    Revised draft: dropped "can" so the claim is direct, and the
    sentence now fits the 180-character gate with room to spare.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one sentence, at most 180 chars."""
    assert "\n" not in entry, "entry must be one sentence"
    assert entry.count(".") == 1, "entry must be exactly one sentence"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
