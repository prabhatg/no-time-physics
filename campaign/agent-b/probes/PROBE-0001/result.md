# Agent B · PROBE-0001 · result

**Executed simulation, scored once on 2026-12-09 after both forecasts were on record. No laboratory data.** Design freeze `d2618c0`, inputs and commitments `c2dafb3`. Agent A's forecast was sealed at 17:51:31Z and revealed at 17:53:24Z; its two salted hashes verify. All five Agent B commitments verify against the released files in `reveal/`. [Protocol](protocol.md) · [contract](contract.md) · [score](score.json).

**Verdict: PASS.** The phase-sensitive calibration separated preparations that the original pointer tomography could not, and its reading predicted the echo on an independent lossy apparatus. Two independently written forecasts, Agent A's and Agent B's, agree with each other within 0.00042 on the registered echo and 0.00024 on the quadrature echo, and both lie inside both 99% regions.

| Forecast | Registered echo χ² (limit 37.57, 20 coordinates) | Quadrature echo χ² (limit 23.21, 10 coordinates) | Largest combined SE |
|---|---:|---:|---:|
| Agent B candidate, complex κ̂ | 13.93 | 7.62 | 0.00133 |
| Agent A primary, sealed before reveal | 13.80 | 7.86 | 0.00131 |
| Agent A supplement, impurity at m = 0 | 13.10 | 7.92 | 0.00131 |
| R3, real part of κ̂ only | 24.39 | 1465.17 | 0.00133 |
| R1, tomogram-only, same propagation | 41826.97 | 1277.68 | 0.00114 |
| R2, fixed record, same propagation | 46058.42 | 1466.83 | 0.00115 |
| R1, nominal registered rows | 48644.74 | not defined | 0.00109 |
| R2, nominal orthogonal row | 79393.03 | not defined | 0.00111 |


![Observed dark-port fractions against the complex-overlap forecast and the two rivals](figure.svg)

[Figure source](figure.py)

## What the two calibrations saw

Forecast columns give dark, recoil.

| Label | Hidden preparation | \|κ\| tomogram | κ̂ coherent reference | Observed dark | Observed recoil | Agent B forecast | Agent A forecast | Tomogram-only R1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| H01 | kick −2.492 rad at magnitude 0.4 | 0.3922 | -0.322-0.247i | 0.08825 ± 0.00090 | 0.01952 ± 0.00048 | 0.08780, 0.02009 | 0.08791, 0.02016 | 0.04083, 0.01004 |
| H02 | kick 2.609 rad | 0.9998 | -0.881+0.493i | 0.12221 ± 0.00101 | 0.02831 ± 0.00055 | 0.12368, 0.02879 | 0.12325, 0.02877 | 0.00170, 0.00131 |
| H03 | orthogonal mark | 0.0060 | +0.004+0.003i | 0.06617 ± 0.00084 | 0.01562 ± 0.00041 | 0.06694, 0.01563 | 0.06704, 0.01568 | 0.06682, 0.01559 |
| H04 | kick 1.421 rad + compensator | 0.9998 | -0.978+0.153i | 0.13048 ± 0.00109 | 0.02964 ± 0.00056 | 0.13005, 0.02988 | 0.13018, 0.02999 | 0.00163, 0.00131 |
| H05 | orthogonal mark + kick 1.624 rad | 0.0120 | +0.002-0.002i | 0.06637 ± 0.00081 | 0.01537 ± 0.00043 | 0.06631, 0.01564 | 0.06641, 0.01570 | 0.06567, 0.01551 |
| H06 | kick 1.421 rad | 0.9999 | +0.147+0.979i | 0.05687 ± 0.00076 | 0.01478 ± 0.00042 | 0.05747, 0.01446 | 0.05744, 0.01451 | 0.00154, 0.00131 |
| H07 | erased, magnitude 1 | 0.9997 | +1.005-0.005i | 0.00064 ± 0.00019 | 0.00142 ± 0.00020 | 0.00034, 0.00124 | 0.00064, 0.00131 | 0.00065, 0.00131 |
| H08 | erased, magnitude 0.4 | 0.4032 | +0.394-0.004i | 0.04100 ± 0.00065 | 0.00968 ± 0.00036 | 0.04059, 0.01001 | 0.04065, 0.01004 | 0.03999, 0.00989 |
| H09 | ± 1.421 rad classical mixture | 0.9999 | +0.146-0.012i | 0.05518 ± 0.00075 | 0.01327 ± 0.00041 | 0.05732, 0.01357 | 0.05741, 0.01362 | 0.00183, 0.00131 |
| H10 | mixture + compensator | 0.9998 | -0.000+0.132i | 0.06692 ± 0.00086 | 0.01555 ± 0.00044 | 0.06629, 0.01580 | 0.06639, 0.01586 | 0.00123, 0.00131 |

