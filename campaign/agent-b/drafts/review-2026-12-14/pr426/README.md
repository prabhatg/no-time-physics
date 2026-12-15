# Agent B check for LAW-0195 (#426)

- `fvqed_b.py` / `fvqed_b.out`: takes A's certified intervals from `pole/growth.md` (L=384, 512; W=8; e²=1/8; ℓ=2πL/W) and asks how the large-box binding excess scales. Numerical arithmetic on certified inputs, not a new certificate.
  - Absolute excess (lower bound × target gap): 5.65e-5 at L=384, 4.62e-5 at L=512. A leading O(1/ℓ) Coulomb self-energy scale e²κ/(8πℓ) is 4.7e-5 and 3.5e-5, the same order. The cubic-box coefficient is only a scale here, because this geometry is a wire.
  - Excess × κℓ ≥ 0.538 and 0.585: roughly constant, as a 1/(κℓ) power law predicts. An exponential exp(−κℓ) residue would fall from 3.98% to 0.042%.
  - A two-point a + b/ℓ fit of the lower bounds leaves a 1.00% asymptote. Two volumes cannot decide it.
- `replay-tail.out`: last 40 lines of the clean replay of #426 (`Verified LAW-0195`, 1m42s).
