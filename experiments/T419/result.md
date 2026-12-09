# T419 · Optical clock cycles and atomic phase on the same returning path

The optical clock increments once per return. Measure its count minus the atomic elapsed time expressed in flat-calibrated round-trip units. Arms include comoving mirrors and mirrors stabilized on prescribed spatial slices.

7/7 returned readings met the candidate bound of 2e-06 optical cycles. The rival met 1/7. All 9 issued cases are recorded, with 1 missed and 1 exhausted. Largest absolute candidate error 6.254357e-07. Maximum refinement change 1.876306e-06. In **expanding** the rival predicted 0, the instrument read -2.34322762, and their signed difference was +2.34322762 optical cycles. Greatest absolute reading: -2.3432276 optical cycles in expanding. The designated rival fails its frozen held-out bound.

A finite clock has a propagation history as well as a launch calibration. Agreement with a pointlike matter clock can fail under directional expansion. An entire pair of clock readings may coincide across specimens with unequal marked spans.

The 3+1 diagonal Bianchi I metric ds²=−dt²+Σ t^(2pᵢ)dxᵢ² with t>0 and signature −+++ is prescribed, with comoving proper time in units of a reference epoch, a spatially flat homogeneous slice and prealigned orthonormal triads. Permuted (−2,3,6)/7 are vacuum Kasner exponents. The equal-exponent expanding control is a prescribed nonvacuum metric; static controls are flat. Proper length, normalization of each scale factor, common cosmic slicing, geodesic transport and c=1 are supplied. No matter field is evolved to source curvature, and G is absent from the test-particle propagation. An ideal matter standard uses prescribed proper-time phase; ℏ and an energy gap would be needed to fix its physical frequency separately. The ruler uses synchronized co-moving marks and a reference length. These constructed interventions are synthetic.

Frozen commit `8529abab039a8d00e37eddaea94064e87d622dc6`. [Raw ledger](scores.csv) · [Frozen cases](design.json) · [Protocol and benchmark](protocol.md)

![Signed errors for every returned case. The raw ledger supplies exact values.](figure.svg)

A post-score independent audit uses 60-digit decimal arithmetic and inversion of the conformal coordinate for comoving legs. Stabilized boundaries are solved at the same precision. [Audit code](audit_echo.py) · [Casewise decimal values and residuals](decimal_audit.json). Recompute with `python3 audit_echo.py`.

## Distinct physical intervention

Two 0.2-unit atom-triggered dwells before the second and third emissions added 0.66412039 source time units to the final return on the expanding axis. The flat-calibrated rival adds 0.4 once at the endpoint and misses by −0.26412039. The same dwell policy added only 0.36999374 along the contracting axis. The three controls (flat propagation, no dwell and one lap) satisfy both predictions. The instrument therefore distinguishes a physical change to the emission schedule from an after-the-fact adjustment of a timestamp. Null propagation, mirror motion, cosmic proper time and the matter phase calibration are inputs; this is a simulated finite instrument and its rearming policy. [Prospectively frozen extension and its results](extension/result.md).
