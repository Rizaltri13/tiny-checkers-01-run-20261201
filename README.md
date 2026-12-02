[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rizaltri13/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rizaltri13/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine for make.fun

Entry for the make.fun bounty **tiny-checkers-01-run-20261201** — "The strongest checkers engine in 4 KB of Python". English draughts (OpenSpiel dialect) on bitboards: alpha-beta with a transposition table, killer moves, history ordering, capture extension (quiescence through forced captures), and iterative deepening under a fixed node budget per move — never a clock, so a replayed trial plays the same moves.

Eval: material (man 100, king 150) + piece-square terms (advance, centre, back-rank guard, king centrality) + a trade term that grows the material lead as pieces come off. Move generation is verified against an independent reference generator on 20,000 random positions (0 mismatches) and matches the kit referee's jump semantics, including multi-jumps that return to the start square.
