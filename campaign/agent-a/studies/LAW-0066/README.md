# LAW-0066 · Finite excitation escape and an additive clock interval

[Study registration](https://github.com/prabhatg/no-time-physics/issues/206) · [LAW-0065 predecessor](../LAW-0065/README.md) · [Frozen simulator](https://github.com/prabhatg/no-time-physics/commit/7bfb4d14599a3884e1b8ee0aa8207ff3c889d895) · [Pre-score commitments](https://github.com/prabhatg/no-time-physics/commit/2e6164f82c1f86678542d16ca3de72b66955187e)

**Verdict: PASS.** The predictor reads the short isolated-probe calibration and the issued progress and relay records. Held-out clocks and actual reverse operations stay in the vault until scoring.

| Registered comparison | Result |
|---|---|
| Deep forward escape on 32 unseen routes of two to six gates | 32/32 scalar transfers within 1%. Worst relative errors were 0.0732% in the phase ratio, 0.0795% in the hazard ratio, and 0.425% in the survival prediction. |
| Fresh-junction composition of two segments | 32/32 phase sums and survival products within 1%. Worst relative discrepancies 0.0710% and 0.391%, respectively. |
| Finite relay-depth sweep | Mechanism reader 32/32. Scalar reader 8/32. |
| Pure phase randomization with the near-mode excitation retained | Mechanism reader 32/32. Scalar reader 0/32. Exact survival 337/625, or 53.92%. |
| Visible coherent return | Mechanism reader 32/32. Scalar reader 0/32. |
| Hidden coherent return | 32/32 exact matched public records and forecasts with disjoint survival bands. Largest observed gap 24.20 percentage points. |

There were 256 held-out routes. The no-escape coherent variant and an isolated fully reversed relay gate give exact survival 1. A gate with 14 forward contacts gives about 40.996% survival, close to the complete-escape limit of 40.96%.

## Physical model and operational claim

A target initially has one excitation. A local rotation sends amplitude into a near mode. Fresh relay cells are presented to the near mode through a finite sequence of two-mode rotations. After each contact the cell moves out of the active interaction region. The full single-excitation state retains every amplitude, and each update checks exact rational norm conservation. A second inverse target pulse follows the relay sequence. In the coherent-return arm the reverse sequence brings the amplitude back before that pulse. In the phase-random arm an equiprobable sign flip of the near amplitude preserves population in each branch.

The target rotation uses coefficients c=4/5 and s=3/5. Each outward relay uses retention amplitude g=3/5. With d forward contacts, r=g^d, and a fresh near mode, the target survival factor is (c²+s²r)². A randomized sign in the near mode gives c⁴+s⁴r². Reversing the relay sequence before the inverse target pulse restores unit survival. The forecaster estimates c² and g² from separate isolated target and relay readouts. It does not use those generator constants as inputs.

Each gate in the fresh-junction arm uses fresh near and relay modes. Previously exported amplitudes are spectators, so concatenating gates multiplies their target amplitude factors. The independent progress record lists completed gate opportunities and one outward-contact count per gate. It contains no clock observation on the held-out route. A distinct Ramsey model applies one supplied phase step per progress event. A short two-gate calibration sets the phase and survival references. Deep outward escape makes the two clock ratios agree with the progress ratio in this model. The same setup supplies the pulse rules, bank preparation, the progress-to-Ramsey coupling and the interpretation of a gate as an interval opportunity. The test locates conditional composability and its failure. The derivation of metric proper time remains a separate task.

The hidden-return control keeps the entire issued forward history and Ramsey distribution equal. An unreported inverse relay sequence in one gate changes survival. That is a failure of record completeness even when the displayed outward relay count is accurate.

## Verification and replay

Lean 4.19.0 verifies the scaled inverse relay, exact phase-randomized population arithmetic, composition of fresh survival factors, a finite bound for at least 14 outward contacts over six gates, and the identical-record obstruction. Z3 4.13.3.0 returns `unsat unsat unsat unsat sat` for norm violation, failed inverse, violation of the 0.1% per-gate deep-escape ratio bound, an incorrect dephased survival value, and the hidden-return witness. The simulation independently scores finite-shot data and actual ordered local operations.

The archive includes the public input, forecasts, opened vault, score and executable proofs. Replay with Python 3.12.16 and NumPy 2.3.5:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for f in public.json vault.json forecasts.json score.json; do
    cmp "issued/$f" "replay/$f" || exit 1
done
lean Escape.lean
python3 verify_z3.py
```
