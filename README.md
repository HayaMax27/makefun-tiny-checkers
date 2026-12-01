# makefun-tiny-checkers

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/HayaMax27/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/HayaMax27/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) tiny-checkers bounty: bitboard move generation with compulsory multi-captures, alpha-beta search with a transposition table and history ordering to a fixed node budget, quiescence through forced captures, and a material + piece-square evaluation. No model calls, no clock in the search — every move is a deterministic function of the position and the trial seed.

Run: `python3 -P -s main.py`
