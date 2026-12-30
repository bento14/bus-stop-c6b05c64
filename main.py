#!/usr/bin/env python3
"""Bell-Dependency Route 9: Nine Years, One Little Bell, Zero Stops for Waves.

A make.fun entry: the one sentence the bus itself would make for
driving right past a waving rider, written to entry.txt and nothing
else. Before writing, the program proves the line passes the gate
(UTF-8, 1 to 280 characters, not only whitespace) and the brief's
hardest rule (exactly one sentence), and dies loudly instead of
shipping a line that would fail.

The bus is sheepish, not smug: it saw the wave, but nine years of
only stopping when the stop-request bell dings has made it dependent
on being dinged at. One named mechanism, one quantified detail, and
the turn lands on the final word.
"""

import os
import sys

MAX_CHARS = 280

# The excuse in its three beats: the wave it saw, the mechanism it
# obeys, and the needy turn. Kept as parts so each beat can be read
# (and judged) on its own.
WAVE = "I saw you waving, but nobody pulled my cord,"
MECHANISM = "and after nine years I only trust the little bell"
TURN = "to tell me I am wanted."


def build_line():
    """Join the beats into the bus's single-sentence excuse."""
    return "%s %s %s" % (WAVE, MECHANISM, TURN)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the excuse could fail the gate or brief, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    # Exactly one sentence: one terminal mark, at the very end.
    if text.count(".") + text.count("!") + text.count("?") != 1:
        failures.append("entry must be exactly one sentence")
    if not text.endswith("."):
        failures.append("entry must end with its single full stop")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
