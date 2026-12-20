# Do earlier readings predict later response and vacuum noise?

[Initial experiment](trial-plan.md) · [Samples](trials.dat) · [Evaluator](trials.py) · [Summary](trials.log)

## Two release bins and a held-out third

Use standing-wave drives at the origin in the previous finite-cluster model. For a source mode $\cos(p x_1)$ the Fourier frequency is $\omega=\sqrt{p^2+m^2}$. Average the reception time over a bin of width d=.1. Release an impulse of unit time integral uniformly in the same bin shifted earlier by jh with h=.25, j=1,2,3. Integrating the free retarded mode gives
$$
G_j=A\sin(j\omega h),\qquad A=\operatorname{sinc}^2(\omega d/2)/\omega .
$$
Here sinc is $\sin x/x$. The smeared free vacuum variance is A/2. The averaging does not overlap the two gates or introduce other frequencies. Use $C=G_2/(2G_1)$ and predict $G_1/(2\sqrt{1-C^2})$ and $(4C^2-1)G_1$ without the reference answer. Score variance relative to A/2 and third-lag error in units of A against both measured and exact third lags. Invalid readings get infinite loss. The original pulse inputs are in [the protocol](plan.md).

Each [trial](trials.py) draws an active event of the earlier marked ensemble, including silent roles, and exactly thins the auxiliary pilot counts for nonzero contributions. The trial index starts from zero. After sample count and index the 18 values are ordered by lag, momentum and mass. Each of 64 batches shares histories across the measurements. A separate direction-integrated quadrature uses 16 midpoint times per gate, 64 interior radii and the exact conditional Bessel mark.

|p/π|m|Admissible at 65,536|Median variance error|Median third error vs reading|vs exact|
|---:|---:|---:|---:|---:|---:|
|1|0|64/64|.764%|4.54%|4.36%|
|1|3|64/64|1.58%|7.91%|8.49%|
|2|0|64/64|1.70%|3.12%|1.79%|
|2|3|64/64|2.90%|8.58%|3.71%|
|3|0|64/64|3.56%|12.53%|12.13%|
|3|3|59/64|14.04%|30.12%|34.01%|

**All 12 settings fail the joint test**, including the six at 4096. The largest variance error among the deterministic quadrature controls is below .1%. A random perturbation of the lag ratio is particularly costly as $|C|\to1$.

## Directed experiment after the miss

[Follow-up plan](strata-plan.md) · [Code](strata.py) · [Trials](strata.dat) · [Scores](strata.log)

Use 8192 scrambled Sobol points per term and lag. Draw t, the difference of two independently sampled bin times plus jh, with radial fraction r and polar cosine u. At a direct point read $t\cos(ptu)$. At an interior point subtract $m^2t^3r^2 h_N\cos(p tru)/2$ from the two-step volume. N has mean $16t^2(1-r^2)$ for the specified prior pilot rate. The first massive test samples pilot counts independently conditional on the endpoints. The second transforms the fifth scrambled coordinate through the Poisson quantile with the known interval. The latter is an oracle. Both require a known cone, radial measure, gates and rescheduled emission. Each row stores three lags, then three momenta, then massless, independent-pilot and oracle controls, all nested in that order.

The six massless or independent-pilot settings pass the median gates. At $p=3\pi,m=3$ the independent-count median errors are .1895% for the variance and .5555% for the measured third lag. Even its 95th percentile variance error is .4534%. This result uses 49,152 scheduled endpoints and a different sampling law. It is a numerical integration and apparatus design comparison. The old order did not supply these directed endpoints or the required affine information.

## Finite invariant cone and two spectral state rules

[Detector protocol](receiver-plan.md) · [Estimator](slab.py) · [Raw trials](slab.dat) · [Scores](slab.log) · [Independent continuum audit](soft.md)

Use the massless [invariant receiver](receiver.md) at fixed momentum p=π. Project time onto 64 normalized indicators of width d=1/16 over T=4. A positive-lag entry j of the projected commutator is estimated from independent receiver queries with
$$
\frac1\kappa\sum_{r\ {\rm in\ cone}} (1-|r/d-j|)_+\,\operatorname{sinc}(pr).
$$
Only radii within one cell of jd need sampling. The triangular weight integrates the common time origin. The sinc averages directions exactly. Conditioning on direction-averaged observations and sharing a single estimated value across all entries of the same lag use spatial and temporal homogeneity. Opposite lag entries are set by antisymmetry. The mean is $d\,\operatorname{sinc}^2(pd/2)\sin(pjd)/p$. Independent clouds for distinct lag estimates do not define a joint microscopic scalar field. They give one finite random commutator with a positive matrix state.

Take the positive part of $i\Delta$ or of $if\Delta f$ with f=1 on the inner unit and smooth to zero at the ends. On a fractional distance z through the taper the latter uses $1/(1+\exp[-1/z+1/(1-z)])$. Both rules are fixed before projecting onto the final detectors. Use the compact temporal signal $h=\sin^4(\pi t')$ on the middle unit and $h+h''/p^2$ normalized to the signal's cell L² norm. The latter has zero free vacuum variance by integration by parts. The reference signal variance is $|\int h e^{ipt}dt|^2/(2p)$. Rows contain κ, draw, hard signal error, hard null error, smooth signal error, smooth null error, all relative to that single reference. The 95th percentiles are in the log.

|κ|Hard signal median|Hard null median|Smooth signal median|Smooth null median|
|---:|---:|---:|---:|---:|
|256|9.40%|16.00%|8.22%|14.00%|
|4096|2.58%|4.42%|3.00%|3.53%|
|65536|.342%|1.049%|3.18%|.890%|
|Mean matrix|.641%|<.000001%|3.69%|<.000001%|

Both rules miss the joint median threshold at every tested finite intensity. Increasing the intensity alone does not remove smooth-window bias. At 65536 the hard rule passes both readings simultaneously in 30 of 64 trials and the smooth one in none.

## Higher dose and a deliberately detuned probe

[Second forecast](follow-plan.md) · [Code](follow.py) · [Trials](follow.dat) · [Log](follow.log)

At T=8 and κ=$2^{20}$, keep d and the inner unit. This time one independent array of Poisson counts over disjoint radial cells supplies all lags in each trial. Conditional on each count, integrate the two adjacent triangle pieces against $\sin(pr)/p$ analytically. This explicitly changes the covariance across lags. Rows give p, trial and the previous four errors. Each p uses the same radial histories.

|p|Hard medians, signal and null|Smooth medians, signal and null|Hard both <1%|Smooth both <1%|
|---:|---:|---:|---:|---:|
|π|.371%, .343%|.379%, .315%|64/64|64/64|
|2.7|1.960%, .308%|.959%, .286%|0/64|42/64|

The smooth rule passes the new median criterion on both modes. At 2.7 its signal error on the mean matrix is **1.158%**, and the finite-sample 95th percentile is 1.156%. The shift in median happens to help. This is no uniform 1% guarantee. The [large-slab results](soft.md) use separate continuum probes. Also see the [future test](local.md), where a globally selected state changes its past covariance under a change in the future geometry. The [two-lag rule](preparation.md) is a past-only competitor, conditional on spectral assumptions and preparation resources.
