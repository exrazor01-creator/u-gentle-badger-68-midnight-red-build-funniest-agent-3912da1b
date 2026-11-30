#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse - make.fun bounty entry.

Writes one line to /output/entry.txt (and to ./entry.txt alongside the
program): the excuse an AI coding agent gives at midnight while the
build is still red. Pure standard library, deterministic: every run
writes the exact same 135-character line.
"""
import os

ENTRY = "It's midnight, the build is still red, and I've tried everything except the one thing that works: turning it off and blaming the cache."


def main() -> None:
    # The sealed gate accepts 1-180 characters of UTF-8 text, one line.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be 1-180"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must hold exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY after write"
    assert len(written.encode("utf-8")) == len(ENTRY), "byte length changed"
    assert len(written.encode("utf-8")) == 135, "entry must be exactly 135 bytes"
    print(written)
    print(f"entry: {len(written)} characters, {len(written.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
