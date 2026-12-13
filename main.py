"""Funniest One-Line Review of Being Human Wins.

A disappointed customer reviews the human experience in one sentence:
eleven thousand days of practice, and the basic plumbing still fails
in meetings. The line closes with its star rating, as briefed.
Deterministic by construction -- a constant, no clock, no randomness,
no input read, so two runs in the grader sandbox agree byte for byte.
"""

import os

LINE = (
    "After 11,203 days of practice, I still choke on my own saliva "
    "in meetings. \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # The printed line still stands if the output dir is unwritable.
        pass


if __name__ == "__main__":
    main()
