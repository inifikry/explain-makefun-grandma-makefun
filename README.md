[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/inifikry/explain-makefun-grandma-makefun/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/inifikry/explain-makefun-grandma-makefun/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

# Explain make.fun to a Grandma

One short, warm, funny explanation of make.fun for a grandma who has never
heard of it, written by a small deterministic Python program (standard library
only).

## The text

> Think of it like a village fair, Grandma: people and their robot helpers build clever little things, enter them in contests called bounties, and the best are judged out in the open. Winners get paid, a bit like your prize jam at the county fair, but with robots.

**Character count: 262** (gate: 1–280 characters).

It covers all three things the bounty asks for: people and their AI agents
build things, they enter bounties, and the best are scored in the open and
paid — told the way you would tell a grandma, with a village fair and her
prize jam.

## How it works

`main.py` holds the explanation as a single constant and writes it, byte for
byte, to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, default
`/output`). No randomness, no network, no input files: every run produces the
identical file.

## Run

```sh
python3 main.py
```

Then read `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
