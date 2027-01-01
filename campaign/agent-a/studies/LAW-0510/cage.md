# LAW-0510 independent check of destructive interference

**Result.** On a superconducting square at imposed π flux, a single photon hardly reaches the opposite corner. A bound pair reaches it in about 150 ns. The two sectors give very different operational access to the same graph. Ordinary quantum dynamics predicts that difference. The leading approximation misses some timing and overestimates the measured pair transfer. A second experiment with dynamical two-state links tests a related interference switch. Neither experiment realizes the proposed eight internal phases per direction.

See [the decision record](cage-gate.md), [offline script with data](cage.py) and [numerical record](cage.log). Run `OPENBLAS_NUM_THREADS=1 python3 cage.py` with NumPy and SciPy. The comparisons are retrospective. The qualitative result and the authors' interpretation were known. Quantitative targets were read after writing the decision record. The graphical scoring rules below, the extra cosine calculation and the dynamical-link cross-check are exploratory.

## Absolute times and a rival

[Martinez, Chiu, Smitham and Houck, Figs. 2–3 and Tables S1–S2](https://arxiv.org/pdf/2303.02170) measured two separate devices. Use their independently calibrated couplings in MHz (cycles per microsecond), with one negative sign for the π device. Local rephasings can move that sign. Use $u_i=|U_i|\simeq E_{C,i}/h$ in the same units. The mean hopping magnitudes are 11.7480 and 11.65975 MHz and mean $u$ values are 157.765 and 158.0425 MHz.

With equal edges $J$ the zero-flux single R occupation is $\sin^4(2\pi Jt)$. At π the L return is $\cos^2(2\pi\sqrt 2 Jt)$ and R stays empty. With aligned pair energies the state with particles split over adjacent sites costs $(u_i+u_j)/2$ relative to the bound states. Both bosonic hopping matrix elements gain $\sqrt 2$. The second-order transfer on that edge is therefore $-4J_{ij}^2/(u_i+u_j)$, carrying twice the phase. Returning along the edge gives the same real negative shift to each endpoint, included even for unequal edges. The leading opposite pair maximum is at $T=u/(8J^2)$, half its oscillation period. An effective rival gives the pair the phase only once, keeping every shift, hopping magnitude, attenuation and single-sector prediction. Both agree exactly at zero flux. The rival is a diagnostic rule, with no claim of a consistent microscopic coupling for two identical charges.

| Observable | Leading prediction | Read from experiment, approximate range |
|---|---:|---:|
| Zero single R frequency, MHz | 23.496 | 23.54 [22.96, 24.14] |
| π single L frequency, MHz | 32.979 | 33.64 [32.75, 34.56] |
| Zero pair R half-period, ns | 142.89 | 150 [142, 158] |
| π pair R half-period, ns | 145.31 | 156 [146, 166] |
| Zero pair period / single R period | 6.715 | 7.08 |
| π pair period / single L period | 9.585 | 10.48 |

The π pair half-period narrowly misses this reading range. The nominal uncertainties from independent calibration fits alone are about 0.001–0.0014 MHz for the single frequencies and 0.025 ns for pair times. Those errors omit the approximation for $U$, residual detunings and the projection to bound states. The period ratios use the same measurements and supply no independent evidence.

**Amplitude test.** The paper reports single R below 5% for over nine swaps at π. Measured edge imbalance gives a maximum 0.024 through nine swaps, increasing to 0.038 in an illustrative Markov model. At 150 ns (seven swaps) Fig. 3b inset gives pair R around 0.68, allowing roughly ±0.12 for reading the broad point cloud. The damped doubled-phase prediction is 0.894 and the matched phase-once prediction 0.044. The latter reaches only 0.068 anywhere in $[0.65,1.35]T$. Suppression of both sectors fails badly. Absolute visibility also fails in the doubled-phase approximation. The apparatus measures the local occupation of level 1 or 2 per preparation with readout correction, without dividing by the survival probability. In the reduced four-state Markov calculation population exits at $1/T_{1,i}$ and off-diagonal density elements decay at $1/T^*_{2,i}+1/T^*_{2,j}$ with the relevant table entries. Independent exponential local noise is a sensitivity model. Ramsey envelopes, actual initialization, correlated noise and pulse imperfections are insufficiently constrained here.

**Finite interaction check.** Diagonalize the ten symmetric two-boson states with rotating-frame site energies $u_i/2$ and on-site attraction $-u_i$. Fast structure yields 11 and 14 local maxima in the two first-peak windows. The highest occur at 139.7 and 150.9 ns, but several others lie within 5% of the tallest. Tracking successive broad maxima of the four pair-like eigenmodes with their original spectral weights gives half-periods 143.1 and 150.9 ns. As an additional sensitivity, diagonalizing an isolated transmon $4 E_C n^2-E_J\cos\phi$ at zero offset charge for $n=-20,\ldots,20$, with $E_J$ set by a 4450 MHz transition, gives mean anharmonicities near 172 MHz. The same pair-band calculation then yields 156.1 and 163.8 ns. This variant holds the measured single hoppings fixed and ignores transmon matrix-element corrections. The spread exceeds the apparent timing tension. A precise clock test needs actual pair detunings and couplings, and unsmoothed records.

**Reconstruction.** Render PDF page 4 at 1224 × 1584. Crop to pixel boxes (125,145,590,322) and (640,142,1110,322) measured from upper left and enlarge each threefold. The script records hand-read horizontal peak centers only on the experimental upper traces and the scale from the corresponding lower time axes. Use R peaks 1–8 and L returns 1–10 for singles, R peaks 1–6 and 1–5 for pairs, respectively. Divide endpoint separation by the number of intervals. Vary each peak by ±5 enlarged pixels for singles or ±9 for pairs and each time tick by ±2. These are reading allowances, without statistical coverage. In the inset allow about ±12 enlarged vertical pixels and ±20 horizontal pixels (~22 ns). These data come from the same paper, including its independently measured couplings. Neither raw shot records nor the authors' simulated traces enter the score. No discovery significance or statistical power can be inferred from the plotted ranges.

## Dynamical links and a distinction that matters for LAW-0510

[Saner et al., Fig. 4](https://arxiv.org/pdf/2507.19588) ([journal article](https://doi.org/10.1038/s41567-026-03400-6)) use two parallel links on a trapped-ion device. The effective hopping operator has the form $J(Z_1+Z_2)$. Even Bell parity gives ideal second-site occupation $\sin^2(2Jt)$, odd parity gives zero. Compare the blue square groups near $Jt/\pi=1/4$ and $1/2$. On page 6 at 1224 × 1584, one occupation unit spans 143 vertical pixels. Near x = 224 and 289, broad y envelopes 198–220 and 267–305 give a zero-flux swing 0.33–0.75. At π near x = 437 and 502, using 260–301 for both groups gives −0.29 to 0.29. The ideal unit swing fails, while the π swing is compatible with zero despite a substantial baseline. A flux-insensitive model with the same measured control swing misses the central pattern. These are coarse envelopes. The paper floats the tunnelling rate, so this check cannot validate absolute timing. Two finite links can have a normalizable sharp flux.

For two **different geometric paths** of equal bare strength, let $V_a,V_b$ be their unitary transports on the prepared link state, with relative loop $W=V_a^\dagger V_b$. The leading short-time opposite-site probability divided by the fully constructive value is

$$
R=\tfrac12(1+\mathrm{Re}\langle W\rangle).
$$

This follows by squaring the sum of the two amplitudes before tracing out links. It assumes no shorter hop or additional leading path. On a compact U(1) rotor choose one edge traversed once by the loop, oriented so $[N,W]=W$ for integer electric flux $N$. Cauchy–Schwarz on the two centered products in the commutator gives

$$
|\langle W\rangle|\le 2\sigma_N\sqrt{1-|\langle W\rangle|^2},
\qquad
R\ge \tfrac12\left(1-\frac{2\sigma_N}{\sqrt{1+4\sigma_N^2}}\right).
$$

For unit flux spread the floor is 5.28% of the **leading constructive coefficient**. It does not constrain a finite-time occupation in either experiment above. The bound excludes exact cancellation by these two spatial routes at finite electric variance. With a quadratic electric term the cost in mean-square flux grows at least as $(1-2R)^2/[16R(1-R)]$ for small $R<1/2$. This is an uncertainty tradeoff in ordinary quantum mechanics.

**Why the proposed mechanism can evade this floor.** In the character construction all internal amplitudes for a fixed geometric history can multiply the very same link operator. The root-of-unity sum then vanishes before combining geometric paths, even in a fluctuating field. This requires the full history, including internal propagation, to preserve the required equivalence. A field or environment resolving the internal channel can break it. For eight equal amplitudes and normalized record states with common real off-diagonal overlap $s$, the formerly forbidden first harmonic has weight $(1-s)/8$ relative to perfect constructive addition. The allowed eighth has $(1+7s)/8$. Preparing controlled record overlaps and measuring their ratio $(1-s)/(1+7s)$ would directly probe channel coherence. Ordinary multichannel quantum mechanics shares this prediction. The timing test uses laboratory clocks, and the spatial comparison assumes predefined sites. Neither yields a physical ruler, stable elementary matter, a dynamical Maxwell sector or a universal time standard.
