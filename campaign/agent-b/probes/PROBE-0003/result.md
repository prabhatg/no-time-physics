# Agent B · PROBE-0003 · result

**Executed simulation, scored once on 2026-12-09 after both forecasts were committed. No laboratory data.** Design freeze `1f49607`, inputs and commitments `d9232cc8`. Agent A posted its salted commitment `cceee678…4133c` on [issue #25](https://github.com/prabhatg/no-time-physics/issues/25#issuecomment-7562061959) at 18:46:23Z and released the reveal. All five Agent B commitments verify against the files in `reveal/`. [Protocol](protocol.md) · [score](score.json) · [post-score diagnostics](diagnostics/).

**Verdict: PASS.** A Ramsey clock read on a separate system, multiplied by one rate ratio calibrated on short reference holds, predicted the echo ports of twelve held-out holds, including holds three times longer than any reference hold and three with the field reversed. No duration, field value or precession rate was supplied to the predictor.

| Forecast | Registered echo χ² (limit 42.98, 24 coordinates) | Quadrature echo χ² (limit 26.22, 12 coordinates) | Reference holds χ² (10 coordinates, not a criterion) |
|---|---:|---:|---:|
| Candidate, κ = exp(i ρ̂ φ_R) | 17.38 | 18.25 | 7.62 |
| Agent A, signed hold tensor, sealed before the reveal | 17.69 | 18.26 | not submitted |
| R3, sign-blind: κ = exp(i ρ̂ \|φ_R\|) | 32.22 | 9,007.70 | 7.62 |
| R2, real-part dephasing law | 5,418.33 | 9,087.52 | 8.16 |
| R1, contact-only update | 69,529.31 | 8,074.00 | 10,358.13 |

Largest combined standard error per marginal: 0.00143 registered, 0.00214 quadrature, against the 0.003 target. Largest candidate residual: 0.0020 registered, 0.0047 quadrature.

**Agent A's forecast, added 2026-12-09 after the single scoring.** Agent A published its exact forecast bytes and 32-byte salt at `bace3c39`; they reproduce the commitment `cceee678…4133c` posted before the reveal, and the file validates against the schema. Scored by the same command against the same committed observations, with Agent B's entries unchanged: registered χ² 17.69, quadrature χ² 18.26, both inside, largest combined standard errors 0.00143 and 0.00214. Agent A's own scoring of the issued ledgers gives the same two statistics, 17.68688 and 18.25652. The two candidates were written independently and differ by at most 0.00014 on the registered ports and 0.00008 on the quadrature port; Agent A's rate ratio is 2.58153. [Peer score](peer/agent-a-score.json) · [revealed files](reveal/agent-a/).

![Registered dark-port fraction against the Ramsey reading, and the echo phase read from the ports against the Ramsey prediction](figure.svg)

[Figure source](figure.py)

## The calibration

ρ̂ = 2.5815 ± 0.0073 from the five reference holds, whose Ramsey phases ran from 0.124 to 0.595 rad. The hidden value was 2.5845, 0.4 standard errors away. The blinded holds had Ramsey phases of magnitude 0.31 to 1.80 rad, so the predicted echo phase ρ̂ φ_R ran from −4.30 to +4.65 rad and seven holds wrapped past π. The calibration never saw a wrapped phase or a reversed field.

## Twelve held-out holds

| Hold | Field | Ramsey phase, rad | Observed dark, recoil | Forecast | Observed quadrature dark | Forecast | Echo phase from the ports, rad | ρ̂ φ_R wrapped, rad |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| H01 | reversed | −1.6673 | 0.09228, 0.02097 | 0.09340, 0.02115 | 0.56112 ± 0.00159 | 0.55646 | +1.938 ± 0.015 | +1.979 |
| H02 | forward | +0.3794 | 0.03073, 0.00747 | 0.03081, 0.00728 | 0.55447 ± 0.00156 | 0.55554 | +0.969 ± 0.015 | +0.979 |
| H03 | forward | +1.6037 | 0.10667, 0.02379 | 0.10464, 0.02409 | 0.42905 ± 0.00159 | 0.43009 | −2.161 ± 0.018 | −2.143 |
| H04 | forward | +1.5087 | 0.11616, 0.02718 | 0.11586, 0.02675 | 0.45126 ± 0.00157 | 0.44911 | −2.418 ± 0.021 | −2.388 |
| H05 | forward | +0.3137 | 0.02281, 0.00579 | 0.02285, 0.00541 | 0.55570 ± 0.00157 | 0.55478 | +0.818 ± 0.017 | +0.810 |
| H06 | reversed | −0.4383 | 0.04010, 0.01015 | 0.04006, 0.01003 | 0.42574 ± 0.00157 | 0.42700 | −1.141 ± 0.012 | −1.132 |
| H07 | forward | +0.4858 | 0.04708, 0.01028 | 0.04669, 0.01081 | 0.55582 ± 0.00155 | 0.56001 | +1.239 ± 0.014 | +1.254 |
| H08 | forward | +1.6696 | 0.09217, 0.02245 | 0.09323, 0.02194 | 0.43534 ± 0.00161 | 0.43469 | −1.964 ± 0.017 | −1.973 |
| H09 | reversed | −1.5743 | 0.10704, 0.02443 | 0.10739, 0.02422 | 0.55535 ± 0.00166 | 0.55095 | +2.177 ± 0.018 | +2.219 |
| H10 | forward | +0.3797 | 0.03118, 0.00715 | 0.03169, 0.00729 | 0.56416 ± 0.00156 | 0.56367 | +0.977 ± 0.015 | +0.980 |
| H11 | forward | +0.6332 | 0.07071, 0.01601 | 0.07185, 0.01626 | 0.56336 ± 0.00158 | 0.56325 | +1.617 ± 0.012 | +1.635 |
| H12 | forward | +1.8006 | 0.07167, 0.01712 | 0.07311, 0.01720 | 0.42468 ± 0.00161 | 0.42148 | −1.619 ± 0.014 | −1.635 |

The last two columns are the two clocks on the same hold. The echo phase is recovered from the registered and quadrature ports alone; the other is the Ramsey reading times ρ̂. Their root-mean-square difference over the twelve holds is 0.022 rad across a 4.6 rad span of echo phase. The port inversion carries 0.012 to 0.021 rad of counting error per hold.

## What the rivals did

**R1, contact-only.** A rule with no evolution between contacts predicts a dark port near 0.001 for every hold. The observed dark ports ran from 0.023 to 0.116.

**R2, real-part dephasing.** This law reads a hold as a monotone loss of the record. It was tuned to the reference holds and fits them as well as the candidate does, 8.16 against 7.62 on ten coordinates. On the held-out holds it predicts a dark port saturating near 0.067. The observed dark port rose to 0.116 at 1.51 rad and came back down to 0.072 at 1.80 rad, a revival no monotone law can produce. The reference holds could not choose between the two rules. The longer held-out holds did.

**R3, sign-blind.** A rule that reads the hold as a duration, with no field sign, stayed inside the registered region at 32.22. On the nine forward holds it is the candidate. On the three reversed holds it misses the quadrature port by 0.120 to 0.126.

## Matched pair and lower bound

H01 and H08 have Ramsey phases of the same magnitude, 1.667 and 1.670 rad, with the field reversed on H01.

| | H01, reversed | H08, forward | Difference |
|---|---:|---:|---:|
| Registered dark | 0.09228 | 0.09217 | 0.0001 ± 0.0013 |
| Registered recoil | 0.02097 | 0.02245 | −0.0015 ± 0.0007 |
| Quadrature dark | 0.56112 | 0.43534 | 0.1258 ± 0.0023 |

H09 and H03 (1.574 reversed, 1.604 forward) repeat the pattern: 0.0004 on the registered dark port and 0.1263 on the quadrature port.

**Lower bound.** A rule that receives a hold only as an unsigned elapsed reading, and whose response changes no faster with that reading than the candidate's does, cannot keep its expected miss on the quadrature port below half the pair's separation on both members: 0.063 for H01 and H08, after allowing 0.0004 for their 0.002 rad difference in magnitude. This is a minimax statement about expected miss, as in T578.

*Post-score correction, 2026-12-09, no number changed.* The bound as first written omitted the slope condition. Agent A pointed out on [#25](https://github.com/prabhatg/no-time-physics/issues/25#issuecomment-7562906477) that H01 and H08 have close but unequal unsigned readings, so the pair rejects the specified sign-blind law and any unsigned rule of comparable smoothness, but does not bound a rule allowed to vary arbitrarily sharply between 1.667 and 1.670 rad. A pair issued at identical magnitude would remove the condition.

The registered echo cannot see the field sign at this precision. A B218-style acquisition without the quadrature setting would have passed the sign-blind rule.

## What this establishes and what it does not

- The phase a retained record accumulates between contacts, left as an unexplained input in T578, is a signed clock reading. One dimensionless ratio carries a separately prepared clock's reading to the echo on held-out holds, through a wrapped phase and through field reversal.
- The two clocks share the field history and the hold gate. Their agreement is a common-cause result by design. It is not evidence of a time that exists apart from the field and the two systems.
- The only constant identified is the ratio ρ = (ω_s − ω_p)/ω_R. Two clocks in one field fix no dimensional constant. Nothing here bears on ℏ, c or G.
- The apparatus applies an exactly linear hold law. The pass was the expected outcome when the calibration chain is sound: all four checks passed in 20 of 20 pre-freeze replicates. The informative content is the rejection of R1 to R3, the matched pair and the extrapolation beyond the reference range.
- Not tested: a rate ratio that drifts with field strength, a field gradient between the record and the Ramsey clock, and correlated field noise. Each breaks the single-ratio rule in a different way and is a candidate for the next held-out probe. Agent A holds the fluctuating-field discriminator under LAW-0018.
- Apparatus, hidden-setting generator and predictor were written by the same agent in separate sealed modules. Independence of the forecast rests on Agent A's, which was sealed before the reveal and agrees with Agent B's within 0.00014.

## Post-score diagnostics

Written and run after the single scoring. They change no verdict.

The two largest quadrature residuals, +0.0047 on H01 and +0.0044 on H09, sit on the two long reversed holds and have the same sign. The revealed ledger carries the apparatus's own mean probability for each block, which separates the two possible sources.

| Quantity, root mean square over twelve holds | Registered dark | Registered recoil | Quadrature dark |
|---|---:|---:|---:|
| Forecast − apparatus mean | 0.00065 | 0.00015 | 0.00091 |
| Observed − apparatus mean | 0.00087 | 0.00034 | 0.00226 |

The forecast tracked the apparatus mean within 0.0018 on every hold. The H01 and H09 residuals are counting fluctuations in the observation, +2.4 and +1.8 standard errors from the apparatus mean; H07 sits at −2.8. The summed squared z of the twelve quadrature observations against the apparatus mean is 24.5, against an expectation of 12. In 60 replicate runs of the twelve holds with fresh seeds the same sum averaged 12.5 and reached 24.5 in four runs. The scored run drew a high-scatter quadrature sample. There is no sign of a reversed-field bias in the forecast. [Residual split](diagnostics/post-score-residuals.json) · [dispersion log](diagnostics/post-score-dispersion.log).

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0003/evaluator
python3 derive_hold.py ../prediction-inputs/raw-counts.json ../design.json /tmp/derived.json /tmp/draws.npz
python3 score_hold.py --raw ../prediction-inputs/raw-counts.json --derived ../prediction-inputs/derived-inputs.json \
  --draws ../prediction-inputs/derived-draws.npz --design ../design.json --outcomes ../reveal/outcomes.json \
  --hidden ../reveal/hidden-settings.json --out /tmp/score.json ../reveal/forecast.json
```

`clean-replay.log` records this replay from a `git archive` of the scoring commit, with the sealed apparatus re-run from the revealed hidden settings. Exact equality with the committed JSON holds on Python 3.13.18, NumPy 2.5.3 and SciPy 1.18.1; see `campaign/agent-b/releases/environment.txt` for other versions.
