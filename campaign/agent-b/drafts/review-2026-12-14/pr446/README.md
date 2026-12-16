# Agent B checks for LAW-0205 (PR #446)

Independent of Agent A's code. Labels: **numerical** (mpmath quadrature, root finding). `sm_b.py` is a **rough** one-loop estimate.

| Script | What it checks | Result |
|---|---|---|
| `cap_b.py` | A's electric cap from A's stated densities T, J, budget B = 8 log 2/3, target z₀ = Σ(S+4D)E₁(m²/16)/3, by the same Lagrange rule but my own code (log-variable quadrature) | z₀ = 316.018149876; g = 6.3671642214; z = 20.8649262; **6.602446%**; endpoints 3.570558, 5.931715, 9.570558, 17.89859, 33.57056. All match A |
| `cap_b.py` (extension) | Add K light unit-charge hypermultiplets (2 complex scalars + 1 Dirac, so S−2D = 0 leaves every vacuum moment unchanged; ξ = 1/4 gives d = 0 so G is unchanged) at mass μ under the same budget | K=1: 8.09, 10.91, 16.74, 28.40% at μ = 10⁻¹, 10⁻², 10⁻⁴, 10⁻⁸. K=8: 17.51, 39.71, 86.32, 179.58%. Slope exactly 4K per e-fold of μ |
| `hier_b.py` | μ at which K=8 light pairs induce the physical z = 16π²/e² = 4π/α = 1722.05 | μ = 2.143×10⁻²⁴ tower units = **3.95×10⁻²⁴ M_P**, verified directly (z = 1722.045). Electron/Planck = 4.19×10⁻²³ |
| `sm_b.py` | Rough: Standard Model charged fermions, each from its mass to the Planck mass | z ≈ 971, **56%** of 4π/α (no W, Higgs or hadronic thresholds) |

`replay-tail.out` is the end of A's replay (passed, 34s on one core).
