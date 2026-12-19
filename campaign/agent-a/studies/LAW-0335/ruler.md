# Predicting shear and testing the ruler

[Forecast](plan.md) · [Phase intervention](flux-plan.md) · [Evaluator](compact.py) · [108 cases](pairs.csv) · [Summary](compact.log)

## Current-only shear prediction

Compactify y with circumference L and phase $2πf$. At timelike $s=\omega^2$ and zero external spatial momentum the modes have $k_n=2π(n+f)/L$, $s_n=4(M+k_n^2)$. Only open pair channels enter. A unit transverse current has matrix element $2p_x$ and the normalized xy metric polarization has $\sqrt2 p_x k_n$ up to sign. With $p_x=\sqrt{s-s_n}\cos\phi/2$, the angular averages of their squares are $(s-s_n)/2$ and $(s-s_n)k_n^2/4$. Radial integration of $\delta(\omega-2E)/(4E^2)$ against $d^2p/[(2π)^2L]$ gives $1/(8π\sqrt{s}L)$. Thus

$$D(s)=\sqrt{s}ρ_J(s)=\frac1{16πL}\sum_n(s-s_n)_+,$$
$$8\sqrt{s}ρ_{2,xy}(s)=(s-4M)D(s)-2\int_0^s D(u)du,\qquad
-4\partial_Mρ_{2,xy}=(1+L\partial_L)ρ_J.$$

The first equation for shear follows because subtracting twice the area of each ramp leaves the ramp multiplied by $4k_n^2$. The derivative is taken away from thresholds at fixed f. The same proof holds for any degenerate set of unit-charge modes with the same matrix elements. No estimate of G enters. The source is a metric perturbation of matter, not a gravity measurement. Absolute calibration of both probes, mass and frequency, polarization, compact direction, equilibrium preparation and free dispersion are supplied.

The current integral and direct angular calculation agree to $5.0\,10^{-16}$ absolute across the 108 cases. The derivative error normalized by max(1,signal) is below $1.8\,10^{-10}$. Twelve closed cases predict silence, with no inferred mass. For nonzero D solve for M. In a mixture this returns the current-weighted mean of the squared masses. With 1 and 4, it moves from 1 at s=7 to 2.356 at 100. The predicted shear at fixed s is bounded by substituting the lightest and heaviest M. A neutral complex field at 4 adds 32.1% at s=40 while leaving the full electrical record unchanged.

An independent covariant rival adds $\lambda R^{\mu\nu}(D_\mu\phi)^*D_\nu\phi$ to the kinetic term. On a flat background even arbitrary external connection probes miss it. For a timelike transverse shear, $\delta g^{ij}=-h^{ij}$ and $\delta R^{ij}=-s h^{ij}/2$, so at fixed external metric convention the cut changes by $(1+\lambda s/2)^2$. At $\lambda s=.1$ the excess is 10.25%. This is an off-shell source test. An on-shell Ricci-flat gravitational wave would miss this term. Flat conservation laws alone do not determine the coupling to tidal or Ricci sources.

## Temperature and labeled length

For an ideal free equilibrium pair at zero chemical potential let $n=(e^{β\omega/2}-1)^{-1}$. The positive and negative strengths are $(1+n)^2ρ_J$ and $n^2ρ_J$. The ratio gives $e^{-β\omega}$, while their difference is $(1+2n)ρ_J$. Remove that frequency-dependent multiplier **before** integrating D. Using raw thermal differences gives an absolute error up to .02885. No zero-frequency transport, linewidth or dark counts enter. One open reading at s=7 calibrates β, cross-checked at 11 and 31. Ideal rate ratios presuppose a calibrated gap and equal exposure. For independent Poisson counts the approximate relative uncertainty of β is $\sqrt{1/N_++1/N_-}/(β\omega)$. At s=7, β=1.3 a 1% target costs roughly 870 rare counts and 27,300 common counts. A silent channel cannot set the clock.

Use the directed consecutive branch n=0,1,2 and $z_n=β^2s_n$. Then $A=(z_2-2z_1+z_0)/2$, $L/β=4π/\sqrt A$, $f=((z_1-z_0)/A-1)/2$, and $mβ=\sqrt{z_0-Af^2}/2$. For the prescribed example these are 3.846154, .17, and 1.3. The held-out $z_3=3z_2-3z_1+z_0=114.031647$. A directed ladder requires independent mode identification. These are synthetic threshold locations from a free field, with no noisy edge-finding claimed.

