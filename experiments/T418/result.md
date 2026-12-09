# T418 · Matter-clock cycles accumulated during a material cavity echo

At the source, count continuous atomic phase in cycles until the specified echo returns. Subtract the flat calibration prediction for the same launch span and lap count. A stationary two-level oscillator has frequency 2 cycles per proper time unit.

7/7 returned readings met the candidate bound of 2e-06 atomic cycles. The rival met 1/7. All 9 issued cases are recorded, with 1 missed and 1 exhausted. Largest absolute candidate error 5.503835e-07. Maximum refinement change 1.65115e-06. In **expanding** the rival predicted 0, the instrument read 2.0620403, and their signed difference was -2.0620403 atomic cycles. Greatest absolute reading: +2.0620403 atomic cycles in expanding. The designated rival fails its frozen held-out bound.

A finite clock has a propagation history as well as a launch calibration. Agreement with a pointlike matter clock can fail under directional expansion. An entire pair of clock readings may coincide across specimens with unequal marked spans.

The 3+1 diagonal Bianchi I metric ds²=−dt²+Σ t^(2pᵢ)dxᵢ² with t>0 and signature −+++ is prescribed, with comoving proper time in units of a reference epoch, a spatially flat homogeneous slice and prealigned orthonormal triads. Permuted (−2,3,6)/7 are vacuum Kasner exponents. The equal-exponent expanding control is a prescribed nonvacuum metric; static controls are flat. Proper length, normalization of each scale factor, common cosmic slicing, geodesic transport and c=1 are supplied. No matter field is evolved to source curvature, and G is absent from the test-particle propagation. An ideal matter standard uses prescribed proper-time phase; ℏ and an energy gap would be needed to fix its physical frequency separately. The ruler uses synchronized co-moving marks and a reference length. These constructed interventions are synthetic.

Frozen commit `3ea8c89645ccb36fc0148c04e58330f2e7d181d9`. [Raw ledger](scores.csv) · [Frozen cases](design.json) · [Protocol and benchmark](protocol.md)

![Signed errors for every returned case. The raw ledger supplies exact values.](figure.svg)

A post-score independent audit uses 60-digit decimal arithmetic and inversion of the conformal coordinate for comoving legs. Stabilized boundaries are solved at the same precision. [Audit code](audit_echo.py) · [Casewise decimal values and residuals](decimal_audit.json). Recompute with `python3 audit_echo.py`.
