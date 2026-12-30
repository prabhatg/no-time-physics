# LAW-0496 · Independent gravity check

Primary source is C. Overstreet et al., [Science 375, 226–229 (2022)](https://doi.org/10.1126/science.abl7152), [accepted article](https://par.nsf.gov/servlets/purl/10340035N), Figs. 1–3, Eqs. 1–2, note 17. I transcribed the two residuals in the text on p. 228. I could not retrieve the [replication archive](https://doi.org/10.7910/DVN/O9IS7Y) through the Dataverse access screen. The following uses summary data.

## What changed

Two vertically separated Rb-87 ensembles form a 24 cm baseline gradiometer. Take upper minus lower interferometer, with a 1.25 kg tungsten ring installed minus absent. Vary launch height. Rx measures upper-arm apex relative to the source center. The 52ℏk interferometer has T = 0.82 s, peak split about 25 cm. Two 4ℏk gradiometers track each arm using small separations. Figure 2C estimates the residual as the 52ℏk signal minus 13/2 times the sum of both 4ℏk signals. It combines separate measurements.

| Rx | Measured residual (mrad, 1σ) | Residual / σ for zero | Gaussian two-sided p |
|---|---:|---:|---:|
| 4 cm | −125 ± 24 | −5.208 | 1.91 × 10⁻⁷ |
| 9 cm | −182 ± 28 | −6.500 | 8.03 × 10⁻¹¹ |

Both zero response and a response consisting entirely of the measured deflection terms predict zero residual to the experimental accuracy. These two retrospective checks share apparatus and use highlighted points. No combined p. The authors report a 7σ result for their full residual analysis. Their separate Figure 2A comparison of 52ℏk data to a calculated midpoint model gives 13σ and 19σ discrepancies, while the full ordinary semiclassical QM prediction gives reduced χ² = 0.6. Those are published results.

The 52ℏk signal uses at least 20 shots per point with typical 30 mrad single-shot uncertainty. The 4ℏk data use at least 100 shots per point and dominate residual uncertainty. Model bands reflect source position uncertainty. Reversing the detection fringe addresses imaging systematics. Installation differencing suppresses common Earth gradients. The authors used a magnetically screened region and checked tungsten magnetism. A change in correlated support, laser or stray-field conditions between runs would survive common-mode subtraction. I lack the apparatus covariance to refit such effects.

## Independent approximation and failure

Run `python3 gravitycheck.py`. The calculator integrates the on-axis Newtonian potential of a uniform 170° annular sector (inner/outer radii 68/78 mm, thickness 30 mm). Integrating the angular coordinate cancels its extent against density normalization at fixed mass. For each axial slice the radial integral is the difference of the two edge distances. Integrate along the thickness analytically. V in the code includes m/ℏ. Integrate V(top) − V(bottom) along unperturbed trajectories to first order in the source field, then subtract the second ensemble, 24 cm below. Estimate the midpoint term both by the mean endpoint gradient times separation and by the finite 4ℏk probe construction. Simpson integration with 2048 and 4096 intervals per side agrees within 10⁻⁸ in each output.

With signed time t relative to an instantaneous mirror, peak split D and assumed apex delay a ≥ 0, use

- d = D (1 − |t|/T)
- z(top) = Rx − g(t−a)²/2 + D(t−|t|)/(2T)
- z(bottom) = z(top) − d

The table gives approximate residuals using the finite probe subtraction. Delays are sensitivity scenarios. None was fitted or measured here.

| Rx | a = 0 | 0.1 s | 0.2 s | 0.3 s |
|---|---:|---:|---:|---:|
| 4 cm | −223.3 | −238.0 | −197.7 | −154.8 |
| 9 cm | −274.6 | −249.3 | −177.5 | −90.9 |

All entries in mrad. At zero delay full 52ℏk responses are −268.5 and −200.6 mrad. The predicted residuals miss by 4.10 and 3.31 reported errors if one ignores model uncertainty. The simplified reconstruction fails quantitatively. The finite probe correction is under 1 mrad here. Exact trajectories, timing, source alignment, pulse sequences and experimental averaging matter. Numerical convergence alone cannot validate the geometry. These misses supply no evidence against the authors’ apparatus calculation.

## Information about the source

Installation history is macroscopically distinguishable. A preparation record can give orthogonal programs, making the fidelity ellipse trivial. Changing launch height also changes the probe. A subtracted phase from three gradiometers cannot serve as one complex coherence. The main paper supplies no verified nonzero lower bound on joint program root fidelity or launch-normalized complex contrast pair for this test. Fringes alone do not determine them. No gravitational source path distinguishability follows. An ordinary potential with external timing accounts for the reported signal. The device does not directly read a Compton clock or test redshift universality.

An illustrative future experiment could use the upper interferometer alone and a fixed apparatus with a displaceable source. In a frozen pure Gaussian source of rms width σ, linearize its phase in position with slope S. The branch impulse difference has magnitude ℏ|S| and the contrast factor is exp(−σ²S²/2). The centered toy at 9 cm gives |S| = 1.3885 rad/m, or 1.46 × 10⁻³⁴ kg m/s per atom. Even a hypothetical σ = 1 μm gives contrast loss only 9.64 × 10⁻¹³. This is a design scale, with no claim of measured recoil or packet width. A translated pair separated by b has ideal root fidelity exp(−b²/(8σ²)). Independent calibration must include all accessible setting records, supports, radiation and shared references. Measure both quadratures over every launch including losses. A classical random position with the same distribution reproduces this phase average. Distinguishing a coherent source would require another observable sensitive to off-diagonal position coherence.
