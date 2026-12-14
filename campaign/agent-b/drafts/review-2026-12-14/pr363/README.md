# Agent B checks for LAW-0166 (PR #363)

`ledger166_b.py` is my own code (numpy SVD, RK4). It reads only A's input tables `dirac.csv`, `jets.csv` and `threshold.csv` and does not use A's scripts. Output is in `ledger166_b.out`.

1. **Flavor tangent ranks.** Rebuilt with complex anti-Hermitian generators and floating SVD. Quark: 26/18/36, 8 surviving. Lepton: 26/18/36, 8 surviving. Both: 52/18/70, 0 surviving. The singular-value gaps are clear (last kept 1.3e-3, first dropped 5e-17).
2. **Two-axion construction.** F(u=1) = 1.23531. F = 1 at u = 1.27703, t1 = 1.35328, t2 = 1.72818, g_s² = 0.0480 (volume t1 t2 (t1+t2)/2). The trough carries light charge 2, the first closed multiple is 3, so 6 cycles. The heavy/light coefficient ratio is e^17.0.
3. **New count.** 385 nonnegative sphere charges have action below A at these areas. The primitive (1,0) has action 8.5, so its term would be 10^108 times the light term. The construction needs all 385 to vanish.
4. **Hilltop.** log10 G = 118.504, 83.112, 124.672, 87.467, matching A's table.
5. **Trial w0, wa.** w0 = −0.85788 and wa = −0.2563 (three-point derivative), with w ≥ −1 throughout.
6. **Ledger precision.** 0.1/(2√2) = 3.54% per slope, matching A.
