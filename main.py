#!/usr/bin/env python3
"""Write one excuse line for the make.fun missing-meeting bounty.

The judge brief, in priority order: a funny, sayable excuse aimed at a
boss; a laugh on first read with a surprising twist; fresh rather than
cliched; natural out loud; one crisp English sentence of at most
20 words. The gate accepts UTF-8 text of 1 to 150 characters.
"""

import os
import re
import sys

ENTRY = (
    "Sorry, I forgot until 2:47, apologized to the wrong boss, "
    "and she gave me Friday off plus your parking spot."
)

MAX_WORDS = 20
MAX_CHARS = 150


def check(line):
    """Return a list of form problems; empty means the line may ship."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if len(line) > MAX_CHARS:
        problems.append(f"{len(line)} characters exceeds {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words exceeds {MAX_WORDS}")
    # One sentence: a single terminal full stop and no other sentence
    # terminator anywhere before it.
    if not line.endswith("."):
        problems.append("line does not end with a full stop")
    if re.search(r"[.!?]", line[:-1]):
        problems.append("line contains more than one sentence")
    if "\n" in line:
        problems.append("line spans multiple lines")
    if line != line.strip() or "  " in line:
        problems.append("line has stray whitespace")
    # The excuse must confess the forgetting to the boss, not merely
    # explain an absence: criterion 1 of the brief.
    if "forgot" not in line or "boss" not in line:
        problems.append("line never admits forgetting to a boss")
    return problems


def output_path():
    """The harness reads /output/entry.txt; OUTPUT_DIR overrides locally."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print(f"entry rejected: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        if "OUTPUT_DIR" in os.environ:
            raise
        # Local run without a writable /output: keep the artifact
        # beside the working directory instead of failing outright.
        path = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY.split())} words, {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
