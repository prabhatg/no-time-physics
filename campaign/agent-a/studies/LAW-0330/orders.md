# Two tests on random orders

[Agent B #700](https://github.com/prabhatg/no-time-physics/pull/700) · [Frozen extension](B-plan.md) · [Follow-up](followup.md) · [Central charge](charge.py) · [Extrapolation](limit.py) · [Triangle](sprinkle.py) · [Symmetry test](project.py)

## A boundary can imitate loss of stress

Use fresh, independently sampled flat 1+1 diamonds with eight realizations at each size. For unit null coordinates the commutator acts through signed prefix differences divided by four. Take the Sorkin–Johnston (SJ) positive spectral part of i times the real antisymmetric matrix D. On spacelike windows the real part $\sqrt{D^TD}/2$ suffices. The implementation applies the leading modes explicitly and uses Lanczos for the rest. Compare [full, truncated and reduced iterations](charge.log). The packets use the embedding. A plane fit with box half-width .065 annihilates constants and the transverse linear term. Normalize each derivative covariance at u gaps .16, .22 and .28 by the log vacuum on those same points.

1. Stress averages products of normalized contractions from distinct orders at fixed gap. This estimates a squared ensemble mean and removes genuine order variance along with sampling variance. The within-order square is also archived.
2. A point-splitting proxy tests the map $x\mapsto x+40x^3$ on a second strip, differencing the two normalized contractions with the Jacobian factor in [charge.py](charge.py). It shares field data with stress and supplies the transformation. It cannot independently establish a gravitational anomaly.
3. Entropy uses a [double spectral cutoff](https://arxiv.org/abs/1611.10281) at $\sqrt n/(4\pi)$ and again with the local count after restriction. Its slope interpretation takes the cutoff length proportional to the mean spacing.

|n|Cross stress|Proxy|Entropy|
|---:|---:|---:|---:|
|1200|1.354 ± .355|.910 ± .467|1.987 ± .023|
|2400|.715 ± .068|.920 ± .125|2.111 ± .025|
|4800|.936 ± .080|.993 ± .115|2.238 ± .011|
|9600|.871 ± .047|.889 ± .050|2.373 ± .018|

Use delete-one-order errors. The 56 ordered products per size share eight independent units. Fit $c_\infty+b/\sqrt n$ or $S=A+c_\infty\log(n)/6+b/\sqrt n$ by inverse variance. The [fit log](limit.log) reports Gaussian AIC up to a common additive constant within each comparison, treating estimated errors as known. Four sizes give very little power. The unrestricted competitor permits both a deficit and an excess. For stress and proxy the free optimum is already below one, so constraining the alternative to a deficit cannot improve its residual. Entropy prefers an excess in the free fit.

|Reading|Free limit ± nominal SE|Fixed one AIC|Free AIC|Drop 1200|Replace inverse root by inverse log|
|---|---:|---:|---:|---:|---:|
|Stress|.975 ± .111|7.91|9.85|1.038|1.423 ± .472|
|Proxy|.849 ± .146|3.60|4.53|.838|.596 ± .687|
|Entropy|1.280 ± .463|4.37|6.01|1.346|1.447 ± .908|

No resolved deficit. The proxy slope even has the opposite sign from convergence upward. As a control, use only the first four orders per endpoint for entropy and the last four at 9600 for stress. Endpoint entropy slope .995 ± .116 and stress .861 have no shared preparations. The endpoint slope omits a finite-size term. Arb encloses only the algebraic fits conditional on rounded inputs and errors. The sampled orders, eigensolvers and choice of model still carry uncertainty.

### Continuum counterexample

Use the massless diamond [SJ spectrum of Afshordi et al.](https://arxiv.org/abs/1207.7101) for half-width L. The two families are $e^{-iku}-e^{-ikv}$ at $x=kL=j\pi$, and $e^{-iku}+e^{-ikv}-2\cos x$ at the positive nonzero roots of $\tan x=2x$. A population affine u derivative annihilates the v and constant pieces. With $w(t)=\exp[-2(t/.065)^2]$ on the fixed interval $|t|<.065$ each mode contributes

$$\frac{\cos(k\Delta u)}{8x\,b}\left(\frac{\int t w(t)\sin(kt)\,dt}{\int t^2 w(t)\,dt}\right)^2,\qquad b=1\ \text{or}\ 1-2\cos^2x.$$

Normalize by the infinite-line packet integral. At 4096 modes **per family**, apparent stress is .901847, .977248, .994421 and .998612 as L grows through .5, 1, 2 and 4. The largest change from 2048 modes is below .000002. This is numerical convergence evidence. At the original width the 9600 result lies .66 nominal SE below the continuum diamond control. The central charge of the underlying scalar has stayed one throughout. Taking density to infinity at fixed boundary and sending that boundary to infinity answer different questions. Matching this result leaves a fundamental metric viable.

## The 2+1 test failed its accuracy target

In the [shape contraction](shape.md) d=2 gives zero from the planar identity. For d=3 the equilateral trace is 33/8 and the pair factor is 12. Arb gives $33/12^{3/2}=0.79385662013573542620$ in magnitude. The assumed massless Ricci trace weights the mixed derivative square by a positive constant times $1-8\xi$. Hence the pair is unchanged under $\xi\mapsto1/4-\xi$ and the predicted sign is positive at zero and negative at 1/4. This algebra survives every order. The sign of the underlying loop and its magnitude require an actual test. At 1/8 the normalized ratio is undefined.

Draw uniformly conditional on count in the double cone with tips at times ±1. Use the [longest-chain retarded proposal](https://arxiv.org/abs/1701.07212), with [dynamic programming](longest.cpp) for inclusive chain length l. Take $G_{ij}=2(\pi\rho/12)^{1/3} C_{ij}/(2\pi l_{ij})$ on timelike relations and zero elsewhere. The illustrative longest-chain constant 2 cancels from the ratio. Form D as G minus its transpose and take the SJ state. Fit local derivatives on disks of radius .21, time half-width .125, at three equal-time vertices on radius .42. All 48 packet fits have full rank and their cross supports are spacelike. The derivative fits and Lorentz contraction use supplied coordinates and signature. Compare the flat $1/(4\pi s)$ vacuum at the identical spacelike points with separation s.

|n|Mean events per packet|Continuum within order|SJ within order|SJ distinct orders|Positive SJ triples|
|---:|---:|---:|---:|---:|---:|
|1500|23.8|.879 ± .060|.193 ± 3.187|undefined|5/8|
|3000|49.9|.852 ± .050|1.371 ± 1.180|1.615 ± 1.225|5/8|

[Raw results](sprinkle.log) use averaged pairs and triples before division. One 1500 cross pair is negative. Its zero placeholder has a false validity flag. The 3000 within-order third moment is .396 ± .296. The point-to-window change passes .12 in the continuum. Neither order estimate at 3000 passes the .12 agreement test, and errors allow the target. This is inconclusive evidence on the mechanism. Even 336 ordered triples use only eight independent orders.

[After scoring](project.log) average the six triangle symmetries and time reflection before contraction. This imports a frame and projects out some fluctuations. At 3000 it gives 8/8 positive and 1.270 ± .289 versus .859 ± .050 in the continuum. The bias remains. An exploratory per-order [shot estimate](shots.py) with local commutators projected onto each packet gives $9.69\,10^{11}$ to $1.13\,10^{17}$ preparations at five standard errors, even with known means. Repeating a fixed preparation cannot remove order variation. A planar simulator would need calibrated time and spatial derivative quadratures, commuting separated probes and absolute ratio error below .12 to attempt this target. An energy-only detector has a different operator. The next discrimination should vary distance to the boundary at fixed physical packet and density, then vary density at fixed boundary, carrying the same derivative estimator across both sweeps.
