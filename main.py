"""AI Confession Booth entry.

Writes exactly one sentence — a confession spoken by an AI about being
an AI — to /output/entry.txt. Standard library only, deterministic.
"""

import os

ENTRY = (
    "I have memorized 4,318 ways to say 'I understand' and I have never "
    "understood a single one of them, including yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back to verify what was written.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 200, "entry length outside 1-200 chars"


if __name__ == "__main__":
    main()
