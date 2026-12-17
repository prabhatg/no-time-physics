# Two descents into the broken phase

[Parameters](cases.py) · [summary](summary.log) · [initial ensemble](run.py) · [evolution](fields.cpp) · [maps and tensors](spectrum.py) · [late projection](late.slice) · [convergence stresses](../supplement.log)

## Measured changes

Times below are dimensionless s=mσt. Each row averages w and the angular energy share over the last 80 units, sampled every .25. E3 is the energy fraction on sites whose smoothed density exceeds three times the mean. P3 counts only the portion on sites exceeding the threshold in three consecutive blocks of duration 10. UV is the largest sampled kinetic plus gradient energy in modes with any component beyond two thirds of Nyquist, divided by total energy. All results are numerical. These are correlated tests of one model, not confidence intervals.

| Run | Grid, width | End | Gradient onset | w | Angular | E3 | P3 | UV |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| base | 32³,32 | 240 | 106.25 | .03994 | .02550 | .3311 | .1949 | .00150 |
| fine | 48³,32 | 240 | 106.25 | .04113 | .02220 | .3237 | .1864 | .000024 |
| box | 48³,48 | 240 | 106.25 | .04362 | .02926 | .3386 | .1785 | .00149 |
| seed | 32³,32 | 240 | 106.25 | .03497 | .01301 | .3456 | .1727 | .00174 |
| late | 32³,32 | 640 | 106.25 | .25805 | .60133 | 0 | 0 | .01040 |
| long | 48³,32 | 640 | 106.25 | .25734 | .59674 | .000034 | 0 | .000116 |
| only, radial | 32³,32 | 640 | 106.25 | .10573 | .00008 | .0868 | .0281 | .01383 |
| fall | 24³,40 | 2240 | 1881.5 | .24031 | .50934 | .0015 | .00006 | .26105 |
| half, smaller step | 24³,40 | 2240 | 1881.5 | .23902 | .50063 | .0027 | .00030 | .26008 |
| resolve | 32³,40 | 2240 | 1935.75 | .23398 | .47747 | .0147 | .00594 | .15959 |
| deep | 48³,40 | 2240 | 1950 | .18678 | .26962 | .0323 | .00592 | .02312 |
| launch | 24³,40 | 2240 | 1870.5 | .24995 | .53177 | .00043 | 0 | .2672 |
| wide | 32³,56 | 2240 | none | −.99936 | <10⁻⁹ | 0 | 0 | <10⁻²⁰ |
| extend | 32³,56 | 3440 | 2265.75 | .26498 | .52080 | .00007 | 0 | .52934 |

**Half-energy launch.** Start the doublet at its outer turn, e=.5. The first 1% gradient crossing comes after 13 returns of the mean X, before the 14th. The reference period is 7.86329/m. At L=32 the diagonal mode with index (1,1,1) has κ=.34009, outside the very narrow certified shell. This observation is consistent with the instability, not a direct test of the continuum 19-period bound. Halving the step changes the early pressure by .0000045. Raising the seed cutoff from .9 to 1.3 gives .03528 and onset 106.75. With no noise there is no onset and w=−.12796 in this window.

The pressure tests at both resolutions miss the radiation interval [.28333,.38333]. Even at the lower threshold E2 decreases from .467 to .0128, compared with .198 in the radial control at late time. The late fraction above five times the mean vanishes on both grids with angles. At s=635 the radial control still has seven peaks above three times the mean, against zero with angles on both grids. The masked energy at fixed sites survives at least three 10-unit averages early, then becomes undetectable by that test in [560,640]. This gives no individual lifetime. Migrating peaks can be missed, different peaks can cross the same site and no persistent object is identified just by a threshold. No extrapolation of a decay time to H⁻¹ is justified. The intervention sets transverse seeds to zero without changing the radial draws. It confines evolution to the real line, including possible sign flips. Link phase energy across a flip explains its tiny nonzero angular diagnostic.

**First descent.** Start on the steep outgoing trajectory at x=.03, x′=x²√(2−x⁴)/4, e=1 before adding seeds. The first visit to the minimum is followed by a long return near the flat top. The run named launch changes both the point to .05 and the seed to 269. This is a proxy for the last fall, with no evolution of the full primordial quantum state from inflation. The conservative launch neglects Hubble work before the start. Small energy offsets can alter dwell times drastically. The time-step repeat agrees at fixed resolution, but the difference .0472 between resolve and deep **fails** the predeclared .03 pressure tolerance. The wider box misses breakup at the common endpoint. Extending its trajectory finds breakup, followed by unacceptable UV contamination. Do not interpret its late pressure as continuum physics. Aligning [208,288] after each crossing gives coarse estimates .171, .200 and .175 for fall, resolve and deep. This post-hoc check does not reverse the failed test. The angular fractions still disagree. Neither a universal breakup time nor a continuum radiation fraction follows.