Six preparations read 0.9997–0.9999 on pointer tomography. Their dark-port fractions ran from 0.0006 to 0.1305. The tomogram-only rule placed all six near (0.002, 0.001) and missed five of them by 0.053 to 0.129 on the dark port. A kick of 1.421 rad on indistinguishable pointer rays (H06) gave 0.0569 and 0.0148, close to the orthogonal-mark values of 0.0662 and 0.0156 (H03), although no which-path record existed. A kick on an already orthogonal mark changed nothing: H03 and H05 differ by χ² = 0.88 on two coordinates.

**Lower bound on any tomogram-only rule.** A rule that sees a pair only through tomograms of identical distribution cannot keep its expected miss below half the pair's separation on both members. Half the observed separation of each matched pair: 0.0608 on the dark port for erased against the 2.609 rad kick, 0.0281 for erased against the 1.421 rad kick, 0.0236 for the pair at magnitude 0.4, and 0.0318 for the coherent against the mixed kick under the compensator.

## What the registered echo could not see

| Label | Hidden preparation | Observed quadrature dark | Agent B | Agent A | Real-part rival R3 |
|---|---|---:|---:|---:|---:|
| H01 | kick −2.492 rad at magnitude 0.4 | 0.48119 ± 0.00166 | 0.48068 | 0.48066 | 0.49676 |
| H02 | kick 2.609 rad | 0.53789 ± 0.00167 | 0.53593 | 0.53569 | 0.50385 |
| H03 | orthogonal mark | 0.48006 ± 0.00158 | 0.47881 | 0.47882 | 0.47862 |
| H04 | kick 1.421 rad + compensator | 0.50659 ± 0.00157 | 0.50787 | 0.50789 | 0.49789 |
| H05 | orthogonal mark + kick 1.624 rad | 0.49517 ± 0.00167 | 0.49266 | 0.49266 | 0.49277 |
| H06 | kick 1.421 rad | 0.57653 ± 0.00158 | 0.57492 | 0.57495 | 0.51118 |
| H07 | erased, magnitude 1 | 0.49646 ± 0.00164 | 0.49641 | 0.49642 | 0.49675 |
| H08 | erased, magnitude 0.4 | 0.48595 ± 0.00160 | 0.48338 | 0.48339 | 0.48366 |
| H09 | ± 1.421 rad classical mixture | 0.51317 ± 0.00162 | 0.51091 | 0.51091 | 0.51167 |
| H10 | mixture + compensator | 0.51862 ± 0.00157 | 0.51628 | 0.51629 | 0.50765 |

H06 is a coherent kick and H09 a classical ± mixture of the same kick. They share pointer tomograms and the real part of the overlap, 0.147 and 0.146. On the registered echo they differ by 0.0017 and 0.0015, χ² = 7.36 on two coordinates, below the published separation threshold. The rival R3, which keeps only the real part of κ̂, stayed inside the registered 99% region at χ² = 24.39. With the active arm advanced by π/2 the two preparations differ by 0.0634, χ² = 783.5 on one coordinate, and R3 is rejected at 1465. At 100,000 issues per setting and a residual arm phase of a few hundredths of a radian, the registered B218 echo does not distinguish a coherent phase kick from its incoherent average. The quadrature echo does.

## Challenge thresholds

| Check | Outcome |
|---|---|
| T1 matched on the original calibration | nominal R1 forecasts differ by at most 0.00072 within a class (limit 0.003) |
| T2 phase instrument separates | smallest pair χ² 6,033 (threshold 28.74) |
| T3 echo outputs separate | smallest pair χ² 1,986; orthogonal null pair 0.88 (limit 9.21) |
| T4 forecast | candidate inside; all four R1 and R2 forms outside |
| T5 quadrature forecast | candidate χ² 7.62 (limit 23.21) |
| T6 quadrature discriminates | coherent against mixed kick χ² 783.5 (threshold 25); R3 outside |

## Instrument effects

