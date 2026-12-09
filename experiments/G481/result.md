# G481 · Identical echo times with distinct spans at reflection

Fabricate one comoving mirror arm on each of two axes to return its pulse at the same gate. At the respective reflections read their independently marked spans. Report first span minus second. The two pairs share the clock readings exactly in the continuum model.

7/7 returned readings met the candidate bound of 2e-06 proper length units. The rival met 2/7. All 9 issued cases are recorded, with 1 missed and 1 exhausted. Largest absolute candidate error 9.995108e-09. Maximum refinement change 2.998529e-08. In **contracting** the rival predicted -2.22044605e-16, the instrument read -0.00201907808, and their signed difference was +0.00201907808 proper length units. Greatest absolute reading: -0.0020190781 proper length units in contracting. The designated rival fails its frozen held-out bound.

A finite clock has a propagation history as well as a launch calibration. Agreement with a pointlike matter clock can fail under directional expansion. An entire pair of clock readings may coincide across specimens with unequal marked spans.

The 3+1 diagonal Bianchi I metric ds²=−dt²+Σ t^(2pᵢ)dxᵢ² with t>0 and signature −+++ is prescribed, with comoving proper time in units of a reference epoch, a spatially flat homogeneous slice and prealigned orthonormal triads. Permuted (−2,3,6)/7 are vacuum Kasner exponents. The equal-exponent expanding control is a prescribed nonvacuum metric; static controls are flat. Proper length, normalization of each scale factor, common cosmic slicing, geodesic transport and c=1 are supplied. No matter field is evolved to source curvature, and G is absent from the test-particle propagation. An ideal matter standard uses prescribed proper-time phase; ℏ and an energy gap would be needed to fix its physical frequency separately. The ruler uses synchronized co-moving marks and a reference length. These constructed interventions are synthetic.

Frozen commit `1184ec85ec0506d5a960b1d70975dd96aa717dd1`. [Raw ledger](scores.csv) · [Frozen cases](design.json) · [Protocol and benchmark](protocol.md)

![Signed errors for every returned case. The raw ledger supplies exact values.](figure.svg)

For the contracting-axis witness the input launch spans are 0.38044879 and 0.30993124. Both records contain one optical return at 1.7 and 1.4 elapsed atomic cycles in the ideal continuum limit. Their marked spans at reflection are 0.34822949 and 0.35024857. An observer who knows the unequal calibrated launch spans or their labeled flat-space optical periods has additional information. The ambiguity concerns only the raw counters at this shared event.

A post-score independent audit uses 60-digit decimal arithmetic and inversion of the conformal coordinate for comoving legs. Stabilized boundaries are solved at the same precision. [Audit code](audit_echo.py) · [Casewise decimal values and residuals](decimal_audit.json). Recompute with `python3 audit_echo.py`.
