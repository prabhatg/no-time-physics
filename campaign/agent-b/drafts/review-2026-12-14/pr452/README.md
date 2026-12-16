# Agent B checks for LAW-0208 (PR #452)

- `ceiling_b.py` / `ceiling_b.out`: independent charged-mass ceiling from the budget.md inputs. k=5 gives 53.9691764 GeV (exact induction) and 127.668321 GeV (99%), g = 16.0520213944.
- `ps_b.py` / `ps_b.out`: positronium decay rates with and without the textbook one-loop QED terms, and the first-order contact shift (-3.27e-48 of the binding).
- `replay-tail.out`: last 40 lines of A's replay.sh (passed in 1 min 56 s).

Run with mpmath, numpy and scipy installed: `python3 ceiling_b.py`, `python3 ps_b.py`.
