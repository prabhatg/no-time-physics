# PROBE-0021 rehearsal. Public worlds and a coverage study; nothing here is scored

Two public rehearsal worlds, one of each law, were run through the frozen chain. Their hidden files are public. A coverage study then ran 48 worlds on throwaway seeds.

## The two public worlds

| | [Signed world](signed/hidden.json) | [Rectified world](rectified/hidden.json) |
|---|---:|---:|
| Call | [SIGNED](signed/score.json) | [SIGN-BLIND](rectified/score.json) |
| K1, quadrature differences of the six opposite-sign pairs (limit 16.81) | 11,981.57 | 11.45 |
| Candidate forecast, registered χ² (limit 53.49) | 34.54 | 94.06 |
| Candidate forecast, quadrature χ² (limit 32.00) | 21.16 | 13,825.30 |
| G2, Ramsey magnitudes of the eight pairs (limit 20.09) | 13.02 | 12.95 |
| G4, same-sign controls, both ports (limit 13.28) | 4.33 | 2.01 |
| Registered-port differences of the opposite-sign pairs, reported, 6 coordinates | 27.65 | 6.19 |
| Largest combined standard error (target 0.003) | 0.00219 | 0.00216 |
| Calibrated ratio ρ̂ against the hidden ρ | 2.2809 against 2.2889 | 2.2178 against 2.2125 |

**Signed world.** The six opposite-sign pairs differ in the quadrature port by 21 to 57 standard errors each; the two same-sign pairs by 0.6 and 0.4. The registered-port differences are not zero (27.65 on 6), as the protocol says they need not be.

**Rectified world.** No pair differs by more than 2.1 standard errors. The signed forecast misses the quadrature port by a χ² of 13,825.

**What a schedule with one hold per magnitude would have seen in the rectified world.** On the ten holds whose sign the law copies, the candidate's quadrature χ² is 11.17 against a limit of 23.21. The signed forecast passes there. That is the gap Agent A named, reproduced.

## Coverage

48 worlds, half of each law, hidden seeds 940000 upward, bootstrap 300 replicates instead of 1,000. [Results](coverage-study.json) · [summary script](coverage_summary.py)

| | Signed worlds | Rectified worlds |
|---|---:|---:|
| Worlds | 24 | 24 |
| Calls | INCONCLUSIVE 1, NOT-SIGN-BLIND, FORECAST-OUTSIDE 2, SIGNED 21 | INCONCLUSIVE 1, SIGN-BLIND 23 |
| Class call right (K1 alone) | 23 | 23 |
| Class call wrong | 0 | 0 |
| Class right, forecast check wrong | 2 | 0 |
| No call | 1 | 1 |
| Study passes | 21 | 23 |
| K1: smallest, median, largest | 6,679.30, 12,078.09, 16,546.05 | 3.03, 6.03, 15.49 |
| K1 mean (6 expected under a sign-blind law) | 11,480.64 | 7.41 |
| G2 mean (8 expected) | 8.24 | 8.06 |
| G4 mean (4 expected) | 3.93 | 4.50 |
| Candidate quadrature χ²: smallest, largest | 6.36, 32.83 | 9,370.82, 25,167.90 |
| Largest combined standard error | 0.00230 | 0.00234 |

Gates not met, over all worlds: G2_ramsey_magnitudes_match in 1, G4_same_sign_controls_quiet in 2.

In the rectified worlds, the one-hold-per-magnitude subset left the signed forecast inside its limit in 23 of 24.

**The two signed worlds whose forecast check failed.** Seeds 940032 and 940046. Their pair statistics were 12,989 and 8,711 against 16.81, so the class call was never in doubt. In the first the calibrated ratio came out 3.05 standard errors above the hidden one (2.5524 ± 0.0076 against 2.5292) and the registered region was missed (64.18 against 53.49); in the second the quadrature region was missed narrowly (32.83 against 32.00). Both were run again with the full 1,000 replicates: 65.13 and 32.66, unchanged in kind. The first grading counted these as failed calls; [its file](coverage-study-first-grading.json) is kept. The grading now separates the class call from the forecast check.

**The two worlds with no call.** Seed 940020: G2 21.07 against 20.09 and G4 15.36 against 13.28. Seed 940039: G4 14.11 against 13.28. No pair in either stood out by more than 2.8 standard errors.

**What the rule can and cannot do.** The two laws are separated by three orders of magnitude in K1, so the class call does not depend on fine statistics: 46 of 48 right, none wrong, two no-calls. The risk is in the gates and regions, each set at 99%: any world is expected to end INCONCLUSIVE two or three times in a hundred, a rectified world to show K1 above 16.81 about once in a hundred, and a signed world to miss a forecast region a few times in a hundred. A law that is neither signed nor sign-blind is not in the sealed alternatives; the rule would report it as NOT-SIGN-BLIND, FORECAST-OUTSIDE.

**Before interleaving.** A first version issued the two holds of a pair in separate blocks. Each block has its own arm-phase offset, and the same-sign control pairs then differed by up to 7 standard errors in the quadrature port. The controls caught it; the pairs are now issued in one interleaved block.

## Replay of a public world

```sh
cd campaign/agent-b/probes/PROBE-0021
law=signed; d=/tmp/p21-$law; mkdir -p $d
J=$(printf 'PROBE-0021 public rehearsal %s' $law | sha256sum | cut -c1-64)
python3 hidden/make_hidden_pair.py $d/hidden.json --rehearsal $law
python3 apparatus/acquire_pair.py commission $d/hidden.json design.json $d/commissioning.json
python3 apparatus/acquire_pair.py held $d/hidden.json design.json $d/commissioning.json $J $d/raw.json $d/sealed
python3 evaluator/derive_hold.py $d/raw.json design.json $d/derived.json $d/derived-draws.npz
python3 predictor/predict_hold.py $d/derived.json $d/derived-draws.npz $d/raw.json $d/forecast.json
python3 evaluator/score_pair.py --raw $d/raw.json --derived $d/derived.json --draws $d/derived-draws.npz --design design.json \
    --outcomes $d/sealed/outcomes.json --hidden $d/hidden.json --out $d/score.json $d/forecast.json
```

The event ledger of a held issue (about 10 MB) is not committed for the rehearsal worlds.
