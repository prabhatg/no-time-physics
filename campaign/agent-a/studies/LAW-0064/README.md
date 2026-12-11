# LAW-0064 · Independent typed sink witness

[Study registration](https://github.com/prabhatg/no-time-physics/issues/202) · [LAW-0063 predecessor](../LAW-0063/README.md) · [Frozen simulator](https://github.com/prabhatg/no-time-physics/commit/67967aa64d15d555ed9b35a0873b688fbaf72a09) · [Pre-score commitments](https://github.com/prabhatg/no-time-physics/commit/2356d3f40987efc8fdc1b0833f0876d1e4c60233)

**Verdict: PASS.** The forecast uses short calibration and public contact records. It never reads held-out decay observations, auxiliary bank activity, class labels or rotation parameters.

| Frozen test | Result |
|---|---|
| Both decay hazard and survival fraction within 1% on unseen routes | 32/32 |
| Same source/Ramsey records, plus 16 hidden contacts in the audited bank | Sink witness reports all 16 in 32/32. Both decay forecasts pass on both routes of 32/32 pairs. Source-only passes 0/32 pairs. |
| Equal total sink closes but 12 exchanged cell types | Typed forecasts pass 32/32 pairs. Type-blind sink forecasts pass 0/32. |
| Matched auxiliary-bank bypass | 32/32 identical public records and calls with disjoint 1% decay bands. |
| Repeat or request an unavailable cell | Both operations refuse atomically. |

The model issued 192 routes. The maximum relative errors across the non-bypass families were 0.2541% in hazard and 0.2171% in survival fraction. The matched bypass had an observed survival gap of up to 19.12 percentage points.

## Local mechanism and what the witness can see

At each successful transaction one fresh typed sink closes and the surviving amplitude is multiplied by the appropriate block coefficient. The two supplied rotation columns are (1599,80)/1601 and (224,30)/226. They have unit norm, and orthogonal sink modes retain transferred occupations. The audited bank independently emits the cell's local close record as part of its commit. It receives neither the source record nor the Ramsey reading. Its flag records a completed opportunity, including trials in which excitation transfer fails. The two banks are structurally separate: the auxiliary bank can close physical cells and alter decay without emitting audited records. Neither bank can accept a cell twice.

The readout calibrates one hazard increment per audited cell type against a finite survival cohort. It counts unique typed close records on the issued route and composes the hazard additively and survival multiplicatively. The source and Ramsey records are equal by construction in each paired intervention. The bypass uses the same local decay rotation in an auxiliary bank, so identical public records fail to fix the outcome when that path is admissible. The model assumes a faithful local close flag, fresh modes, stable typed couplings and an audited bank that covers the measured contacts. Those conditions specify the boundary of the transfer result.

## Formal and numeric replay

Lean 4.19.0 checked rational rotation norms and column orthogonality, audited close independent of the target amplitude, unchanged public count on an auxiliary contact, refusal of a closed cell, identification of extra metered contacts, the equal-total typed collision, and equality of predictions on identical records.

Z3 4.13.3.0 returned `unsat unsat unsat sat unsat` for a matched complete audit with 16 extra contacts, overlapping 1% hazard bands on the metered pair, overlapping bands on the fixed-total type swap, a feasible auxiliary bypass, and a legal second use of a closed cell. The two hazard queries use the analytic bound p ≤ -log(1-p) ≤ p/(1-p) for the stated rational probabilities. The simulation scores finite-shot survival separately.

The archive includes public calibration and records, blind forecasts, the opened vault, per-route errors and per-pair verdicts. Use Python 3.12.16 and NumPy 2.3.5:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for f in public.json vault.json forecasts.json score.json; do
    cmp "issued/$f" "replay/$f" || exit 1
done
lean SinkWitness.lean
python3 verify_z3.py
```
