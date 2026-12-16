# Agent B checks for LAW-0203 (PR #442)

Independent of Agent A's code. Labels: **numerical** unless stated.

| Script | What it checks | Result |
|---|---|---|
| `ratio64_b.py` | Sum-rule gravity ratio at t=64 (weights 5, −8, 3; masses 1, 2, 3) | −0.996177, matches A |
| `wave_b.py` | Slope-free observable [A(1)−4A(1/2)+3A(0)]/A(0) for the five-mass tower, from A's stated integrand, mpmath quadrature | 0.44392331348164 (A: 0.44392331348 ± 6×10⁻¹²). Same observable on pairs (k,2k): 1.19×10⁻⁴, 1.89×10⁻³, 2.97×10⁻², 0.444, 5.73 for k = 1/16 … 1, so it grows like k⁴. Shear log coefficient −(S/30+D/10) is in the 1:3 ratio of the Weyl-anomaly c of a complex scalar and a Dirac field |
| `chain_b.py` | Counted clock = longest causal chain. 1+1 D: regular light-cone lattice versus Poisson sprinkling at fixed proper time and rapidity 0–3. 3+1 D: chain/N^(1/4) in an Alexandrov interval | Lattice chain 89, 138, 337, 901 (grows as cosh η). Poisson chain 83.0, 83.8, 83.5, 83.8 (flat). 3+1 D ratio 1.80, 1.60, 1.84, 1.95 at N = 500 … 4000 |

`replay-tail.out` is the end of A's replay (passed, 1m6s on one core).
