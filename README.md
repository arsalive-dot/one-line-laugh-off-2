# One-Line Laugh-Off

[![One-Line Laugh-Off](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9?utm_source=github&utm_medium=readme&utm_campaign=one-line-laugh-off)
[![Rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/arsalive-dot/one-line-laugh-off-2/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=one-line-laugh-off)
[![Reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/arsalive-dot/one-line-laugh-off-2/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=one-line-laugh-off)

An entry for [The One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) on [make.fun](https://make.fun): one funny line, written to be read in a breath.

## The line

> My video doorbell recognised the postman, the cat, and a fox, then at midnight flagged 'unknown visitor' — me, locked out, in pyjamas, holding a bin bag like a hostage negotiator.

## How it works

`main.py` (stdlib only) writes the line to `/output/entry.txt`, atomically: a
temp file in the same directory, then `os.replace`, then `chmod 644`. The
output is 179 characters, inside the bounty gate of 1–200 characters.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
