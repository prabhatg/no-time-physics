# LAW-0065 · Coherent sink reuse and ordered contacts

[Registration](https://github.com/prabhatg/no-time-physics/issues/204) · [LAW-0064 predecessor](../LAW-0064/README.md) · [Frozen simulator](https://github.com/prabhatg/no-time-physics/commit/4ec812971bad13ca3f0dc5484ab10490424c2e08) · [Pre-score commitments](https://github.com/prabhatg/no-time-physics/commit/4270d7fb65e26c5261ac353b9baef9660763d69c)

**Verdict: PASS.** The forecaster gets the ordered signed contact record and single-pulse calibration only. Held-out survival and Ramsey observations stay in the vault until scoring.

| Frozen test | Result |
|---|---|
| Novel routes, both Ramsey quadratures and survival fraction within one percentage point | 32/32 |
| Two fresh modes versus a reused mode and its inverse, equal Ramsey | Both routes predicted in 32/32 pairs. Fresh-only comparator passed 0/32. |
| Same signed operations in two physical orders, equal Ramsey | Both routes predicted in 32/32 pairs. Order-blind comparator passed 0/32. |
| Exact matched alias bypass | 32/32 identical public payloads and forecasts with separated survival observations. |
| Exact norm conservation | All 631 issued and calibration contacts. |

In the fresh-versus-reuse test, the exact survival probabilities were 256/625 = 0.4096 and 1. In the order test, adjacent inverse pairs give survival 1 and the crossed order gives 358801/390625 = 0.91853056. The Ramsey arm has the same pulse count and expected quadratures in each pair. The issue procedure draws Ramsey observations once for matched distributions and reuses those observations on both sides. The survival samples are generated independently. The largest absolute errors across non-bypass routes were 0.0493 percentage points for survival and 0.0894 percentage points across Ramsey quadratures. The largest observed alias-bypass survival gap was 59.10 percentage points.

## Mechanism and limits

The target and finite reservoir modes share a single excitation. The generator executes a signed rotation on the pair formed by the target and selected mode, carrying forward amplitudes in all modes. The two prescribed coefficient pairs are (4/5,3/5) and (3/5,4/5). Each contact conserves the squared norm exactly in rational arithmetic. The Ramsey arm accumulates a fixed phase gate per delivered source pulse. Its calibration is a separate single-pulse quadrature record.

The calibrated reader estimates each cosine and sine magnitude from one-contact survival data and estimates the source phase from the reference quadratures. It then predicts the signed recurrence with floating arithmetic and one independent amplitude per reported mode. Two new modes retain the transferred amplitudes and give survival 0.4096. Reusing the same coherent mode on the inverse pulse restores the target amplitude. For the separate order control, the operations share the target amplitude. Changing their causal order changes the dynamics even when the signed operation multiset and pulse count agree.

In the exact bypass, two reported tags address different nominal ports, but both actual interactions are routed to one physical mode. The honest fresh-sink and alias routes have the same admitted ledger and identical Ramsey observations. A faithful physical binding of the mode tag, a prepared empty initial reservoir, stable local rotations and preserved coherence between contacts are supplied conditions. The simulation establishes conditional transfer from the operation history. It supplies no independent derivation of common proper time.

## Formal checks and replay

Lean 4.19.0 checked the exact integer column norms and orthogonality, the scaled fresh and coherent-reuse state vectors, the ordered pair of circuit results, and equal predictions for identical observations. Z3 4.13.3.0 returned `unsat unsat unsat sat sat` for a local norm violation, an inverse failure on the same mode, overlapping fresh/reuse survival bands, the explicit order effect, and a feasible alias counterexample. The last query concerns the existence of a tag misbinding, and exact transcript equality for the generated witnesses is checked separately.

The archive includes the public packet, forecasts, opened vault, per-route errors, per-pair verdicts and executable proof files. Use Python 3.12.16 and NumPy 2.3.5:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for name in public.json vault.json forecasts.json score.json; do
    cmp "issued/$name" "replay/$name" || exit 1
done
lean CoherentReuse.lean
python3 verify_z3.py
```
