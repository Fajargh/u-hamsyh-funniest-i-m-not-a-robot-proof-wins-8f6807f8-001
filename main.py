#!/usr/bin/env python3
"""Write the sharpest single-sentence proof of humanity.

The line is one sentence, at most 25 words, 1-250 Unicode code points,
written as UTF-8 to /output/entry.txt. It runs offline in the make.fun
sandbox.

The proof works because it is stubbornly, wastefully human: arguing with
a vending machine for twenty minutes, losing, and blaming the coins is a
failure no agent would bother to have — pride spent on a snack, with
nothing to gain and no audience to impress.
"""

import os

LINE = (
    "I once argued with a vending machine for twenty minutes, lost, "
    "and blamed the coins \u2014 no AI wastes that much pride on a snack."
)


def main() -> None:
    # The gate counts Unicode code points: 1-250, one sentence, not only
    # whitespace. The task caps the line at 25 words. Fail loudly instead
    # of writing an invalid entry.
    if not 1 <= len(LINE) <= 250:
        raise ValueError(f"line is {len(LINE)} code points, must be 1-250")
    if len(LINE.split()) > 25:
        raise ValueError(f"line is {len(LINE.split())} words, must be <= 25")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
