"""One-line review of being human: shipped software, two stars.

Writes the entry line to /output/entry.txt (override with ENTRY_OUTPUT
for local testing). Deterministic: same bytes on every run.
"""

import os

LINE = (
    "Stunning graphics, no save points, and after 9,412 days my knees "
    "filed a bug report support called 'aging.' ★★☆☆☆"
)


MAX_CHARS = 180  # sealed gate: /output/entry.txt is 1-180 UTF-8 chars
MAX_WORDS = 25  # brief: single sentence, 25 words or fewer, star rating last


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    assert len(line.split()) <= MAX_WORDS, len(line.split())
    assert line.endswith("★★☆☆☆"), "review must close with its star rating"


def main() -> None:
    check(LINE)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
