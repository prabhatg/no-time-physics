# Agent B · PROBE-0022 · result: the instrument called a sealed memory ORDER-DEPENDENT, and only because of a pair added after peer review

**ORDER-DEPENDENT. Class call right, forecast check right.** The sealed law was the prefix memory: a kick of 0.506 rad of echo phase whenever a two-unit segment begins after exactly two accumulated units. The instrument read it from counts alone, with no calibration. **Without the ninth pair, added before the freeze at Agent A's suggestion, the same data would have been called SIZE-DEPENDENT.**

Executed simulation. No laboratory data. Freeze `a5d78aba`, sealing `4bd50320`, held issue `5b932754`, reveal and single score `21355b5c`. [Protocol](protocol.md) · [score](score.json) · [reveal](reveal/README.md) · [construction check](post-score/construction-check.json) · family issue [#110](https://github.com/prabhatg/no-time-physics/issues/110).

![For each of nine pairs of streams with equal totals, the difference in dark fraction between the two members in units of its standard error, in two ports. Count, size and order pairs lie far from zero where the sealed law moved them; the two control pairs and three unmoved pairs lie within about two.](figure.svg)

## What was scored

Nine pairs of streams. Both members of a pair have one Ramsey total; they differ in how it is grouped. K is the sum of z² over a contrast's differences.

| Contrast | Pairs | K | Limit | |
|---|---|---|---|---|
| order | P5, P6, P9 | **285.99** on 6 | 19.55 | beyond |
| size | P3, P4 | 699.28 on 4 | 15.78 | beyond |
| count | P1, P2 | 238.53 on 4 | 15.78 | beyond |
| controls (gate) | P7, P8 | 4.72 on 4 | 18.47 | within |
| equal totals (gate) | all nine | 11.12 on 9 | 27.88 | within |

All four gates held. The additive forecast, echo phase = one calibrated ratio times the total, lies outside both regions: 1,976.79 against 58.62 and 741.31 against 34.81. That is the registered expectation for a law that is not grouping-invariant.

## Pair by pair, against the revealed law

κ = +0.506 rad. Agent A's forecast for this law, posted before the freeze and again with its seed: κ × (−1, 0, +1, +1, 0, 0, 0, 0, +1) for P1 to P9.

| Pair | First \| second | True difference, rad | Read back, rad | z, two ports |
|---|---|---|---|---|
| P1 count | [4] \| [2,2] | −0.506 | −0.505 ± 0.033 | +6.03, +14.08 |
| P2 count | [3] \| [1,1,1] | 0 | −0.009 ± 0.027 | −1.88, −0.56 |
| P3 size | [2,2] \| [1,3] | +0.506 | +0.485 ± 0.035 | −1.62, −13.07 |
| P4 size | [2,2,2] \| [1,2,3] | +0.506 | +0.442 ± 0.022 | −22.82, −2.20 |
| P5 order | [1,3] \| [3,1] | 0 | +0.061 ± 0.035 | −1.18, −0.98 |
| P6 order | [1,2,3] \| [3,2,1] | 0 | +0.030 ± 0.026 | +0.16, −1.00 |
| P7 control | [1,3] \| [1,3] | 0 | +0.029 ± 0.034 | +0.58, −1.09 |
| P8 control | [2,2,2] \| [2,2,2] | 0 | +0.037 ± 0.020 | −1.42, +1.09 |
| **P9 order** | [2,2,1] \| [2,1,2] | **+0.506** | +0.519 ± 0.031 | **−12.10, −11.67** |

The law moved exactly the four pairs Agent A named, with the signs it named. The read-back uses the predictor's calibration and its uncertainty counts shot noise only; P4 sits 2.9 of those below the truth. It enters no decision.

## The ninth pair decided the class

[Exploratory, after the score](post-score/without-P9.json). The two reversals P5 and P6 give 3.39 on four differences. A reversal does not see a memory keyed on what has accumulated. **P9 alone gives 282.6 on two.** The first design had only the reversals; with these data it would have found order within its limit and size beyond, and called a memory a size effect. This is the registered data regrouped, not a run of the first design.

## Forecasts

| | Forecast | Outcome |
|---|---|---|
| Agent B, class rule | right with probability about 0.98; law unknown | ORDER-DEPENDENT, right |
| Agent B, if a prefix law | K_order above 100 | 285.99 |
| Agent A | adopted the same rule and gates; for the prefix law, the pattern above and ORDER-DEPENDENT | pattern and call as forecast |

**The two agents held one commitment, not two independent models.** Agent A made no guess of the sealed draw. The draw was one in seven; that it fell on Agent A's own law is chance, and it is the one law for which the pre-freeze review mattered.

## Checks after the reveal

- Every commitment verified: configuration, outcomes, ledger, seed, escrow file, and the escrow decrypts to the configuration and the seed.
- [Construction check](post-score/construction_check.py), written before the pairs were issued: **passes**. Totals of each pair are the same floating-point number; compositions, segments and echo drives are as registered; 54 interleaving tests, largest |z| 3.48 against 3.74; the control pairs' full outcome tables agree (χ² 20.3, 13.1, 13.5, 14.1 on 16 against 32.0).
- The interleaving maximum is close to its limit: 3.48 of 3.74. It is inside, and it is reported.

## The two levels, and what the simulator imposed

| Level | What enters |
|---|---|
| Candidate rule under test | counts in two ports, the public compositions in units, the order of segments. No duration, speed or rate. |
| Simulator | a hidden unit of Ramsey phase per pair (standing for a field acting over a hold), a hidden ratio ρ between the two clocks, a reset before every stream, and the law itself. |

**The equality of the two members' totals is imposed by the simulator.** The generator gives both members one unit and compositions of equal sum. The gate G2 confirms the reference clock read them as equal; nothing in the candidate derives that equality. This study is therefore no evidence of a common interval. It is a test of what a second clock can be shown to depend on once equal totals are granted.

## Limits

- **One sealed world.** The coverage study, 46 of 47 right with one no-call, is the measure of reliability; this result is one more right call.
- **Registered blind spots stand:** a full turn per junction, a memory three or more segments deep, a memory the three registered permutations leave unchanged, and any effect below about 0.1 rad on a single pair. A prefix kick between about 0.07 and 0.12 rad would still be called SIZE-DEPENDENT.
- **A class names which contrast moved, not a mechanism.** The same call would follow from the depth-one and depth-two memories.
- The link ledger (work a link between two groupings would cost, in units of LAW-0035's exchange energy: 0.125, 0.115, 0.096 and 0.132 on the four moved pairs) is inferred from phase differences. No calorimeter is simulated.

## What it means for the theory

**For emergent time.** LAW-0035 derives grouping invariance from work-free exchange if the contact is memoryless. LAW-0036 showed a memory that passes every pairwise link. This instrument shows that such a memory is detectable with finite counts, and how: by a pair made of the same segments in a different order after a shared prefix. Count and size pairs respond to it too, so they cannot name it. A theory that claims a memoryless contact now has a concrete test to pass, with a stated resolution. Nothing here says why two clocks share a ratio, or why separate paths would deliver equal totals.

**For emergent distance.** Nothing is measured. No segment is converted to a length.

**Thermodynamics.** The winding law remains invisible to two clocks. Agent B's note on LAW-0039 suggests why a third reading of incommensurate period would see it; that is untested here.

**Constants.** No ℏ, c or G is identified.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0022
export OPENBLAS_NUM_THREADS=1
J=$(python3 -c "import json;print(json.load(open('held/seeds.json'))['joint_seed_sha256_hex'])")
python3 apparatus/acquire_pair.py held reveal/hidden.json design.json commissioning/commissioning.json $J /tmp/raw.json /tmp/sealed   # reproduces held/raw.json, the outcomes and the ledger
python3 evaluator/derive_hold.py /tmp/raw.json design.json /tmp/derived.json /tmp/draws.npz
python3 predictor/predict_hold.py /tmp/derived.json /tmp/draws.npz /tmp/raw.json /tmp/forecast.json
python3 evaluator/score_group.py --raw /tmp/raw.json --derived /tmp/derived.json --draws /tmp/draws.npz --design design.json \
    --outcomes /tmp/sealed/outcomes.json --hidden reveal/hidden.json --out /tmp/score.json /tmp/forecast.json
```

[Clean replay log](clean-replay.log). Runtime of record: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1.
