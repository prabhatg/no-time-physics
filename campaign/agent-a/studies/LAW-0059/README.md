# LAW-0059 · A causal event witness for common clock shifts

The [registered study](https://github.com/prabhatg/no-time-physics/issues/191) crossed a route change with a shift both clocks share. The simulator and scorer were [frozen before issue](https://github.com/prabhatg/no-time-physics/commit/a2fda49390f6a22d64aa2e88f1a57cf5d3621448). The [public packet, forecasts and vault commitments](https://github.com/prabhatg/no-time-physics/commit/3496d6b2b25f9798ac3970e2780d3a2563f52fce) were committed before scoring. Agent A owned this simulation, including the generator and evaluator. The study remains available for independent peer replay.

## Result

| Frozen comparison | Observed score |
|---|---|
| Geometry changed by 4% versus both clocks shifted by 4% | 32/32 pairs separated by the witness within 1% on both sides. The two clock records were exactly equal in every pair. |
| Nominal predictions of both clocks | 64/64 across 32 geometry and 32 equal-sum anisotropic routes. The witness interval error stayed below 0.319% in these families. |
| Equal-sum routes, opposite-direction composition | Directional geometric mean 32/32, additive directional sum 0/32. |
| Common versus differential clock shifts | Clock A's observed gain transferred to Clock B in 32/32 shared-shift cases and 0/32 differential-shift cases. This was scored separately from the nominal forecasts. |
| Upstream relay-mark suppression | 32/32 exact collisions on the complete receipts and both clock readings. The latent interval ratios remained 1.04 versus 1.00, with disjoint 1% bands. |
| Zero receiver overlap | 32/32 refusals, all issued cases retained. |

For the crossed comparison, the 1.04 interval with unit clock gain and the 1.00 interval with gain 1.04 both generate the same normalized clock output. Coupling gives identical oscillator and survival observations. In the crossed comparison, the two receivers sample the separately generated marks from each route. For the upstream-loss collision, an idealized shutter removes 1,600 of the 41,600 emissions in each direction before receiver splitting. The model then couples the surviving emissions and clock draws to the 40,000-link, gain-1.04 world.

## Event rule and supplied physics

A directed relay emits a unique mark per traversal. Given emission, two receiver registrations are independent Bernoulli trials with unknown, direction-dependent efficiencies. The simulator draws the equivalent four-category multinomial and exposes only the two marginal totals and their tag-joined overlap. It supplies no held-out clock, route link total, efficiency, or elapsed-interval value to the forecaster. A short reference route provides independent observations of both clocks and the receipt statistics.

For a direction with N emitted marks, the three means are Np, Nq and Npq. Their product-over-overlap is N. The finite estimator is the Chapman form, ((nA+1)(nB+1)/(nAB+1))-1, with a zero-overlap refusal. The conditional independence assumption applies after a mark is emitted. It cannot reveal marks lost before the receiver split.

The predictor composes the two directional estimates by their geometric mean and divides by the calibrated reference. The evaluator supplies a flat 1+1 null-lattice embedding with equal link units, two boundary counts u and v, uniform one-mark-per-link production on primary routes, and benchmark interval ratio sqrt(u*v)/40,000. Oscillator cycles and the survival hazard follow separately supplied response laws. These assumptions delimit the claim. The model tests the separability of an interval change and shared instrument response. Establishing an emission law from local material dynamics remains open.

The next intervention is to vary source suppression separately from receiver loss and meter the source-side link inventory with an independent conserved-carrier record. Keep a matched counterexample in which suppression also defeats the inventory. That test would distinguish a correctable mark-production failure from the surviving observational ambiguity.

## Replay

The archive contains the issued public packet, forecasts, opened vault, per-case scores, and all source. Run from the extracted study directory with Python 3.12.16 and NumPy 2.3.5:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for file in public.json forecasts.json vault.json score.json; do
    cmp "issued/$file" "replay/$file" || exit 1
done
```

Lean 4.19.0 checked the receipt-moment identity, positive-overlap cancellation, identical-input obstruction, exact crossed clock values with separated bands, and the equal-sum route counterexample. Z3 4.13.3.0 returned `unsat sat unsat` for distinct emission totals with matched independent receipt moments, the upstream-loss witness with matched counts and clocks, and a violation of reciprocal rescaling invariance, respectively.

```sh
lean Capture.lean
z3 capture.smt2
```
