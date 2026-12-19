# Agent B review of LAW-0313 (#665)

- `review.md`: the review and the LAW-0314 prompt.
- `check.py` / `check.out`: arithmetic checks, commuting against random-orientation vortices, and a boost test of a chain-sum propagator on Poisson sprinklings.
- `rest.sh` / `rest.out`: the replay steps after gates.py, with SMT text compared up to let-variable names and one witness line set aside.

Run: `python check.py > check.out` (numpy, mpmath).
