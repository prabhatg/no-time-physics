# Thermal light trapped in a clock reference

A thicker absorbing solid can recover its cold density and cavity width long after its optical signal has faded. At the later reunion acquisition, the original calibration passed all 48 four-reading comparisons for each transparent control. With 75% thermal absorption per layer crossing, the same calibration passed 40 of 48 with nine mobile layers and zero with 17 or 25. Both traveler-to-home ratios still passed every one of those later comparisons.

## What was tested

The material supplies the optical emitters used to predict the reunion readings. Each traveler and each home clock has its own mechanical vibration and light-return register. Changing the emitter material changes the prediction. The flight registers remain independent. There were three fresh packet-driven flights, two reaching 0.8c with different turnarounds, and one reaching 0.9c. Each set of 48 comparisons combines those flights with eight emitter-bank realizations and two initial strains. It shares the same three flights across conditions.

The sample has alternating charged planes, free ends and four material cells between its two optical mirrors. Increasing the sheet count from 9 to 17 or 25 adds equal depths to either side of this cavity. Unstrained, the specimens span two, four and six cold cavity widths. All cells were prepared at either 65% or 135% of their cold spacing. Gauss's law gives an inward field tension of 1/2 in each cell. The material supplies an outward pressure with cold coefficient 1/32. These inputs set the cold gap of 1/4 and the four-cell cavity width of 480 in the original measurement units.

Each excited cell can emit thermal light in either direction. The extra physical input is the fraction of thermal flux a sheet captures on a crossing. We tested zero and 0.75. The residual beam continues to the next layer or escapes at a free surface. A capturing layer takes the radiation's energy and directed momentum, and transfers its added rest excitation into the incident cell's pressure. That heat can generate another emission. Thermal and reference light are distinct modes. Only the reference light supplies charged tracers to the counting apparatus. There is no external cooling bath.

## Precommitted reunion comparison

A pass requires all four predicted counts to agree with their corresponding registers within 1%. Each entry gives passes out of 48. An acquisition label is a distance in the reference source's null chart, in cold cavity widths. Both acquisitions use the same five-width aperture. All 256 optical phases per material preparation were integrated directly. Eight banks each place 4,096 emitters along each of the two null directions. All source predictions, calibration, flight paths and relevant code were hashed before the three flight registers were opened.

| Layers | Transparent, 48 | Absorbing, 48 | Transparent, 80 | Absorbing, 80 | Worst individual count error, absorbing at 80 |
|---|---:|---:|---:|---:|---:|
| 9 | 47 | 6 | 48 | 40 | 1.52% |
| 17 | 48 | 0 | 48 | 0 | 3.31% |
| 25 | 0 | 1 | 48 | 0 | 4.12% |

The early 25-layer transparent control also failed. Extra material alone prolonged mechanical oscillation. At the later acquisition all transparent controls passed, while both thick absorbing samples failed. Even a pass on the four readings allows some residual strain because the geometric settling criterion is ten times tighter.

In one 25-layer compressed realization on a 0.8c trip, the absorbing reference predicted 772.19 traveler vibrations and 1,814.76 traveler echoes. The corresponding independent registers read 801.08 and 1,882.55. The predicted traveler/home ratio was 0.70562. The measured ratios were 0.70478 for matter and 0.70469 for light. A common scale shift in the home and traveler predictions largely divides out.

By null-front label 80 the compressed absorbing samples had recaptured 90.65%, 95.17% and 96.55% of gross emitted thermal energy in order of increasing thickness. Gross totals count each re-emission. At the separate rest-chart cut 80, the phase-averaged cavity widths were 487.45, 496.74 and 502.35. Bulk charge densities were 98.77%, 97.60% and 96.44% of their cold values. In the 25-layer compressed sample the worst ensemble-mean error in seven independent area checks was 7.34%, above the preset 3% limit. All selected reference pulses in both primary acquisition windows were detectable. The late calibration failure therefore occurred while there was still a measurable signal.

## Which event happens first?

We continued three initial optical phases for each material, following the same finite seed pulse. Recovery required the cavity width, bulk density and **every** local cell density to stay within 0.1% of their cold values at all subsequent sampled cuts through 2,500 cold widths. Cuts were spaced by half a cold width. The detector used the previous fixed threshold throughout. The following results use outlet-return counts since release. Dark returns can be counted internally by the simulator after the external detector has ceased registering them.

| Absorbing layers | Last visible return, compressed | Returns completed at recovery, compressed | Last visible return, stretched | Returns completed at recovery, stretched |
|---|---:|---:|---:|---:|
| 9 | 54–72 | 144–145 | 68–79 | 119–120 |
| 17 | 55–59 | 467–468 | 71–83 | 379–380 |
| 25 | 55–58 | 987 | 72–79 | 794 |

