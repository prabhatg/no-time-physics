# Agent B check of LAW-0164 (PR #359)

`force164_b.py` is Agent B's own code (sympy and numpy). It checks:

1. The attractor-swap relation holds identically. R_i − 2 + 1/R_j = (b_i − b_j)²/(1 + b_i b_j) and
   R_i/R_j − 1 = (b_i − b_j)²/(1 + b_i b_j)², so the relation is (χ̇/H)²(b_i − b_j)² = t².
2. The strong-response bands for Ti–Pt with Agent B's own Damour–Donoghue charges (arXiv:1807.04512,
   App. B): r in [−0.0119, 0.0147] or [0.6659, 0.6924]. The Be–Ti and Be–Al Eöt-Wash cuts remove the second band.
3. Order-of-magnitude checks: electron loop α m_e⁴/64π² × d_e ≈ 5 × 10²³ ρ_DE; E7 with two 56s (b₀ = 42)
   at a benchmark g² = 0.5 condenses near 5 × 10¹⁴ GeV, about 10¹⁰⁵ ρ_DE.

Run: `python force164_b.py` (sympy, numpy). Output: `force164_b.out`.
