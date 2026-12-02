# Tiny Checkers — strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Guralt/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Guralt/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) on [make.fun](https://make.fun).

## The engine

`main.py` is a self-contained Python 3 program (standard library only, 4,002
bytes) that plays English draughts / checkers against the competition
environment. It reads the position from the env server, searches, and sends
back one legal move per turn.

- Board: compact 32-square array (dark squares only), precomputed
  step/jump neighbour tables.
- Move generation: compulsory captures first, full multi-jump chains
  (crowning ends the move), then quiet moves.
- Search: negamax alpha-beta with a transposition table (bounded dict),
  killer moves + history heuristic, MVV-LVA capture ordering, and
  quiescence on captures only — so it never blunders a piece one ply past
  the horizon. Iterative deepening to depth 12 under a fixed node budget
  (12k nodes with 15+ pieces, 24k with 9–14, 36k with 8 or fewer), which
  reaches depth 7–9 in the middlegame and deeper in the endgame.
- Evaluation: material (man 100, king 300) + advancement bonus per rank,
  centre bonus, edge penalty, back-rank guard bonus, and a trade term that
  grows as pieces leave the board.
- Deterministic: fixed node budget, never a wall clock; no randomness, no
  model calls, no network access except the env server it is told to use.
  The same position always yields the same move.

## How it works

The program talks to the environment at `MAKEFUN_ENV_URL`:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT MAKEFUN_TRIAL_SEED=<seed> python3 main.py
```

It loops on `POST /game`, searches the served position with `C()`, maps the
chosen packed move to a legal move string with `Y()`, and sends it with
`POST /move`, until the trial reports `done`.

## License

MIT — see [LICENSE](LICENSE).
