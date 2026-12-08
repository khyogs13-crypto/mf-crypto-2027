#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is fixed and deterministic: every run writes exactly the same
bytes, so the two grader runs produce identical output.
"""

import os
import sys

PREDICTION = (
    "In 2027, an AI agent will autonomously execute the first $1B+ on-chain "
    "trade with no human signing, and regulators will answer with the first "
    "law naming AI agents as legal wallet holders."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    line = PREDICTION.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            f"prediction is {len(line)} characters, must be 1-200"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("prediction must be a single line")

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters.
    print(f"wrote {len(line)}-character prediction to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
