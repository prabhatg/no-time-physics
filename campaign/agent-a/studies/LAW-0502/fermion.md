# Fermionic pump · The same measured step at different excitation gaps

[Decision](gate.md) · [Independent calculations and marker centers](fermion.py) · [Output](fermion.log)

**Result.** One optical cell is a good approximation for cold slow transport. The proposed identification of the minimum spectral gap with the kinetic energy of a one-turn impulse fails in this optical realization, conditional on the modeled gaps. The gas moves in an imposed optical structure. This experiment neither measures a free support recoil nor generates a length standard from interactions alone.

## Independent reader and data

I received the initial mechanism and test plan. I used S. Nakajima et al., [Nature Physics 12, 296–300 (2016)](https://doi.org/10.1038/nphys3622), [author version v2, Eq. 1, Figs. 2–4, Methods A–B and supplements S4–S6](https://arxiv.org/html/1507.02223v2). Figure numbers and all numbers below use that version. The particle is ¹⁷¹Yb. The return of the optical potential occurs when the controlled phase advances by π. The unit cell d is the **532 nm** long period. The 266 nm short period is half a cell. A moving atomic cloud was read by absorption imaging with a camera. The optical pattern and the externally timed phase sweep supply the geometry, orientation and drive.

The primary published center-of-mass fits for Figure 2 at 50 ms per cycle are +.94(7) cells per cycle for the continuous Rice–Mele (cRM) pump at depths (20,30) and +.94(4) for the sliding lattice at (0,40), in the paper’s recoil units. At the imposed pitch, both give +500 nm per cycle, with quoted uncertainties corresponding to 37 and 21 nm. Unit transport misses by .86 and 1.50 quoted errors respectively. The authors restrict the first slope to the initial six cycles. I do not use repeated positions or these fitted parameters as independent trials, or assign formal odds to fits.

**Controls.** [Figure 3a, page 3](https://arxiv.org/pdf/1507.02223#page=3) gives the following approximate readings at five cycles, divided by five.

| Sequence | Predicted winding | Measured mean step / d |
|---|---:|---:|
| Forward | +1 | +.952 |
| Reverse | −1 | −1.015 |
| Modified nontrivial | +1 | +.838 |
| Modified trivial | 0 | −.016 |

I read all four traces at 1 to 5 cycles in a 1224 × 1584 page rendering. Marker columns ≈234, 280, 326, 371 and 417. Use row 296.5 for zero and rows 170 and 423 for +4 and −4. Moving a center by two pixels changes the fifth-cycle average by .013 at fixed axes. Earlier overlapping symbols are approximate. All extracted rows are in the script. The modified pair has identical instantaneous band energies in the authors’ model while the two paths have different transport. This is a direct warning against inferring motion from the spectrum alone. The transverse control in Fig. S8 shows no corresponding transverse motion.

The central filling is estimated near .7 per spin and band mapping indicates about 90% lowest-band loading. The measured centers are normalized by the particles contributing to the image. They do not report a per-attempt success rate, net number passing an ideal cut, every individual atom's displacement or the fate of missing atoms. Early saturation, thermal holes and harmonic confinement matter. One period is .228 image pixels, below the optical resolution near six cells. The center is a Gaussian location estimate across many pixels. The paper reports about .3 cell fit uncertainty for a single Fig. 2 image. It does not follow that individual steps were resolved.

## Scale test independent of the observed transport slope

Nakajima et al. use $E_R=h^2/(8 m_{174}d^2)$ because calibration uses ¹⁷⁴Yb. The [hypothesis H](gate.md) for a support much heavier than the transported atom predicts

$$
D_*/E_R=4m_{174}/m_{171}\simeq4.0702,
\qquad
a_H/d=\sqrt{4.0702/(D_{\min}/E_R)} .
$$

I use mass numbers for this approximate isotope correction. A finite support mass further raises the required gap. The measured center shift does not define the pitch in the gap calculation. The paper's $D_{\min}$ is the gap between its first and second bands. It is distinct from the on-site offset in the Rice–Mele model. The authors give 1.6 and 2.4 in Fig. 4's accompanying text at different depths. These would imply **849 nm and 693 nm**, respectively, despite identical 532 nm cells. No error on either modeled gap is given.

As a separate reconstruction, Fourier-expand the stated continuum potential in plane waves at the Brillouin edge with momenta $(2j+1)\pi\hbar/d$. In recoil units the diagonal is $(174/171)(2j+1)^2-(V_S+V_L)/2$, the first off-diagonal $-V_L e^{2i\phi}/4$ and the second $-V_S/4$, with conjugate transposes. This uses the band edge of the first 1D gap for a scalar periodic potential. The script counts negative pivots of a Hermitian banded factorization of the shifted matrix to bisect its two lowest eigenvalues. The tested interval of phases $[0,\pi/2]$ spans the spectrum by half-cell translation. The grid minimum occurs at π/4, or every phase for the sliding lattice.

| Depths in paper units | Paper gap | Reconstructed gap | Implied $a_H/d$ from reconstruction | ±10% grid range of edge gaps |
|---|---:|---:|---:|---:|
| 20,30 | — | 3.447 | 1.087 | 2.626–4.394 |
| 0,40 | — | 11.626 | .592 | 10.957–12.259 |
| 30,30 | 1.6 | 1.692 | 1.551 | 1.164–2.413 |
| 25,30 | 2.4 | 2.433 | 1.293 | 1.752–3.290 |

Using equal masses instead gives 1.641 and 2.373 for the last two rows, close to the paper's rounded values. The variation with depth survives both choices. The (20,30) row alone would be inconclusive under depth uncertainty. The (0,40) case is an ordinary sliding lattice. Even excluding it, both Fig. 4 superlattices challenge H. These calculations test the continuum Hamiltonian with quoted depths. They are not independent spectroscopic measurements. The last column varies both nominal depths by factors from {.9,1,1.1} at phase π/4. It is a sensitivity grid, not a confidence region. Refining 16 phase intervals to 64 and increasing 18 plane waves to 26 changes sampled minimum gaps by less than $10^{-8}E_R$. That is a convergence check, not a rigorous spectral enclosure. The two-mode truncation gives a gap $V_L/2$ and fails badly here.

## How directly do the displacements challenge H?

Use the slowest and coldest settings in [Fig. 4, page 4](https://arxiv.org/pdf/1507.02223#page=4) as two retrospective contrasts. Selection of exact endpoints followed inspection. Figure 4a averages over two cycles, 4b over five. The vertical bars are one-sigma bounds from thirty and ten measurements respectively. In the same 1224 × 1584 rendering, columns 901 and 959 have center rows 155 and 148, with approximate half bars 19 and 15.5 px. Zero is at row 347, unit values at 159 and 142 respectively. The code supplies all 9 and 7 scan centers left to right. A two-pixel center change shifts these readings by about .011 or .010.

| Setting | Shift / d | Unit residual / error | Zero residual / error | H using paper gap | H residual / error |
|---|---:|---:|---:|---:|---:|
| 60 ms | 1.021 ± .101 | +.21 | +10.11 | 1.595 | −5.68 |
| 33(4) nK before loading | .971 ± .076 | −.39 | +12.84 | 1.302 | −4.38 |

Working normal illustration conditional on fixed inputs and unit adiabatic transfer, with .05 split over three families and four pump contrasts (two reserved for bosons), gives a two-sided cutoff 2.865. With quoted vertical errors alone the log likelihood of the unit step relative to zero is 51.0 and 82.3 respectively, or 16.1 and 9.54 relative to the fixed H predictions. These are sensitivities of the plotted means only. No joint likelihood, formal discovery odds or gap exclusion probability follows from digitized data and assumed gap values. The corresponding design errors for 90% power to resolve unit versus H are .143 and .073 cells including **all** uncertainties. A reduced transport efficiency could mimic a shorter apparent step. The clocked apparatus is not the two-swap microscopic model.

Fast driving and hotter loading give much smaller shifts. The paper's approximate Landau–Zener estimate gives a 6 ms scale for (30,30) versus a fitted 5.1(9) ms. Replacing only the modeled minimum gap by H at unchanged sweep scale gives .93 ms. Matching 5.1 ms then requires about a 5.5-fold change in the sweep factor. This is a conditional consistency check with an approximate rate law. No third independent score.

**What would settle the scale question?** At fixed optical pitch, alternate two short-lattice depths and perform independent interband spectroscopy near the avoided crossing. Separately measure the spatial displacement and the relative impulse for first interference return, and monitor support recoil. The original trap and external drive can carry momentum, and a driven trapped particle need not have free relative recoil energy. If only the imposed periodicity sets the shift, the motion in cells can stay fixed while the excitation gap changes. That is what the present data and the ordinary model already suggest. A law restricted to two free, isolated, mutually recoiling systems remains untested here.