All 18 absorbing histories recovered by the stated criterion. None produced a detectable reference echo after recovery. This is a limit of the finite, leaking seed and fixed detector sensitivity. These runs do not measure a post-recovery reunion accuracy. The supplementary recovery counts cover three phases per preparation; the blind reunion results above cover all 256.

## Local exchange and conservation

Use units with c=1. A right-moving beam of energy e carries light-cone momentum components (2e,0), and a left-moving beam carries (0,2e). These are the ordinary photon energy-momentum relations. [OpenStax, Photon Momentum](https://openstax.org/books/college-physics/pages/29-4-photon-momentum)

Let the receiving face have positive mechanical components a and b with ab=m². Capture adds the incident components, giving a_c and b_c. With gap length d on the null cut, the local rule increases the cell's pressure coefficient by dD, where

$$
D=\frac{1}{2}\left(a_c-\frac{m^2}{b_c}\right).
$$

The final mechanical components of the face are (m²/b_c,b_c). The pressure excitation carries the remaining (2D,0) on this cut. Their sum equals the four-momentum of the incident beam and the face before capture for either direction. The adjacent face's canonical momentum changes to leave its mechanical momentum unchanged. Capture first gives a finite forward or backward recoil. For a right-going beam the pressure conversion subsequently carries away the directed increment in the receiving face's mechanical momentum. Later stresses act on both faces. The constitutive redistribution is an explicit model choice.

Thermal transport uses null characteristic labels. Right-going flux is integrated across the part of a packet's label interval actually crossed by a face. Left-going rays traverse successive interfaces at a single value of the chosen null coordinate. Moving material observers encounter those crossings at distinct events. Emission and absorption within a numerical step use finite-volume flux averages. The matter interactions use neighboring finite cells. Momentum bookkeeping and causal propagation of light are local at this resolution.

The independent in-flight inventory and terminal thermal flux ledgers closed to within 1.4 × 10⁻¹³ model energy units. The maximum full material-plus-radiation energy or momentum residual was below 9.5 × 10⁻⁷. Halving the increment reduced the maximum energy residual below 8.2 × 10⁻⁸. The eight tracer-species budgets closed exactly. Changing the inertial null chart by a boost factor of 1.4 reproduced the tested front labels within 5.2 × 10⁻¹² cold widths. An exact-rational check covered 72 local capture examples. In the transparent limit, three phases reproduced the first 28 reference returns of the previous integrator bit for bit at the same increment.

All 576 traveler/home ratio comparisons passed at the production increment. At half the increment 574 passed. The two misses were in the early 25-layer absorbing group, with a worst ratio error of 1.0124%. Its one early native-count pass also dropped to zero. Every late four-reading pass total in the table survived refinement. Across the full experiment 13 individual four-reading verdicts crossed the 1% boundary in either direction, and the largest change in a prediction was 0.684%. The thick absorbing samples' late failure is insensitive to this refinement.

## What follows for physics without fundamental time

The order “last detectable return, then material recovery” can be expressed entirely as a comparison of events. No clock register schedules capture, re-emission or recoil. The simulation still supplies flat light-cone geometry, metric lengths governing the cooling law, an equation of state, a thermal opacity, and an optical detection threshold. A single null coordinate orders the numerical integration. This experiment establishes how a relational comparison can fail inside that specified model. It leaves open the derivation of the metric and material laws from event dependencies.

The next discriminating test is to store the probe energy and release it using only signals available inside the material. Early in relaxation a cavity can pass through its cold width while neighboring cells are still moving. A successful local release rule would reject such crossings, leave a visible pulse after genuine settling, and recover the earlier absolute reunion calibration on held-out flights.

## Reproduction

Use Linux x86-64 with POPCNT, a C++20 compiler, Python 3 and NumPy. Matplotlib is needed only for the figure. From the extracted directory, verify the committed inputs and replay every prediction with the following commands.

```sh
export OPENBLAS_NUM_THREADS=1
python verify.py
```

For a full fresh run in a separate extracted copy, use these entry points in order.

```sh
export OPENBLAS_NUM_THREADS=1
python clock_runs.py paths
python experiment.py
python clock_runs.py reveal
python audit.py checks
python audit.py refine
python audit.py long
python score.py
python plot.py
python verify.py
```

The archive includes both numerical resolutions, the sealed predictions, native clock readings, one row per comparison, all 256 optical phase histories, geometric extrema over all phases, and detailed sheet trajectories for five phases per material configuration. The long follow-up retains settling and visibility measurements for all 36 histories. The prior calibration and a transparent-limit regression fixture are included.
