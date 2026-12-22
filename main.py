"""The Christmas tree's one complaint, Christmas morning.

The tree has stood in the corner since the start of December, holding
ornaments, lights and a star, watered exactly once. Now, at 6 a.m. on
Christmas morning, it gets its one sentence.

Writes the line to /output/entry.txt. The gate accepts UTF-8 text of
1 to 200 characters, so the line is checked against that cap before
it is written; a line that broke the cap would fail loudly here
rather than silently at grading.
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "You watered me once, on December 3rd, then told your guests "
    "I was 'holding up beautifully.' I'm a tree, not your marriage."
)


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line:
        raise ValueError("entry must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    line.encode("utf-8")  # must be writable as UTF-8
    return line


def main() -> int:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
