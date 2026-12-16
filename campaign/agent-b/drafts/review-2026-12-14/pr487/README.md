# Agent B checks for LAW-0226 (#487)

* `law226_b.py` → `law226.out`: independent re-derivation of the angular counterexample (and its sensitivity to the smoothing d), bounds A and B at R = 2, N = 8, the positive spectral obstruction, the content row, the scale and statistics checks, cosmology and colour readouts.
* `ghost.py` → `ghost.out`: linear program dropping only the UV positivity condition; least finite spectral weight and the latest momentum at which A(Q) can stay positive.
* `stieltjes.py` → `stieltjes.out`: the identity (x+z)log(1+z/x) − z = z² ∫ₓ^∞ (s−x)/s² ds/(s+z) and the paired kernel of one twice-subtracted spectral atom.
* `replay-0226.out`: Lean-free replay of LAW-0226 (Lean steps echo the committed logs), rc = 0.

Run with Python 3, mpmath, sympy, numpy and SciPy.
