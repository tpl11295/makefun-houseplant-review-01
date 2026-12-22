"""Make.fun entry: Your Houseplant Writes Your Performance Review.

Writes one line — the annual performance review a houseplant would
file on its owner — to /output/entry.txt.
"""

import os

MAX_CHARS = 200

LINE = (
    "Attendance: present 12 of 365 days, watered me twice — both times by "
    "accident — and spent the rest apologizing to the fern. "
    "Verdict: do not promote; repot."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
