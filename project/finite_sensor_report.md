# A clock with a finite-mass recoil sensor

At a sensor separation of **1/8,000 of the cold cavity width**, the finite-mass device recovered all **104 original** and **24 new** pushed laps within 0.1% on the main mesh. On a second complete run with half the numerical increment, it passed **104/104 original** and **24/24 new** pushed laps. The worst absolute error across the second complete run was **0.05434%**. The two distant receivers also detected the cold specimen’s opposite motion in all eight tested launch phases.

## What was built

The earlier source could mark a sufficiently strong recoil at the instant it happened. This experiment removes that input. A finite-mass excitation is launched by the emitting sheet, coasts across part of its nearest bond, and converts into two photons at a material marker. The escaping right photon and the returning left photon carry away the excitation's full energy and momentum. The emitter absorbs the returning photon, measures its local energy, and launches the next carrier. A sufficiently large change in the return signal releases a bright pair to the distant receivers. No step requires advance warning of a push.

Distance d is the separation between emitter and converter in the cold specimen, in units of one complete four-cell cavity width. The marker stays at a material fraction of the first bond as the specimen recoils and strains. It is an ideal catalyst with zero net momentum transfer in the conversion. The propagating excitation has independent inertia and finite speed. The model prescribes preparation and catalytic conversion as local interaction laws. There is no free-running drive timer. Each launch is caused by an anchor emission or by the preceding local return.

The baseline carrier's rest mass is 2×10⁻¹¹ in the existing model units. Each launch has speed 0.95c relative to the prelaunch emitter, whose cold sheet mass is 0.25. The source pays the exact rest-mass debit and recoils. The arrival heats the receiving sheet by the mass-shell amount. Each bright readout pair costs another 3.6×10⁻⁷. Gross carrier launch debits and bright pairs share the original 1.3×10⁻⁴ reserve. The accounting credits the arriving energy to the sheet while counting all gross debits against the reserve. An excitation still in flight at the last scored return remains in the energy and momentum ledger.

## What the returned photon says

In units with c=1, write q=(E+p)/M for the emitting sheet, let μ be the carrier mass, and let k be its fixed launch boost relative to the sheet. If it leaves at event A, the carrier's null momenta are μ k q_A and μ/(k q_A). At conversion these become a right photon and a left photon. When the left one meets the sheet at event B, its local incident energy is

$$
E_{\rm ret}=\frac{\mu}{2k}\frac{q_B}{q_A}.
$$

The sheet can measure this energy locally through absorption. For rest masses M and M′ immediately before and after absorption, the incident energy is (M′²−M²)/(2M). The code evaluates the equivalent product of photon energy and the sheet’s boost to avoid subtracting nearly equal masses. The detector can compare that energy with a locally calibrated reference line μ/(2k). It receives one energy ratio per carrier. Any excursion that returns the source to its original rapidity before reception contributes zero net log shift to that carrier. The actual doublet need not cancel exactly for both pushes to fall in the same carrier trip. In an undisturbed specimen the nominal emitter path between returns is d(1+1/0.95). It can be appreciably longer through a recoil. The cold quiet simulations agreed with that expression to within 0.001% in mean return spacing.

The controller accumulates log shifts between ordinary cavity echoes. At a return, an absolute accumulated shift of 0.025 activates the bright burst. After activation, a single shift above 0.12 can add another prompt mark. Ordinary bright sampling runs every sixteenth fine echo in quiet operation and every fine echo throughout the 24-echo burst. Emission after return absorption uses an ideal local comparator with no extra conversion or readout delay. Its intrinsic noise, linewidth and energy cost are outside this model.

The two distant receivers see serial pulse pairs, a cavity-lap boundary flag, arrival labels and optical energies. They know neither the specimen's velocity nor which pulses were caused by a sensor reading. For a lap they accumulate the two-receiver chords

$$
\widehat L=\sum_i\sqrt{\Delta u_i\Delta v_i}.
$$

The independently evolved mechanics provide a reference by integrating du/q for the emitting sheet. A lap passes when the absolute relative error is at most 0.1%. This checks reconstructed proper path. The experiment supplies flat one-dimensional light-cone geometry, mass-shell laws, calibrated detector scales, and a finite-volume material model. The numerical solver refines a null-coordinate increment to locate interactions. That increment is absent from the instrument's trigger logic. A fresh comparison of independent atomic and optical tick registers at a traveler/home reunion would require a separate experiment. [IIT Madras relativity notes, null-coordinate exercise](https://physics.iitm.ac.in/~sriram/professional/teaching/courses/at-iitm/igr-july-november-2022.pdf#page=9)

