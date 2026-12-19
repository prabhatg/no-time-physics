# Boundary and material controls

## Residual stress in 1+1 dimensions

Keep the parent null windows in physical units and the same [positive spectral construction](https://arxiv.org/abs/1207.7101). The large continuum diamond half-width 8 test gives **.999653493** at 16384 modes per family against the prior .999653 ± .000002. Change since 8192 modes is .000000178 against .0000005 allowed. The parent inverse-root stress limit .975 ± .111 remains compatible with one. The new test concerns boundary dependence.

For each cell of the crossed design draw 12 independent orders. The [implementation](boundary.py) normalizes the measured derivative contraction against the flat vacuum evaluated at the same embedded points. It averages products from different orders at the same gap, then averages three gaps. As in LAW-0330 this estimates the square of the ensemble mean, discarding physical order scatter as well as sampling noise. The [errors](boundary.log) delete one whole order.

|Half-width|Count|Continuum|Order stress|Residual|
|---:|---:|---:|---:|---:|
|.5|1200|.90185|1.7162|+.8143 ± .5814|
|.5|2400|.90185|1.0310|+.1292 ± .1565|
|.70711|2400|.95332|1.1310|+.1777 ± .1272|
|.70711|4800|.95332|.87295|−.0804 ± .0533|

Doubling density at fixed boundary changes the mean residual by −.472 ± .309. Doubling volume at fixed density changes it by −.423 ± .309. The difference of differences is .427 ± .618. None passes the two-SE threshold. With the high variance in the first cell this cannot establish a vanishing effect.

## 2+1 free-field test

Use [longest chains](https://arxiv.org/abs/1701.07212) and the positive spectral state on random diamonds. Keep the embedded derivative fits and Lorentz contraction of LAW-0330. The coefficient 2 for longest-chain conversion is supplied and cancels from normalized ratios. All three spacelike packet pairs must have positive mean quadratic contractions before dividing the connected third moment by their geometric product's square root. A zero placeholder after validity bit 0 means undefined. No ratio error is quoted where any leave-one-out estimate fails.

For a directed edge u the free mixed derivative matrix is proportional to $I-d uu^T$. Three coplanar edges with successive cosines x,y,z have loop trace $-2d+d^2(x^2+y^2+z^2)-d^3 xyz$. For d=3 an equilateral triangle gives 33/8 and a right triangle gives 3. Ratios are $33/12^{3/2}$ and $24/12^{3/2}$. In d=4 the isosceles zero at $\sqrt{2\sqrt3-3}$ follows from the same contraction, with its algebra rechecked in [Sky.lean](Sky.lean). No independent gravitational coupling is measured by that zero.

[Shape trial](tri.log) uses eight orders of 3000 points. All actual supports were spacelike. At half-time .125 the right triangle gives 1.260 ± .323 versus .57735. Its matched continuum value .602 ± .057 passes the .12 gate. The equilateral control gives 1.369 ± .727 against .79386. At guaranteed spacelike half-time .08 the right estimate even changes sign to −.097 and has an invalid jackknife denominator in at least one deletion. Keep this as a failed free-field calibration.

[Equilateral density trial](density.log) keeps absolute packet size fixed and doubles the volume independently of doubling density. Use eight independent hosts per cell, including the same baseline as the shape trial.

|Relative volume|n|Continuum ratio|Order ratio|Raw order third moment ± SE|
|---:|---:|---:|---:|---:|
|1|1500|.837|5.360, unstable|1.443 ± .892|
|1|3000|.842|1.369 ± .727|.539 ± .262|
|2|3000|.861|undefined|−.066 ± .522|
|2|6000|.873|1.638 ± 1.029|.537 ± .225|

One negative pair at the larger boundary prevents a full ratio contrast. The raw triples at matched high density agree closely across boundaries. Their uncertainties and failed denominator preclude a reliable density-only trend. The supplied embedding, state and frame leave a fundamental metric entirely viable.

## Additional material tests requested in review 702

[Operator definitions](sectors.py) · [Values](sectors.log) · [Mass convergence](mass.log)

1. Split the open charged chain's dilation operator $2LV+mM$ into three commuting groups. Use the same staggered mass and unit coupling with inverse temperature times gap .8. At relative length one and n=4,6 the massless U(1) cubic is .000508 and .000536. At length 1.5 it is .001667 and .001575. Equal site density n/L=4 gives a factor of about 3.10 difference. This response depends on the boundary and grouping.
2. The first bracketed SU(2) sign crossings in m over [0,.6] at the same four settings are .28808, .21798, .38274 and .36476. Equal density also fails to collapse the two masses. Open singlet chains in one space dimension provide no nuclear spectrum.
3. For the Schwinger squared gap use two-state targeting, five sweeps and retained dimension 40. Extend the box to $1.5$ in the cubic test above and separately to $1.2$ in the [mass test](mass.py). At relative length 1 the direct errors for 20 and 32 sites are −.748% and −.260%. At length 1.2 they are −.792% and −.284%. The 20-site short box and 24-site long box have identical spacing but differ by .211 percentage points. Linear inverse-size fits on 20,24,28,32 give +.567% and +.579%. The earlier +.230% used a later four-size window through 40 sites with larger retained dimension. It is not a universal error estimate.
4. Keep the same annular response at spectral cutoff 32. Use paired Gaussian length fluctuations and independent Poisson mark channels. At densities 4000, 40000 and 400000 per span the raw RMS ratios are .94430, .79054 and .71438. Subtracting the expected Poisson variance gives .72650, .70461 and .70256 against .70229. This varies sensor density, distinct from the event density in a spacetime model.
5. Differentiate the thermal image sum for the free energy-density pair as in LAW-0330. At unit distance the largest absolute reflected-minus-minimal split on the declared interval $0\le Tr\le2$ occurs at the upper endpoint with signed value −.06548. This is a bounded search, with no claim of a universal optimal temperature.
