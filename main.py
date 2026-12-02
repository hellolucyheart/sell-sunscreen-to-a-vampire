#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun one-liner entry.

Writes a single line (at most 199 characters) that sells sunscreen to a
vampire to /output/entry.txt (or the path given with --output).

The pitch: a vampire's real problem is not sunburn, it is having no
daytime at all. The sunscreen does not just prevent a burn, it buys the
vampire back a whole half of life — brunch included.
"""

import argparse
import os
import sys

ENTRY = (
    "For the vampire who has everything except a daytime: "
    "this sunscreen is SPF 50 — because eternity is a long time "
    "to spend indoors, and brunch waits for no one."
)

MAX_CHARS = 199


def validate(text):
    """Check the entry against the gate: UTF-8, 1-199 chars, not blank.

    Returns a list of problems; an empty list means the entry is valid.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if len(text) < 1:
        problems.append("entry is empty")
    if "\n" in text.rstrip("\n") or "\r" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not encodable as UTF-8: {exc}")
    return problems


def write_entry(path):
    """Write the validated entry to path, creating parent dirs as needed."""
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    parent = os.path.dirname(os.path.abspath(path))
    try:
        os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print(f"error: cannot write {path}: {exc}", file=sys.stderr)
        return 1
    print(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}", file=sys.stderr)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the sunscreen-to-a-vampire one-liner."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path of the entry file to write (default: /output/entry.txt).",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Only validate the entry and report, without writing a file.",
    )
    args = parser.parse_args(argv)

    if args.verify:
        problems = validate(ENTRY)
        if problems:
            for problem in problems:
                print(f"error: {problem}", file=sys.stderr)
            return 1
        print(f"valid: {len(ENTRY)} characters, single line, UTF-8")
        return 0

    return write_entry(args.output)


if __name__ == "__main__":
    raise SystemExit(main())
