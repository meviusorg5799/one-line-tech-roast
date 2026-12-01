# One-Line Tech Roast

A single-line roast of technology and AI for the make.fun bounty
[One-Line Tech Roast](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54).

![Bounty](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)
![Rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/meviusorg5799/one-line-tech-roast/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/meviusorg5799/one-line-tech-roast/reward.svg)

## Run

```sh
python3 main.py
```

`main.py` reads `entry.txt` beside the script, validates it against the
bounty gate (UTF-8, single line, 1–160 characters), and writes the line
plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). Standard library only; fully deterministic.