## Design and scoring

The primary sweep retained the preceding cold 17-sheet specimen, recovered compressed 17-sheet specimen, and recovered 25-sheet specimen. Each had 19 drive schedules, including quiet, weak, adjacent-sheet, strong, close-doublet, and multiple-push cases. Fifty-four driven histories produced 117 impacts across 104 distinct pushed laps. Each history ran ten optical laps. The two controls were the preceding instantaneous recoil rule and a physically operating 0.002-width sensor with its bright-response signal muted. All intended drive packets reached their assigned face. The optical estimates were hashed before comparison with mechanical truth in each campaign. The shorter-distance follow-up added eight fresh schedules per material, generated with a separately fixed seed. Repeated meshes, preparations and carrier phases are deterministic comparisons.

The cold opposite doublet separated its two impacts by about 0.00295 cold widths of emitter path. Eight starting phases were prepared by physically shortening the very first carrier flight to a fraction between 1/8 and 8/8. All subsequent carriers traveled to the specified full separation. Three criteria address different questions.

1. **Lap accuracy.** Do the paired arrivals recover the independently calculated lap path within 0.1%?
2. **Separate response marks.** Is there a sensor-triggered bright mark between impacts, followed by another within an eighth of a lap after the second? This uses internal event types for diagnosis. Elastic response can also generate marks.
3. **Opposite motion visible at the receivers.** From the arrival streams alone, compute each chord's mean rapidity, half the log ratio of its null increments. Compare with the median from the quiet first lap and look for excursions past +0.15 and −0.15 within 0.25 cold widths of optical path. Either polarity order counts. The fixed rule searches the full record. It detects a brief reversal relative to the initial motion. It does not identify an arbitrary external force sequence uniquely.

The optical-only polarity diagnostic and the shorter sweep were follow-ups. The primary pass/fail target, spacing sweep and operational mark definition were specified before the original scores. The number of successful phases describes the eight sampled preparations and does not imply an all-phase or all-drive guarantee.

## Results by distance

Distances are fractions of the cold cavity width. Each measurement has its own optical backreaction. The eight-phase columns refer to the cold doublet only.

| Distance | Original pushed laps passed | Worst lap error | All ten laps passed in driven histories | Accurate doublet laps by phase | Separate marks by phase | Opposite motion visible by phase |
|---|---:|---:|---:|---:|---:|---:|
| Instantaneous control | 104/104 | 0.01069% | 54/54 | — | — | — |
| 0.000125 | 104/104 | 0.05672% | 54/54 | 8/8 | 8/8 | 8/8 |
| 0.00025 | 103/104 | 0.10378% | 53/54 | 8/8 | 8/8 | 8/8 |
| 0.000375 | 103/104 | 0.10887% | 53/54 | 8/8 | 8/8 | 8/8 |
| 0.0005 | 103/104 | 0.15690% | 53/54 | 8/8 | 7/8 | 6/8 |
| 0.001 | 100/104 | 0.16721% | 50/54 | 8/8 | 4/8 | 3/8 |
| 0.002 | 92/104 | 0.25544% | 42/54 | 7/8 | 2/8 | 2/8 |
| 0.004 | 83/104 | 0.34132% | 34/54 | 3/8 | 1/8 | 1/8 |
| 0.008 | 66/104 | 0.42073% | 25/54 | 1/8 | 1/8 | 1/8 |
| 0.016 | 54/104 | 0.40962% | 20/54 | 1/8 | 0/8 | 0/8 |
| 0.032 | 50/104 | 0.55934% | 20/54 | 1/8 | 0/8 | 0/8 |
| 0.064 | 43/104 | 0.79563% | 19/54 | 0/8 | 0/8 | 0/8 |
| 0.002, response muted | 25/104 | 1.69818% | 12/54 | — | — | — |

The strongest comparison in the original distance sweep was 103/104 at 0.0005. Its single failure was the third lap of the 25-sheet opposite doublet. In the cold phase sweep at this length, one carrier enclosed both impacts in one of eight starts. At 0.002 it did so in six of eight. At 0.016 and larger all eight starts put both impacts in the same carrier trip. At the nominal 0.002 start the cold lap error was about 0.0915%, even though no bright pair fell between the impacts. The result separates an accurate total reading from a resolved reversal.

