#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Prints the pitch line to stdout and writes it to /output/entry.txt.
Deterministic: no randomness, no network, stdlib only.
"""

import os

# The pitch keeps a straight face: the joke is a dryer with a debt to settle.
ENTRY = "LOSTSOCK: every token is backed by one sock your dryer actually ate, redeemable for its missing partner once the dryer confesses."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
