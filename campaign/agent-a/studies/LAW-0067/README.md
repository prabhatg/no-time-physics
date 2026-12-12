# LAW-0067 · Clock-blind route reconstruction

[Registration](https://github.com/prabhatg/no-time-physics/issues/208) · [LAW-0066 predecessor](../LAW-0066/README.md) · [Frozen issuer](https://github.com/prabhatg/no-time-physics/commit/093d40d1d251a02afa049ec53504bed6b1275c00) · [Pre-score hashes](https://github.com/prabhatg/no-time-physics/commit/c4802fd5cbfd4291bf74edaec8402df794dad8a3)

**Verdict: PASS.** The forecaster received an opaque causal marker chain, source and reference mark counts, control signs, and short-reference calibration. The geometry, source intensities, and held-out raw phase and survival readings were available only in the vault. There were 224 issued routes.

| Registered contrast | Score |
|---|---|
| Same physical endpoints, exactly equal pooled marks, different embedded intervals | All 32 constraints held and all 32 pairs passed within 1%. The total-only estimates were identical in every pair. The two benchmark interval ratios are 2.297998 and 2.745426 relative to one short reference. |
| Same route with independently changed local densities | 32/32 within 1% with the sidecar. Source-only 0/32 pairs. |
| Same route under proportional splits of each straight segment | 32/32 resegmentation pairs within 1%. Maximum relative interval disagreement 0.0489%. |
| Exact matched source/sidecar co-response | 32/32 identical public records and predictions, with same physical endpoints and disjoint 1% interval bands. |

Across the nominal routes, worst relative errors were 0.2107% per gate, 0.0628% for the route interval, 0.0907% for Ramsey phase, 0.1028% for survival hazard, and 0.0741% for survival fraction.

## What the sidecar identifies

Each marked segment has two finite relay chains with hidden lengths u=t+x and v=t−x. The simulator supplies an opportunity for each of the u*v pairs and draws a Poisson source count at a hidden local intensity. It also draws an independent Poisson count from a fixed-exposure reference cartridge under the same local source. The expected source/reference ratio is proportional to the segment area under stable reference coupling. The reader learns the proportionality on the short reference and sums the square roots along the declared carrier path. Records arrive shuffled, so the route is recovered by linking each opaque parent and child starting at departure. The reader never supplies a geometry from the label order or geometrical coordinates.

For the equal-total pairs, a common Poisson total is allocated to each route's gates by its own multinomial weights. Both marginal count models are preserved. Summing the raw marks erases gate allocation, so it loses the contrast. The evaluator computes the interval independently from the sealed embedding as the sum of sqrt(t²−x²). Its two observed clock channels have separately calibrated, opposite-signed response coefficients. The predictor transfers those coefficients without opening the held-out readings.

The exact bypass changes the hidden source intensity inversely with area, and changes reference coupling in the opposite direction, gate by gate. Both channels then have identical expected records and can share an exact coupled draw. Outermost endpoint displacement remains identical. The retained reference gains remain between zero and one. The measured progress witness is therefore conditional on the stable reference-response law. The graph construction supplies paired opportunities and an equal-link flat embedding. This experiment tests clock-blind identification and refinement in that model. It leaves the local physical origin of the volume law and metric dynamics open.

## Verification and replay

The first issue attempt wrote a partial local public file and stopped at an integer serialization problem in the refinement vault. It produced no forecasts or scores. The fix converts subdivision counts to native integers before arithmetic and was committed before the deterministic reissue. The pre-score hashes refer to the complete reissue.

Lean 4.19.0 verified equal endpoints and total area, strict integer brackets separating the closed-route interval bands, exact subdivision area identities, and the identical-input obstruction. Z3 4.13.3.0 returned `unsat unsat unsat sat` for overlapping benchmark interval bands, violation of straight-segment subdivision, distinct areas with identical mean records under stable reference response, and a feasible compensating source/sidecar witness.

The archive includes complete issued records, frozen calls, opened vault, and per-route and per-pair scores. Replay with Python 3.12.16 and NumPy 2.3.5:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for f in public.json vault.json forecasts.json score.json; do
    cmp "issued/$f" "replay/$f" || exit 1
done
lean RouteWitness.lean
python3 verify_z3.py
```
