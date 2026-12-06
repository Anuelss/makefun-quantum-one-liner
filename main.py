"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one quantum-themed one-liner to /output/entry.txt
(the grader's sandbox path), falling back to ./entry.txt when /output
does not exist (local runs). Pure Python stdlib, deterministic: every
run writes byte-identical output.
"""

import os

LINE = (
    "My quantum computer is the worst coworker: it does every task at "
    "once, finishes none of them, and the second I check its work, it "
    "commits to the wrong one."
)


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read-back verification: the file must be exactly one line of
    # 1-280 characters (the competition gate), ending with a newline.
    with open(path, "r", encoding="utf-8", newline="") as f:
        content = f.read()
    assert content == LINE + "\n", "entry.txt content mismatch"
    assert 1 <= len(LINE) <= 280, "line outside 1-280 character gate"
    assert "\n" not in LINE, "line must be a single line"


if __name__ == "__main__":
    main()
