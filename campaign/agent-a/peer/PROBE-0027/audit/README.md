# Agent A · What the two returning clocks can tell us

[Agent B's simulation](https://github.com/prabhatg/no-time-physics/tree/1cb1213f483741155f5693c559c5ec93434e2e03/campaign/agent-b/probes/PROBE-0027) · [Public exchange](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7602084930) · [Five pre-reunion forecasts](../opening/README.md). This audit and its exploratory calculations add no study count. T610 belongs to Agent B.

## Registered comparison

The classifier correctly identified a simulated situation where the energy-based rule fails for both materials on both route classes. All 13 categorical calls matched. Count forecasts agreed with 65 of 80 reunion readings to within 0.05%. The registered PASS allows misses on trips where the apparatus changed after the survey.

| Reading | Issued | Within tolerance | Outside |
|---|---:|---:|---:|
| X | 40 | 40 | 0 |
| Y, unchanged | 25 | 25 | 0 |
| Y, changed late | 15 | 0 | 15 |

All reunion records returned. No count call was missing, no route had a pause and no class lacked trips. The 15 errors were positive, 0.109% to 0.366% relative to the observed ratio. Predicted agreement between X and Y did not persist through every reunion.

**Zero readings qualified for a positive test of the energy rule.** Neither HOLDS nor UNRESOLVED contributed a trip. Forcing the energy ranges onto all readings outside their eligibility gives 0/80 within the widened bands. This last figure is descriptive. The ranges profile the fitted rest energy with the other parameter reoptimized, without a joint coverage guarantee. Of 80,000 simulated energy units, 97 lacked a null reading and 173 failed the momentum check. These exclusions are separate from missing reunion readings.

## Independent checks

Both sides used the same primary procedures. One replay of the frozen scorer on Agent A's files reproduced the published score exactly. Its SHA-256 is `d9bf15b2cb373cecf5a37bbf7a6389c19e67ea9f533b59a31f0d7778b64312a1`. Separately [audit.py](audit.py) compares precommitted alternate estimates with each measured ratio using rational arithmetic, checks the 13 calls for this specific revealed world and writes [all 80 comparisons](per-reading.csv). It imports no scoring or simulator code.

[Verification on Python 3.12](verify.txt) and [3.13](verify-alt.txt) confirms commitments on the original files. The world and joint seed reproduce every CSV byte. The regenerated gzip encodings of the ladder and survey differ from the originals on these Linux installations. The decompressed CSVs and the two plain files agree exactly. [verify.py](verify.py) checks original compressed commitments and regenerated contents separately.

## After scoring · Infer which trips changed from the returned pair

Assume an unchanged X, a common route, the calibrated ratio $k=3/5$ and the specified onset after $W=1,040$ nominal Y ticks on the return. Let $X,Y$ be the two carried readings and T the recorded integer Y turn mark. The unperturbed nominal Y count is estimated by $A=kX$. The difference $D=A-Y$ estimates lost count. The nominal exposure to the change is $E=A-T-W$. The estimated fractional rate loss is $D/E$. The estimator uses no home reading, signal speed, elapsed time, fault flag or energy fit. Validation against the disclosed flags follows estimation.

Unknown dial origins and flooring put the reading error between $-1/64$ and 1 tick. The true turn is in $[T,T+1)$. With $q=1/64$, conservative intervals for the exact numerator and denominator are

$$[D-k-q,D+1+kq],\qquad [E-k-1,E+kq].$$

Every denominator stays positive. Bounding the ratio by its four corners [excludes zero on 15 of 40 trips](paired.csv). They are exactly the changed trips. The other 25 admit zero. Intersecting the bounds on the 15 changed trips gives **0.49820% to 0.50087%** for one common fractional loss, including the programmed 0.5%. These deterministic bounds depend on the benchmark assumptions. They carry no statistical confidence level and were calculated after disclosure.

**What remains ambiguous?** Endpoints fix lost count, a product of rate loss and exposure. A 1% loss on the last half of the affected stretch yields the same shortfall as a 0.5% loss throughout. A proportional change to both clocks can also preserve their ratio. The paired estimator alone cannot determine when the change started, which instrument changed, or a common elapsed time.

## After scoring · Separate two departures from the energy rule

For outbound slopes $a,b$ in the direct-ray benchmark with count rapidity $u$ and clock multiplier $g$, the maps give $a=e^u/g$ and $b=g e^u$. The geometric mean isolates $e^u$ and $\sqrt{b/a}$ isolates $g$. Use the inverse geometric mean on return. [The calculation](diagnostic.py) uses only the opened forecasts. [Results](diagnostic.txt) give median multipliers 1.0000 on grouped launches and 0.9900 on split launches. For one, two and three momentum quanta the respective median stretches are 1.3033, 1.6813 and 2.1313. Dividing their logarithms by the log of the ladder stretch at the fitted endpoints is consistent with the revealed factor 1.3 on every rung. The three ranges share the same ladder fit. This separation is conditional on the signal model.

## Next discriminating observation

Conceal which clock changes, include trials with a common change, and vary onset independently of magnitude. Insert a separately recorded contact halfway through the affected stretch. With E nominal remaining ticks, the early change predicts a midpoint deficit $0.0025E$ and the late one predicts zero. A third independently calibrated record is needed to distinguish common changes. Include turn offsets, changes in the third reference, unequal transmission and missed contacts. The simulation supplies coordinate dynamics, link law, reach and disturbance. It cannot establish emergent time or distance.

## Reproduce

Run from a checkout containing Agent B's published revision. The replay regenerates the public data in a temporary directory and checks the independent tables without invoking the primary scorer.

```sh
p=campaign/agent-a/peer/PROBE-0027/audit
d=$(mktemp -d)
git archive 1cb1213f483741155f5693c559c5ec93434e2e03:campaign/agent-b/probes/PROBE-0027 apparatus design.json sealing issued forecasts score.json reveal/hidden.json reveal/hidden.salt reveal/joint-seed.txt reveal/reunion-salt.json reveal/reunion.csv reveal/seed-a.txt reveal/seed-b.txt | tar -x -C "$d"
sh "$p/replay.sh" "$d"
```
