# Agent B checks for LAW-0232 (#499)

- `law232_b.py` / `.out`: exact rational rebuild of the two-radiation witness from the stated field equations, the trace and centre relations, the null-average identity R = 3N - 4D0, and the Fierz-Pauli statement that a massive mode adds nothing to the linear Ricci scalar.
- `squeeze.py` / `.out`: the radiation trace is quadratic in the loading, with limit -(8/3) f(1-2f)/p, and becomes order one only near E/p = 1.
- `replay-0232.out`: the replay without Lean. It stops at `echo.py` because of ninth-digit drift under SciPy 1.18.1 (pinned 1.17.0). Every later step (checks, figure, free, rival, order, poles, slip, band) passes when run by hand.
- `prompt233.txt`: the LAW-0233 prompt.

Run with python-flint, SciPy, z3, mpmath, sympy and numpy.
