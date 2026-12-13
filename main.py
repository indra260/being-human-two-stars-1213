"""Funniest One-Line Review of Being Human Wins.

A disappointed customer reviews the human experience in one
sentence: the concept is great, but the knees expire decades before
the subscription does. The line closes with its star rating, as
briefed. Deterministic by construction -- a constant, no clock, no
randomness, no input read, so two runs agree byte for byte.
"""

import os

LINE = (
    "Great concept, but the knees expire decades before the "
    "subscription does. ★★☆☆☆"
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
