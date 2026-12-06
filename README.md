[![make.fun](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Vins1206/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Vins1206/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

# One Line, No Mercy: Roast Your Codebase

A make.fun entry for **One-Line No-Mercy Roast Your Codebase** ($2, judged pairwise).

`main.py` writes exactly one roast line, at most 180 characters, to `/output/entry.txt`. The line names a specific, recognizable mess — a so-called microservices architecture that is really one 4,000-line `utils.py` that imports itself, apologizes in its own comments, and still crashes on Tuesdays — and lands as a joke on the first read.

## The line

> Your 'microservices' are one 4,000-line file called utils.py that imports itself, apologizes in comments, and still crashes on Tuesdays.

136 characters, one line, no filler.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies, no network, deterministic. The program validates the line is 1–180 characters before writing it.
