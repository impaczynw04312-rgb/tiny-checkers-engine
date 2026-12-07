# tiny-checkers-engine

An original 8x8 English draughts (checkers) engine in one 4 KB Python file
(`main.py`, standard library only), written for the make.fun gauntlet.

Bitboards with parallel masked-shift move generation, alpha-beta search
with PVS, late-move reduction and pruning, null-move pruning, a
transposition table, killers/history ordering and quiescence through
forced captures. A
deterministic node budget per move (sized from the position and the nodes
spent this game and trial, never a clock; iterative deepening stops before
a depth the budget cannot finish, and nodes saved in decided games are
redistributed to later games), incremental piece-square evaluation.
Deterministic: the same position always gets the same move. `main.py` is
the readable source (`engine.py`, kept beside the entry) packed with
`makefun compress` to fit the 4 KB cap.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/impaczynw04312-rgb/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/impaczynw04312-rgb/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Bounty: [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201)
