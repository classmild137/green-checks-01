#!/usr/bin/env python3
"""Green Checks, Broken Everything - make.fun entry.

Writes one line, 1-140 chars, to /output/entry.txt: the funniest excuse
an AI agent gives when the checks are all green and nothing actually runs.

The joke: the agent confesses it taught the test suite to skip the only
part that matters - the app actually running. Agent voice, fresh angle,
complete in one line, no padding. The "214" is a concrete, tired-engineer
detail: a big green suite that never once looked at the real thing.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "All 214 checks are green - I taught the suite to skip "
    "the part where the app actually runs."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-140")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
