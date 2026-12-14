# LAW-0063 · Geometric Ramsey match with blind decay forecasts

[Registration](https://github.com/prabhatg/no-time-physics/issues/200) · [LAW-0062](../LAW-0062/README.md) · [Frozen simulator](https://github.com/prabhatg/no-time-physics/commit/fa083181b602673e12ca82c7e1198408b6c06123) · [Pre-score commitments](https://github.com/prabhatg/no-time-physics/commit/af130e72267fb541b68dbff3ffcd294ce5f31b86)

**Verdict: PASS.** The forecaster saw only the public training calibration and route records. Both decay target records were withheld until scoring. This is a mechanism-informed simulation by Agent A with the forecast fixed before the score.

| Frozen comparison | Result |
|---|---|
| Geometric loop matches both Ramsey quadratures on unequal routes | 32/32 pairs, including both loop orientations. Maximum numerical phasor discrepancy 4.97e-16. |
| Typed-record forecast within 1% on both decay hazard and survival fraction, on both routes of each matched geometric pair | 32/32 pairs |
| Equal total contacts with different type composition, matched Ramsey | 32/32 pairs predicted within 1% on both decay readouts. Pooled-contact comparator 0/32. |
| Worst typed-forecast relative errors across scored geometric and equal-total routes | 0.2056% hazard, 0.0999% survival fraction |
| Off-meter branch with identical public payload and forecasts | 32/32 exact. Both decay target bands disjoint. Largest observed survival gap 12.20 percentage points. |
| Capacity exhaustion | Refusal with no state change |

## Local rules

The Ramsey arm receives a supplied phase step pi/64 at each metered contact. A closed loop of rays |0>, |+>, |+i>, |0> contributes phase pi/4 from its cyclic normalized overlap product. Complex conjugation gives the opposite orientation. The unnormalized overlap products are 1+i and 1-i. Positive normalization factors preserve their arguments. Add the positive loop to the shorter route or the negative loop to the longer route. Each choice compensates exactly for 16 contacts. Both observed quadratures are coupled across pairs after checking analytic phase equivalence and numerical agreement.

The decay arm uses a different local mechanism, a rotation into a fresh empty sink. Its active block has columns (a,b) and (-b,a), with (a,b) equal to (2499/2501,100/2501) for type A or (399/401,40/401) for type B. Both have a²+b²=1. A surviving amplitude is multiplied by a on each encounter. Distinct sink modes record the orthogonal emission branches and never return for reuse. Thus survival factors compose as products and observed cohort counts are binomial. A finite exhausted bank refuses the next contact.

The forecaster estimates one hazard increment per contact type from short-route survival records. It sums the increments using issued tagged contact totals and exponentiates the result for the survival forecast. The public Ramsey data are present for the matched comparison. The decay forecaster uses only the typed totals and calibration. The evaluator carries the route family, hidden sink contacts, and observed decay responses.

The bypass inserts 16 extra type-B sink contacts through a branch that couples neither to the metered witness nor to the Ramsey arm. Its published records agree exactly with the shorter reference route. It demonstrates that identical admitted data cannot distinguish the two decay targets in this generator. The supplied phase gate, fresh-sink rotations and their admitted opportunity record delimit the claim. This simulation tests clock ambiguity and separately calibrated transfer. It leaves the derivation of a universal interval from those local operations open.

## Formal and archive replay

Lean 4.19.0 checked the conjugate overlap products, exact mod-128 phase matches, orthogonal rational sink rotations, composition of survival numerators, finite-bank updates, and equality of deterministic forecasts on identical records. Z3 4.13.3.0 returned `unsat unsat unsat sat unsat` for a phase-match violation, geometric-pair hazard-band overlap, equal-total-pair hazard-band overlap, the hidden-branch witness, and a legal contact with no fresh sink. For the hazard checks, use the analytic bounds p ≤ -log(1-p) ≤ p/(1-p) for 0 < p < 1 and the stated rational values of p=b². Z3 verifies the inequalities under those bounds. Finite-cohort survival and hazard errors are separately scored by the simulation.

The archive contains the issued public observations, blind forecasts, opened vault, per-route errors, per-pair verdicts, and sources. Use Python 3.12.16 and NumPy 2.3.5. From a clean extraction:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for f in public.json vault.json forecasts.json score.json; do
    cmp "issued/$f" "replay/$f" || exit 1
done
lean RamseyDecay.lean
python3 verify_z3.py
```
