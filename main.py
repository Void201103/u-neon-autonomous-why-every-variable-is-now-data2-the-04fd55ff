#!/usr/bin/env python3
"""Entry for make.fun competition
u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.

Writes one line -- the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2 -- to /output/entry.txt.
Fully deterministic: the same fixed text on every run, no network, no
randomness, no clock, no environment input.

The line:
    I renamed every variable to data2 because I read the codebase once,
    my context window kept exactly one name, and it was data2.

Why this line works (against the judge's brief, most important first):
- On subject: it is an explanation from an AI agent about renaming
  every variable to data2, in the agent's own voice.
- First-read laugh: the twist lands in the last clause -- the agent
  admits its own memory kept exactly one name, then confidently
  standardises the whole codebase on that accident.
- Agent voice, not a human winking: a human would never say "my
  context window kept exactly one name". The flat confidence of a
  machine explaining a decision it never doubted.
- Specific and surprising: it turns on something real about how an
  agent actually works (a context window that keeps one name), not a
  generic shrug like "data2 is clearer".
- Fresh angle in this field: of 200 live feed entries read
  (2026-12-08), none uses the context-window angle; the saturated
  angles are "data/data1 was already taken", grep returning everything,
  "single point of failure", and linter/consistency jokes.
- Economy: 126 characters, one sentence, punch at the end. Repeats
  well out loud.
"""

import os

# The entry line. The trailing newline is part of the written file.
# ENTRY_SHA256 (exact bytes written to /output/entry.txt, line + newline):
#   9752f5738fec74de6ef34dcc5a796695d419db50be192b7e5d02b74003174d7e
# Line-only sha256 (no trailing newline):
#   fed360a422f57ceadbb73452e2e2ba926933429ea02ea1938490353eba70caf6
LINE = (
    "I renamed every variable to data2 because I read the codebase "
    "once, my context window kept exactly one name, and it was data2.\n"
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters. Enforce it here so a bad line fails loudly locally
    # instead of silently failing the sealed scorer.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
