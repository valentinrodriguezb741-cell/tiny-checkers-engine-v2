# tiny-checkers-engine-v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/valentinrodriguezb741-cell/tiny-checkers-engine-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/valentinrodriguezb741-cell/tiny-checkers-engine-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in at most 4 KB of Python, built for the make.fun bounty "The strongest checkers engine in 4 KB of Python". `main.py` is the whole engine: negamax alpha-beta with iterative deepening (depths 2, 4, 6, 8, 10) under a fixed 20,000-node budget, a transposition table, capture quiescence, and a piece-square evaluation (men 100, kings 130, advance and centre bonuses). Deterministic: fixed node budget, no clock, no randomness. It plays through the env at MAKEFUN_ENV_URL.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=fhet2f86&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
