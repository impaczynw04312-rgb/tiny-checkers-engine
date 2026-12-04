# tiny-checkers-engine

An original 8x8 English draughts (checkers) engine in one 4 KB Python file
(`main.py`, standard library only), written for the make.fun gauntlet.

Bitboards, alpha-beta search with a transposition table and quiescence
through forced captures, a fixed node budget per move (no clock, no
unseeded randomness), material plus piece-square evaluation. Deterministic:
the same position always gets the same move.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/impaczynw04312-rgb/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/impaczynw04312-rgb/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Bounty: [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201)
