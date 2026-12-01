# tiny-checkers-01 — strongest checkers engine in 4 KB of Python

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cashonly1nly/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cashonly1nly/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts (OpenSpiel dialect) engine in a single 4,096-byte `main.py`:
bitboards, compulsory multi-jump move generation, alpha-beta search with a
transposition table, killers and history ordering, iterative deepening on a
fixed node budget, and a material + piece-square evaluation. No randomness,
no wall clock, stdlib only.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```

The engine polls `GET /game`, answers with `POST /move`, and exits when the
trial is done. See the [bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
for the competition rules.
