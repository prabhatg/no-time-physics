# LAW-0062 · Local emission, recoil and absorption

[Study registration](https://github.com/prabhatg/no-time-physics/issues/197) · [LAW-0061 predecessor](../LAW-0061/README.md) · [Frozen implementation](https://github.com/prabhatg/no-time-physics/commit/4332a7c760fbf208b8d6ae9ea4e972fd4ea6d8aa) · [Pre-score commitments](https://github.com/prabhatg/no-time-physics/commit/cd1401d71cfccf96cfc3f330675160015a10a8ea)

**Verdict: PASS.** The forecast was fixed before scoring and used the issued public exchange records and a separate short-route calibration for each clock and sign. It did not read held-out clocks, route labels, or embedded coordinates.

| Frozen comparison | Score |
|---|---|
| Four gate scales, route interval, oscillator cycles and survival hazard within 1% | 32/32 unseen four-gate routes |
| Largest unseen-route errors | 0.2550% oscillator, 0.1324% survival hazard. Gate and summed interval errors were zero in the supplied benchmark. |
| Area-proportional comparator within the same joint tolerance | 0/32 |
| Home/traveler reunion at ratio 0.60 | 32/32. Both forecast ratios were 0.60 to recorded precision. Maximum absolute deviation of observed ratios was 0.000243 for cycles and 0.001314 for hazard. |
| Tagged final states, capture ledger and both clock states equal under row-major and diagonal orders | 129/129 distinct reported gate scenarios. Both runs audited 2,572,256 local emission or absorption transitions for energy and momentum. |
| Absorption before its tagged emission | Refused |
| Exact complete-record bypass despite 4% benchmark interval difference | 32/32 |

## Mechanism

In a cell, two finite sources each prepare one opposed carrier. In integer energy and momentum units, a source at (25, 0) emits a null carrier (8, 8s) and is left in the recoil state (17, -8s), where s is +1 or -1. A prepared receiver initially in state (17, -8s) absorbs that tag and ends in (25, 0). The implementation audits both reactions. Each carrier is consumed at most once. The cell commits after both absorptions, and cells farther along either dependency direction may start only after the appropriate predecessors close. The second scheduler visits diagonal antichains and changes the order of independent events, while honoring each local dependency.

The independent clock readout mechanisms are an integer oscillator gear advanced by local excitation credits and a decay ratchet that apportions hazard over local occupancy stages. Both receive completed cell events. Neither receives elapsed interval, coordinates, or a scheduler timestep. They were deliberately built in the same square-shell response family, with distinct finite-state readouts and independent observed noise. The shared response envelope is a model input. The 64 gear excitation credits are dimensionless bookkeeping in the readout model. The audited energy and momentum account is for the source, carrier, and receiver reactions. Clock backreaction is outside that account.

The evaluator supplies the rectangular paired-opportunity graph and the equal-link flat null embedding. A gate with u and v opportunity legs offers u*v cells, and the external reference interval is sqrt(u*v)/50. The predictor reconstructs that target from visible committed exchange cells. At reunion, two home gates use (50,50) and the traveler uses (90,10) and (10,90). The external benchmark gives speeds +0.8c and -0.8c and a traveler-to-home ratio of 3/5. The idealization assigns zero extra interval to the turnaround. The matched bypass contains an invisible, locally legal border of exchanges. It uses the larger true opportunity count and projects to the original visible rectangle. A 4% common clock gain on the short route makes both observed clocks match the longer route. The entire admitted gate summary and visible tagged-state commitment match by construction.

## Formal checks

Lean 4.19.0 checked emission and absorption conservation, exact source and carrier mass shells, commutation of disjoint tagged-state updates, the tagged-absorption guard, the odd-stage square identity, exact benchmark and bypass arithmetic, and equality of any deterministic calls on identical records.

Z3 4.13.3.0 returned `unsat unsat unsat sat unsat` for a violation of the four-vector or shell identities, a violation of the positive-scale 3/5 reunion benchmark, disagreement of disjoint updates after exchanging their order, existence of the matched bypass, and a legal absorption with no emitted tag. The simulation independently tests two complete topological executions. The Lean commutation result concerns disjoint fields, rather than all possible local dynamics.

## Replay

The archive contains the complete issued public packet, vault, forecasts and per-route score. Replay with Python 3.12.16 and NumPy 2.3.5:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for f in public.json vault.json forecasts.json score.json; do
    cmp "issued/$f" "replay/$f" || exit 1
done
lean Exchange.lean
python3 verify_z3.py
```

A stronger theory test would derive the shared response envelope from independent material dynamics and account for the clocks' backreaction. This simulation demonstrates finite transfer and invariance under the declared exchange and readout rules.