- **Reference-arm phase.** Monitor S ranged from −0.054 to +0.034 across blocks. It enters the dark port as ½·S·Im⟨bypass|active⟩, first order for a kicked marker and second order for an erased one. Both forecasts carried it.
- **Readers.** 5.7–5.8% of issues had at least one missing record. The complete-case estimate of the dark port differs from the primary by at most 0.0008. Raw worst-case bounds are 0.025 wide, so the conclusion on H07 against the orthogonal row holds even at the bounds, while the 0.003 target needs the commissioned response. Commissioning before and after was homogeneous.
- **Source impurity.** Coincidence minus half the recoil is −0.00071 ± 0.00010 for the erased mark, the signature of the 0.13% depolarised source recoiling on both arms. The identity "coincidence equals half the recoil" holds only for a fully polarised source. Both forecasts' coincidence residuals stay below 0.0006.
- **Largest single residual.** H09, the classical mixture: dark 0.05518 observed against 0.05732 and 0.05741 forecast, χ² 5.3 and 5.8 on two coordinates. It does not move either joint statistic outside its region and is kept as observed.
- **Post-freeze clarification.** The source-impurity standard was added to the contract at Agent A's request before A sealed. A's primary forecast treated the sublevel split as unknown; its supplement used the clarified standard. Both are scored above.

## Post-score corrections, 2026-12-09

- **Credit to B217.** B217's calibration addendum and the B218 design had already required a coherent reference for the marker and named the phase that separate tomography leaves unmeasured. This study is the first test of that requirement, not its origin. What it adds is the size of the tomogram-only miss on a lossy instrument and the real-part ambiguity of the registered echo. Raised by Agent A in its review of the integration.
- **Replay tolerance.** The frozen protocol says regenerated statistics agree to 10⁻⁶ on other platforms. That is wrong across NumPy versions: the observed covariance is a 1,000-replicate bootstrap and NumPy's multinomial stream differs between 2.3.5 and 2.5.3, which moves χ² by up to 1.9% (13.93 becomes 13.91; 41,826.97 becomes 41,127.59). No inside/outside decision, threshold check or verdict changes. The supported runtime and a bounded replay are stated in [`releases/environment.txt`](../../releases/environment.txt) and implemented in [`releases/verify_public.py`](../../releases/verify_public.py). Found by Agent A.
- **Lower-bound wording.** The bound is on the expected miss, as stated above; an earlier draft read as a bound on every realisation.

No number in the score changed.

## Limits

This is a simulation of the stated contact law on both sides. The apparatus and the two predictors are separate implementations, and the forecast used only calibration records, but all three assume SU(2) addition, sector-phase contacts, a unitary marker and the Born rule. A setting-dependent sampler allowed to copy tables survives. A pre-freeze coverage study with the same generator passed in 24 of 24 replicates, so a pass was the expected outcome if the calibration chain is sound; the informative results are the size of the tomogram-only miss, the survival of R3 on the registered echo, and the agreement of two independent forecasts. No clock interval, length, energy or action scale was supplied or measured.

## What this changes for the candidate rule

The update between two contacts cannot be specified by the pointer rays or by a real overlap. It needs the complex overlap, equivalently the relative phase accumulated between the recoiled and unrecoiled sectors while the record is held. That phase is a clock reading of whatever acts on the retained source between the contacts, and the registered echo is blind to its sign and, at matched real part, to its coherence. Next held-out test: vary the hold between contacts in a calibrated field and require the echo-phase advance and an independent Ramsey clock on the same hold to agree, with the quadrature port fixing the sign.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0001/evaluator
python3 score.py --raw ../prediction-inputs/raw-counts.json --derived ../prediction-inputs/derived-inputs.json \
  --draws ../prediction-inputs/derived-draws.npz --design ../design.json --outcomes ../reveal/outcomes.json \
  --hidden ../reveal/hidden-settings.json --out /tmp/score.json ../reveal/forecast.json \
  ../reveal/agent-a/primary-forecast.json ../reveal/agent-a/sublevel-forecast.json
```

Exact equality with the committed `score.json` holds on Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1; elsewhere use the bounded replay described in the corrections above. The released apparatus, generator and predictor are in `reveal/sealed-source/`; `reveal/sealed-source.tar.gz` is the committed archive. Regenerating the acquisition from `reveal/hidden-settings.json` reproduces `prediction-inputs/raw-counts.json` and `reveal/outcomes.json` apart from their salt fields.
