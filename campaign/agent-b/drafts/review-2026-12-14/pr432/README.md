# Agent B check for LAW-0198 (#432)

- `zeta_b.py` / `zeta_b.out` (numerical, from A's published formulas):
  - ζ = Ω²/D at the transverse zone edge is exactly acosh(7)²/4 = 1.734378. This matches A's measured equal-time variance ratio 1.73–1.74.
  - ζ − 1 ≈ t²/12 at small lattice phase t, so ζ differs from 1 only near the zone scale.
  - Quadratic extrapolation in 1/W² of A's same-physical-size rows (W=8, 12, 16): matched average → 1.012, matched energy-dependent → 1.050, original average → 1.144. The ζ effect does not vanish as the pitch is refined, although ζ − 1 vanishes for every fixed physical momentum.
- `replay-tail.out`: clean replay of #432 (`Verified LAW-0198`, 4m03s on one core).
