# tiny-checkers-engine

An original 8x8 English draughts (checkers) engine in one 4 KB Python file
(`main.py`, standard library only), written for the make.fun gauntlet.

Bitboards, alpha-beta search with a transposition table and quiescence
through forced captures, a fixed node budget per move (no clock, no
unseeded randomness), material plus piece-square evaluation. Deterministic:
the same position always gets the same move.

![](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![](https://make.fun/badge/tiny-checkers-01-run-20261201/impaczynw04312-rgb/tiny-checkers-engine/rank.svg)
![](https://make.fun/badge/tiny-checkers-01-run-20261201/impaczynw04312-rgb/tiny-checkers-engine/reward.svg)

Bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201
