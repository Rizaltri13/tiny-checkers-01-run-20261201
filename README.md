[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rizaltri13/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rizaltri13/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine for make.fun

Entry for the make.fun bounty **tiny-checkers-01-run-20261201** — "The strongest checkers engine in 4 KB of Python". English draughts (OpenSpiel dialect) on bitboards: alpha-beta with a transposition table, killer moves, history ordering, capture extension (quiescence through forced captures), and iterative deepening under a fixed node budget per move — never a clock, so a replayed trial plays the same moves.

Eval: material (man 100, king 175) + piece-square terms (advance, centre, back-rank guard, king centrality) + a trade term that grows the material lead as pieces come off. Move generation is verified against an independent reference generator on 20,000 random positions (0 mismatches) and matches the kit referee's jump semantics, including multi-jumps that return to the start square.

## Tuning & practice

Tuning was done by self-play (4,000 nodes/move, random 3-ply ballots) and manual practice trials on the kit's ladder:

- **Late-move reductions** (quiet moves, i>=3, depth>=3): +53 Elo over 40 self-play games — kept.
- **King value**: 130 / 175 / 200 form one plateau (each match ±~55 Elo at 1σ); 250 is clearly too high (+70 Elo worse). **175 chosen** as the middle of the plateau with the best single-match estimate vs 150.
- **Node budget**: fixed 10,000 nodes/move, max depth 14 — never a clock, so a replayed trial plays identical moves. Trial-1 used 311.3 s of the 360 s clock (86%), so the budget was not raised.
- **Practice trial 2 (final engine)**: Elo **1,261**, W/D/L **6/15/3**, think **203.2 s** of 360 s, max single move **894 ms** (limit 10 s/move). No game lost on the clock in any trial. Trial-2 detail: wins vs depth-2, depth-4, depth-6 and depth-8 (×3); 15 draws, mostly vs the nodes-32k engine (rated 1,285) and depth-8; 3 losses (depth-8 ×2, nodes-32k ×1).
- **Baseline**: checkers-lite (depth 7 fixed, king 300) was not run head-to-head; its Elo is estimated at ~1,160 by ladder interpolation (depth-6 = 1,087, depth-8 = 1,235), so this engine sits ~100 Elo above it. The gate is decided by the site's grading over the 7 scored instances.