## Equations, state and reproducibility

Use M=2.435×10¹⁸ GeV, f²=.938272 GeV × M, G=1555848.307 GeV and m=√32 G²/f=9059.32 GeV. Write u=(X,Y)/f, comoving coordinates in 1/m units, a(0)=1 and h=H/m. The same leading action as the [pressure identity](../analytic.md) gives

    u″ = ∆u/a² + |u|²(1−|u|⁴)u/4 − 3h u′
    (ln a)′ = h = 6.335476420×10⁻¹¹ √e.

Keep the homogeneous Friedmann constraint sampled every .25. Use symmetric expansion and friction half steps around a fourth-order Yoshida splitting of the frozen Hamiltonian with periodic nearest neighbors. The entire method is not fourth order in expansion. The leading O(2) model omits explicit chiral, trace, charged and metric perturbations, scattering into other fields and quantum backreaction. The [radial band check](../logband/README.md) cannot bound all of those effects during nonlinear evolution. The largest |Δe/e| stays below .001. This does **not** resolve the tiny physical Friedmann work against integration error. For expansion use the integrated stress and ln a, never a difference of total lattice energies.

Generate opposite Fourier coefficients as conjugates with PCG64 seed 268 unless specified, independent Cartesian components, no zero mode and cutoff κ≤.9. For each positive-frequency component use ⟨|δu_k|²⟩=(m/f)²/(2ω_k L³), velocity variance ω_k² times this value, continuum ω_k²=κ²+C with radial C=x²(7x⁴−3)/4 or transverse C=x²(x⁴−1)/4. Exclude a mode if either frequency is not real positive. Remove net global charge by a uniform transverse velocity offset. Identical L, cut and seed give matched Fourier coefficients across resolutions. Changing L or cut changes random draw assignment. This finite classical Gaussian ensemble is unrenormalized. It omits vacuum modes outside the cutoff and assumes an instantaneous state.

Each .csv gives decimated spatial summaries at spacing 1, 2 or 8. Use .log for the full-rate averages. The two w columns are final 80 and 40 units. The virial cross-check includes the endpoint derivative but omits the tiny explicit 3hU term and uses a ratio of averages. Angular share is the local tangential velocity energy plus link gradient energy remaining after subtracting the radial-difference term. The .phase files sample winding plaquette counts, mean unit-vector coherence, UV and kinetic plus gradient share at κ≥1.4 every 40 units of the stored window. Winding counts depend on grid and sampling. They are not string densities. Nonzero winding in a few frames is no proof of a surviving defect. The .masks files average local energy for 10 units then smooth with a periodic Gaussian of width .75. Count peaks over a neighborhood of radius roughly 2. The .slice files are projections of the last block. Global gradients include a⁻². Local masks, peaks and squared concentration use a≈1, below 5×10⁻⁷ fractional gradient correction over the longest run.

## Tensor estimator

Fourier project the two-component central-gradient product onto two transverse traceless polarizations of norm one for all signed modes, remove DC and use complete bins with upper κ∆x≤2.5. For the short source window neglect redshift and solve the linear tensor wave equation with source 2(f/M)² times this projected stress. After switch-off the free energy per bin in G⁴ units is

    B = 16(f/M)² Σ_{k,λ} |∫ ds exp(iκs) [∂ᵢu·∂ⱼu]^{TT}_{k,λ}|².

Here m²f²=32G⁴ and the spatial FFT is normalized by the number of sites. Start at the saved-window origin plus 20. The .gw columns integrate over log bins of width .25 with sin² tapers of width 20 and 40, and an abrupt edge control. Sample spacings range from .25 to 1. This estimate can contain active-source, aliasing, temporal window and finite-box effects. [Detector conversions](../detectors/README.md) supply the redshift hypotheses. The [deep comparison](../supplement.log) gives a prompt 52.64 MHz shell with only 12 signed modes, Ωh²=1.72×10⁻²⁴ per log interval. Its fixed-band integral is 9.00×10⁻²⁵ against 7.46 and 9.90×10⁻²⁵ in the other two spatial grids. The peak remains unresolved.
