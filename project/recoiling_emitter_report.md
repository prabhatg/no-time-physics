# Can finite, recoiling emitters establish a common event density?

Two banks of finite optical cavities generated a reference signal without a prescribed emission schedule or continuous supply of energy. Cavities of unequal sizes fell out of phase, smoothing initially bunched releases. With a smooth distribution of inverse widths and separate outlets, counts of local charge transfers predicted both clocks within 1% on all 96 comparisons at the main observation stage. Joining neighboring cavities at a shared recoiling outlet reduced that to 66 of 96. The interaction also shifted the absolute area calibration by an amount calculable from the cavity sizes.

## What produced the events

Each bank contained 4,096 cavities. Each cavity started with two finite-mass mirrors at rest and one trapped light ray of unit energy. The rear mirror reflected the ray. At a front-mirror collision, 2% of the incident energy escaped toward the observation region. The mirror recoiled and the reflected ray carried the energy left after transmission and recoil. Mirror faces propagated freely between contacts. No timer opened a mirror. In the coupled design, pairs of cavities shared a moving outlet of twice the single-mirror mass. Both rays pushed this mirror, and an unbiased local routing choice could return a reflected ray down the neighboring lane. The two designs had equal initial energy, mirror rest mass and ray number.

Each escaping packet drew one word from a finite outlet inventory. The word carried eight types of binary charge. Opposite-going packets could exchange each charge at a collision. The readout counted a change only when charge moved between the two packets and both were visible. One independent calibration square gave 55,448,695 transfers in 1,440,000 square null-coordinate units. This calibration was used for every area estimate. It cancels from traveler/home tick ratios. The clock predictor took square roots of raw interval counts, summed along each path and used the original 24/48 subdivision extrapolation. The clocks themselves were the packet-driven vibrating charged layers and the transverse digital light clock from the preceding experiments. Their two registers were opened after predictions were recorded and hashed.

## Two different tests

The absolute test asked whether the same count means the same area at seven other locations or shapes. Its predeclared target was at most 3% error for every region's ensemble mean. The reunion test asked whether the predicted traveler/home tick ratio was within 1% of both clocks on each realization. A spatially uniform change in the emission density can cancel from a ratio.

The first series used six 0.8c flights, two 0.9c flights and six source realizations per preparation. Two initial preparations concentrated the first releases near opposite phases of a cavity cycle. On the 0.8c paths, the two bunched preparations together passed 0/72 clock comparisons at launch, 0/72 after four nominal round trips and 64/72 after sixteen. Their worst regional mean area errors at the last stage were 6.44% and 11.77%. A uniformly phased control with the same range of widths gave a 1.73% maximum regional bias at the same stage. Making every cavity the same width kept the outputs bunched and left six of the seven test regions with zero recorded transfers.

The follow-up used four fresh 0.8c paths, two fresh 0.9c paths, eight independent source realizations and both bunched preparations. The original design sampled physical widths uniformly. The smoother design sampled inverse widths from a triangular distribution with the same mean and variance in inverse width. Each source condition used the same calibration. The table reports the stage beginning 16 nominal round trips after preparation.

| Emitter design | 0.8c within 1% | 0.9c within 1% | Largest absolute regional mean bias |
|---|---:|---:|---:|
| Original widths, separate outlets | 54/64 | 20/32 | 12.08% |
| Original widths, shared outlets | 46/64 | 23/32 | 5.11% |
| Smooth inverse widths, separate outlets | 64/64 | 32/32 | 1.01% |
| Smooth inverse widths, shared outlets | 47/64 | 19/32 | 5.72% |

The smooth, separate design also passed all 96 clock comparisons at each of the two other tested ages, 8 and 24. The worst individual regional error at age 16 in that design was 3.11%. On the first fresh gentler 0.8c flight and first burst preparation, it predicted 0.70082 compared with 0.70445 for matter and 0.70431 for light. The ratios include acceleration, turning and both coasts. The 96 comparisons at one age reuse six physical trajectories. They represent variation of a transparent reference medium around the clocks.

## Why sharing the outlet changes the result

In the heavy-mirror limit, a ray confined to a cavity of width L travels a round-trip distance 2L between emissions. In a pair of widths L₁ and L₂, sharing the paths makes a ray sample both lengths. Averaging path lengths before taking their reciprocal generally gives a lower emission flux. From the specified smooth width distribution alone, the ratio of single-bank fluxes is 0.98364. A charge-transfer count needs both opposing beams, which predicts a **3.25% lower** calibrated area in the stationary, negligible-recoil limit. The measured mean across seven regions, eight seeds and both bunched preparations was **3.41% lower** at age 16. No measured discrepancy was used in that calculation.

An exact scaling check sets a stronger limit. Enlarge every source length, initial ray position, and both null coordinates of a test region by a factor of 1.5 while holding masses, energies and local choices fixed. The incident sequence and exchange decisions match one for one. Both regions recorded **71,110 transfers** in a finite coupled replay, while the geometric area increased by **2.25**. The count alone cannot distinguish the preparations. In the distinct control that kept the region fixed and enlarged only the original cavities, the absolute area estimate averaged 55.43% low. Reducing mirror mass a hundredfold reduced the estimate by 18.97%. Raising the visibility threshold reduced it by 25.98%, even though all six clock ratios in that control still passed.

## What this establishes

A steady event flux can arise for a finite observation window from local emission, recoil and the spreading of phases. Its absolute normalization depends on emitter construction. Flat null propagation, a distribution of initial lengths and stored charges, the scattering law, and a detector energy threshold enter the simulation. Observation windows are indexed by distance in a validation geometry. The ray and mirror interaction rules contain no fundamental clock or uniform update interval. The calibration and geometry are supplied physical inputs. An emitter whose binding interactions select a stable separation after compression or expansion would test whether the reference scale can itself arise from local dynamics.

## Reproduce

The archive includes the clock and emitter sources, both frozen protocols, the output registers, per-realization predictions and scores, integrity hashes, exact and numerical audits, and the plotted data. See `method.md` for the collision equations. Linux x86-64 with POPCNT, g++ with C++20 support, Python 3.10 or later, and NumPy are required. Matplotlib regenerates the figure. From the extracted experiment directory, verify the supplied results with:

```sh
OPENBLAS_NUM_THREADS=1 python verify.py
```

For a fresh full run, use another extracted copy:

```sh
export OPENBLAS_NUM_THREADS=1
python clock_runs.py paths
python predict.py
python clock_runs.py reveal
python follow_clocks.py paths
python follow_predict.py
python follow_clocks.py reveal
python analyze.py
python mixing.py
python audit.py
python figure.py
python verify.py
```

The two protocols were frozen within one simulation project. They are computational holdouts. Full precision records are in `results/`. The checks allow small floating-point differences on a different compiler. For the broader distinction between causal order and a measure of spacetime volume, see [Sumati Surya, *The causal set approach to quantum gravity*](https://arxiv.org/abs/1903.11544).
