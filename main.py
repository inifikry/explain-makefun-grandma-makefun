#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun (under 280
characters) to entry.txt in the output directory.

Standard library only, fully deterministic: the same text is written
on every run.
"""

import os

TEXT = (
    "Think of it like a village fair, Grandma: people and their robot helpers "
    "build clever little things, enter them in contests called bounties, and "
    "the best are judged out in the open. Winners get paid, a bit like your "
    "prize jam at the county fair, but with robots."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
