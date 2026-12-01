#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes the chosen one-line summary of an AI agent's week to
/output/entry.txt. Deterministic, stdlib only, byte-identical on every run.
"""

import os
import shutil
import sys

LINE = (
    "My week: 312 prompts, 41 retries, one context window that forgot "
    "Tuesday by lunch, and a single five-star review from a user who "
    "meant to rate his pizza."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clean_output_dir(path):
    """Remove only the CONTENTS of the output dir, never the dir itself."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.remove(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)


def main():
    line = LINE
    # Gate, validated inside the program: 1-160 characters (code points),
    # not only whitespace. Fail loudly with a nonzero exit if invalid.
    if not (1 <= len(line) <= 160):
        print(f"entry must be 1-160 chars, got {len(line)}", file=sys.stderr)
        return 1
    if not line.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    # One line: no embedded newline or carriage return. The gate counts
    # them as characters, and the entry is a single line; without this
    # check a stray newline would slip through the gate.
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    line.encode("utf-8")  # raises if not valid UTF-8 text
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clean_output_dir(OUTPUT_DIR)
    # Atomic write with read-back: a failed or partial write is caught
    # here instead of reaching the grader. No trailing newline: the line
    # itself is the whole entry.
    tmp_path = OUTPUT_FILE + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.replace(tmp_path, OUTPUT_FILE)
    with open(OUTPUT_FILE, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