### Fresh drive schedules

| Distance | New pushed laps passing, original mesh | Worst absolute error | New pushed laps passing, finer mesh | Worst absolute error |
|---|---:|---:|---:|---:|
| 0.000125 | 24/24 | 0.04912% | 24/24 | 0.04891% |
| 0.00025 | 24/24 | 0.07136% | 24/24 | 0.07016% |

The new schedules varied the first station offset, impulse directions and energies, and distance to the next station. Their actual impact spacing depended on the evolving specimen. The eight-phase doublet test separately probes the selected close event. All quiet baseline runs produced zero burst marks. The polarity diagnostic remained silent in the nominal-phase first-only and second-only cold controls at all eight primary distances.

### Energy cost and numerical checks

- At 0.000125 width the source completed 68478–78524 carrier cycles and emitted 81–225 bright pairs per ten-lap run. Its largest combined gross debit was 0.0000857 against 0.0001300.
- At 0.00025 width the source completed 34239–39262 carrier cycles and emitted 81–224 bright pairs per ten-lap run. Its largest combined gross debit was 0.0000830 against 0.0001300.
- At 0.0005 width the source completed 17119–19631 carrier cycles and emitted 81–225 bright pairs per ten-lap run. Its largest combined gross debit was 0.0000822 against 0.0001300.

The baseline carrier was light enough that all these runs completed without exhausting the reserve. In the larger-mass control, multiplying carrier mass by 100 exhausted the carrier allocation in all four cold runs at 0.0005, including the quiet run. The primary-suite claims use the baseline mass. The four heavier short-range histories still passed their lap accuracy target. Those histories do not establish accuracy for pushes arriving after exhaustion.

Across the original and shorter main-mesh runs, the peak absolute energy or momentum ledger discrepancy was 7.5e-09 model units. A factor-1.25 chart boost preserved the carrier return counts and every emitted pulse identity across 12 checks; transformed path differences were below 4.6×10⁻¹⁰ cold widths. Five Z3 counterexample searches returned unsatisfiable for the mass-shell debit, photon-energy ratio, boost invariance, conversion, and cancellation identities.

Across the two principal meshes, four individual 0.1% verdicts changed on the common pushed-lap subset of the original sweep. They occurred at 0.001, 0.002 and 0.004. The cold doublet phase counts at 0.0005 through 0.004 agreed at the next two finer increments, 0.000625 and 0.0003125. Numerical sensitivity is strongest where repeated impacts change the carrier phase. Selected higher-resolution results are in the table below.

| Preparation, drive, lap, distance | Error at 0.00125 | At 0.000625 | At 0.0003125 | At 0.00015625 |
|---|---:|---:|---:|---:|
| 17_cold, four, 5, 0.004 | 0.00100% | 0.23840% | 0.23656% | 0.23558% |
| 17_compressed, holdout_8, 5, 0.001 | 0.01094% | 0.13882% | 0.14151% | 0.13894% |
| 17_compressed, four, 5, 0.002 | 0.01434% | 0.14100% | 0.13819% | 0.13669% |
| 25_core, close_opposite, 3, 0.0005 | 0.15690% | 0.15644% | 0.15622% | 0.15613% |
| 25_core, close_opposite, 3, 0.00025 | 0.10378% | 0.10238% | 0.10181% | 0.10154% |

## Interpretation

The separation sweep locates an apparatus-specific range in which a real propagation delay is compatible with the target. The strongest remaining assumption is the noiseless energy measurement of a very weak returned photon. A next test could use a two-level absorber with finite linewidth, store the excitation locally, and measure how often it distinguishes the same two pushes while paying its own energy cost. The material, emission laws and metric would continue to be explicit model inputs.

## Reproduction

Use Python 3 with NumPy, pandas and Matplotlib, a C++20 compiler named g++, and a Z3 shared library. The package includes the protocols, native solver, direct control, raw ports, separate truth, predictions and per-lap results. Run the commands below from the extracted directory. The last verifier can also check the archived results without repeating the simulations.

```sh
export OPENBLAS_NUM_THREADS=1
python simulate.py
python receiver.py
python analyze.py
python phase.py
python analyze.py phase
python mass_check.py
python analyze.py mass
python shorter.py
python analyze.py short
python refinement.py
python analyze.py refinement
python confirm.py
python analyze.py confirm
python formal.py
python diagnostics.py
python signature.py
python figure.py
python make_report.py
python verify.py
```