After subtracting infinite volume the **zero-temperature** complex scalar gives

$$V=-\frac{m^2}{π^2 L^2}\sum_{j=1}^\infty \frac{\cos(2πjf)}{j^2}K_2(jmL),\qquad P_y=-\partial_L(LV).$$

This follows by expanding $\log(1-2\cos(2πf)e^{-LE}+e^{-2LE})$ under $\int p^2 dp/(2π^2 L)$. Compare the recovered-parameter sum (150 terms) against direct supplied-parameter quadrature to p=50 and its derivative. At m=1, L=5 the predictions −.00001035385 and −.00007044463 agree to $2\,10^{-17}$ numerically. The unknown vacuum offset remains. The finite-size difference takes the continuum cutoff limit and is separate from the regulated absolute tadpole in [matter.md](matter.md).

## When two sizes are indistinguishable

* At $(L,1/4)$ and $(2L,1/2)$ the absolute momenta are the same odd multiples of $π/(2L)$. The larger circle has twice the multiplicity canceled by its inverse volume. All the specified current and shear spectra, their thermal pair factors and finite vacuum energy and pressure densities agree. The signed winding derivative of V differs (.00013519 versus zero at L=5 for the smaller circle). An extra .01 turn changes the difference in current at s=7 to −.00004821.
* At L with external SU(3) phases $(-1/3,0,1/3)$ the union of shifted lattices equals the momentum lattice at 3L. Three periodic copies there give the same per-volume weight. The vacuum winding sum keeps only multiples of three, implementing the same identity. The fundamental trace of the holonomy is zero versus three for the identity background. This is a color probe of free fundamental fields with common Abelian charge. No dynamical gluons, confinement, hadron masses or nuclear equation of state follow.
* Shift the same directed line through $-h,0,h$ in calibrated flux turns, without an integer assignment. Write $C=(z_-+z_+-2z_0)/2$, $B=(z_+-z_-)/2$. Then $L/β=4π h/\sqrt C$ and $4(mβ)^2=z_0-B^2/(4C)$. Predict $z(2h)=z_0+2B+4C$. All three directed branches pass. For $h=.01$ the absolute per-reading bound $C(1-1/1.01^2)/2=1.05\,10^{-5}$ suffices for 1% accuracy in L/β since $|\delta C|\le2\max|\delta z|$. Branch tracking and common calibration are necessary. If the charge or flux gain doubles with L the curvature alone cannot separate them.

## Order counts, with no spectroscopy

[Rank tests](sample.py) · [Trials](ranks.dat). The two oriented null chain orders are supplied. Each marginal rank divided by N, centered at its bin midpoint and mapped to [−1,1], estimates u or v. Half-sums and half-differences estimate coordinate t and x. This tests the **reader** conditional on a realizer. It does not find a realizer for 320,000 unlabeled events. Fixed-N sampling is the Poisson law conditional on count. Twelve paired families give the following coordinate RMS errors with nominal Student 95% half-widths.

|Metric|20k time / space|80k time / space|320k time|320k space|
|---|---|---|---:|---:|
|Flat|.00420 / .00426|.00186 / .00203|.000932 ± .000175|.000895 ± .000235|
|Temporal factor|.02124 / .01877|.02064 / .01814|.02063 ± .00022|.01812 ± .00021|
|Spatial factor|.01877 / .02149|.01837 / .02094|.01814 ± .00017|.02068 ± .00021|

Flat means fall by factors .44–.50 on quadrupling N. The last paired changes for both curved worlds include zero. Nonuniform marginal ranks target cumulative probabilities. They need a density reconstruction to become metric coordinates. In flat space a marked timelike interval of half-height .5 gives fractional duration RMS .000855 and an independent choice of half-height .3 for a round trip gives radar length RMS .002424 at 320k. Both use square roots of count fractions, so they share density calibration and overlapping events. The second adds stationarity, unit signal speed and a marked reflection. These are separate readings with shared assumptions. An overall rescaling of lengths and durations with inverse-square density compensation in 1+1 leaves these statistics intact.
