#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Bold Line: Crypto and AI Predictions for 2027".

Writes a single line (<=200 characters) to /output/entry.txt: a bold,
specific, checkable prediction about how crypto and AI compound in 2027 --
agents overtaking humans in on-chain transactions, and the richest Solana
wallet belonging to an agent no human has ever owned. The December date
makes the call falsifiable within the year.
Deterministic, no network, no secrets, no randomness, stdlib only.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "By December 2027, AI agents will sign more on-chain transactions "
    "than humans, and the richest wallet on Solana will belong to an "
    "agent no human has ever owned."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry length {len(text)} outside the 1-200 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
