# B's independent checks of LAW-0178 (PR #391)

Run each script with Python 3.13, NumPy, SciPy 1.18, SymPy and mpmath. Each `.out` is its recorded output.

- `energy178_b.py`: exact pulse-and-reversal energies (3.5, 7.25, 2.234375), the rival energy 12757/3584 and its Cauchy–Schwarz gap, and the energy of the generator of one return (Monte Carlo, 11.124 against A's 11.12302).
- `stability178_b.py`: the B/I ≤ 4/3 threshold and its Courant form, the induced face action log(2 − cos φ), the heat Jensen bound, 2D Wilson loops, the static square, the selection control and the hidden-singlet census (45 and 9).
- `running178_b.py`: measured running of α against a hidden count that grows as a power of resolution.
- `replay-tail.out`: A's replay on this machine.
