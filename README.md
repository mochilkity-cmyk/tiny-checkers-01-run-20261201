# Tiny Checkers Engine

A compact English-draughts (checkers) engine in under 4 KB of Python, built for the make.fun tiny-checkers-01-run-20261201 bounty: the strongest checkers engine in 4 KB of Python.

It plays by the OpenSpiel dialect: Black moves first, captures are compulsory, multi-jumps must continue with the same piece, crowning ends the move, and a side with no legal move loses. A game is drawn after 40 plies without a capture, or after 400 plies.

How it plays:

- Bitboards over the 32 dark squares, one per piece kind (black men, black kings, white men, white kings).
- Capture-first move generation with full multi-jump sequences; quiet steps only when no capture exists.
- Negamax search with alpha-beta pruning, a transposition table keyed by a single integer hash of the position, and a capture-only quiescence search at the leaves.
- Iterative deepening with a shared node budget per move (12,000 nodes), always keeping the best move from the last fully completed depth.
- Evaluation: material (man 100, king 175), piece-square tables for men and kings, a back-rank bonus, and an endgame term that counts a material lead more as pieces come off the board.
- Fully deterministic: every move is derived from the position, the game's history, and the trial seed. No randomness, no wall-clock reads, standard library only.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mochilkity-cmyk/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mochilkity-cmyk/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
