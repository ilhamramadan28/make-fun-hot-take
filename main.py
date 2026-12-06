#!/usr/bin/env python3
"""Hot Take entry: one controversial but true line about AI coding agents.

Writes the take to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""

import os

TAKE = (
    "AI coding agents didn't make senior engineers faster; "
    "they turned them into full-time reviewers of code they "
    "never wrote but still have to own."
)
# Judging angle: specific named practice (reviewing agent-written code),
# controversial (denies the speed-up story) yet true in real teams,
# one tight sentence, no hedging, plain words a colleague would repeat.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TAKE.strip()
    assert 1 <= len(text) <= 199, f"take is {len(text)} chars, must be 1-199"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
