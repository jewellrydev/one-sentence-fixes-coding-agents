#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

Entry: a paste-ready CLAUDE.md instruction that closes the three loops
agents most often skip: verifying API calls against the real installed
library, running the test suite before declaring done, and stating what
could not be confirmed.
"""

import os

ENTRY = (
    "Before declaring done, grep the installed library for the exact name "
    "and signature of every API you called, run the repo's test suite, and "
    "list anything you could not verify, with the reason."
)

assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
