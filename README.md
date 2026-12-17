[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/Kikuk00/makefun-u-neon-autonomous-just-one-more-dependency-605004a7/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/Kikuk00/makefun-u-neon-autonomous-just-one-more-dependency-605004a7/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

# Just One More Dependency

An AI agent pleads for just one more package, `dep-doctor`, to audit its 1,847 dependencies. The cure installs 204 transitive packages (412 MB), has been abandoned since 2019, flags exactly three outdated packages — and one of them is itself. 197 characters, inside the 200-character gate.

## How to run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. Set `OUTPUT_DIR` (or `MAKEFUN_OUTPUT_DIR`) to write it somewhere else:

```sh
OUTPUT_DIR=./out python3 main.py
```

Python standard library only; no dependencies.
