# A phase detector can confuse two distinct distances

[Detector protocol](probe-plan.md) · [Boundary forecast](probe-extra.md) · [Random orders](probe.dat) · [Product grids](probe_grid.dat) · [Checks](probe.log)

**The spatial contrast for separations .56 and 1.44 is identical in the finite-diamond continuum state at half-size 1.** The two temporal contrasts are different. The equality follows from a periodic kernel in the spatial channel. It needs neither a fitted infrared constant nor a chosen number of retained modes. It is a property of this massless 1+1 vacuum and apparatus.

## What the apparatus reads

Let $u=t+x,v=t-x$. In the null square $[-L,L]^2$ average the field over boxes of full null width $w=.36$ centered at opposite points on the time or space axis, separated by $d=.56$ or $1.44$. Box membership comes from supplied marked tips. Each pair has strictly ordered or mutually spacelike supports. The reader uses counts and order comparisons inside the entire host. The reference vacuum additionally uses the two null orderings. All boxes were populated on all 16 samples, with minimum count 23 at n=1024 and 7 at 512.

Use a Ramsey coherence between two branches coupling with strengths ±1/2 to the signed difference g of the normalized box weights. For the two spatial sites this requires an entangled reference and comparison after causal reunion. With a centered Gaussian field and c-number commutator, the opposite source histories have the same time-ordering phase. Their relative amplitude is the Weyl expectation for g. With real covariance C,

$$
q=g^TCg,\qquad V=\exp(-q/2),\qquad P(+)=\frac{1+V}{2}.
$$

Both bright and dark outputs count in the denominator. These are predicted probabilities per ideal preparation. No actual trials were made. Loss requires a third recorded outcome and an efficiency model. The signed group commutator phase of unit box pulses has magnitude 1/2 for T and zero for X, verified directly. Measuring it by an echo requires extra control over inverse operations. A single phase calibration cannot fix q. The pulses average extended regions, requiring distributed couplings, phase synchronization, state preparation and external work. They do not let an observer send signals across spacelike separations.

State S uses $C=|iD|/2$ with D half the signed precedence matrix. No spectral cut is used. State B averages the continuum Minkowski vacuum over disjoint null rank bins on the same order. Its commutator is D exactly. Each axis contributes $-1/(4\pi)$ times the mean log separation. The zero sum of g removes an additive constant. For equal uniform continuum boxes in Minkowski space both channels have

$$
q_0(d)=\frac{f(r+1)+f(r-1)-2f(r)}{2\pi},\quad r=d/w,\quad f(r)=r^2\log|r|,\ f(0)=0 .
$$

Thus the near and far values are .60607 and .91706. The difference from finite B records is a sampling and smearing effect.

## Held-out test

L=1, 1,024 events, eight paired families. The uncertainties are 95% Student half-widths over families. The smaller sample in each family uses the first 512 events.

|Reading|S variance|B variance|S bright probability|Relative error after calibrating B on near time|
|---|---:|---:|---:|---:|
|T near|.72525|.66397|.84795|fitted|
|T far|1.49378|.95735|.73695|.300 ± .013|
|X near|.59690|.65733|.87101|.204 ± .048|
|X far|.59480|.97269|.87139|.787 ± .054|

Every held-out variance misses the 5% gate. The fitted variance multiplier is 1.0923 on average. A change of interaction strength would also scale the group phase, so this is generous to the rival. Fitting an affine variance response on both temporal readings requires **negative** additive variance in all eight hosts, with mean −1.019. This cannot represent independent additive noise.

The far-minus-near increment in S is .76854 ± .02524 for T and −.00209 ± .02433 for X. Subtract the latter increment from the former, then subtract the same contrast in the near-time-calibrated B model. This gives .79454 ± .02513 against tolerance .03728. Increasing the sample from 512 to 1,024 changes that statistic by −.00257 ± .02694.

If an observer assumes the flat-box law, fixes the gain to T near, and inverts T far and X far separately, the inferred spans are 4.093 ± .412 and .415 ± .018. The temporal result exceeds the host diameter, a direct failed prediction. The same procedure on B gives 1.263 and 1.319. In contrast, twice the square root of the fraction of events in the far central null square gives 1.431 ± .009 for the nominal 1.44. This count uses marked boundaries, uniform event density and supplied host units. The time and space pairs occupy opposite corners of that **same** square and do not furnish two independent absolute standards.

## Why the channels separate

After the stochastic scores the [grid experiment](probe_grid.py) tested an analytic sign prediction. For m uniform null bins per axis let $S_{ij}=\operatorname{sgn}(j-i)$, $e=\mathbf1/\sqrt m$, $P=I-ee^T$, $F=I+(\sqrt2-1)ee^T$. The tensor commutator is $m(S\otimes ee^T+ee^T\otimes S)/4$. Only sums of functions of either null coordinate contribute. In the symmetric sector embed a zero-mean vector h as $(h\otimes e+e\otimes h)/\sqrt2$ and e as $e\otimes e$. The constant row and column acquire a factor √2 relative to the other directions. In the antisymmetric sector take the difference instead and discard the constant. The reduced commutators are $mFSF/4$ and $mPSP/4$ respectively.

For marginal unit-mass boxes p and its reflection r, write $g=p-r$ in this reduced basis. The temporal and spatial differential probes project to $\sqrt{2/m}\,g$ in their respective sectors. With $A=|FSF|$ and $B=|PSP|$ denoting positive matrix magnitudes, the two variances are $g^TAg/4$ and $g^TBg/4$. The code independently checks a small full tensor product.

On reflection-odd vectors, the squared magnitudes satisfy $A^2-B^2=2(Se)(Se)^T$. Both magnitudes preserve that subspace. By operator monotonicity of the positive square root, $C=A-B$ is positive semidefinite there. Since $2(g^TSe)^2=g^TC(A+B)g$, Cauchy–Schwarz in the C seminorm proves **strict** separation whenever $g^TSe\ne0$. For aligned boxes $|g^TSe|=\sqrt m\,d/L$ and $\|g\|^2=4L/(mw)$. The bounds $\|C\|\le2m$ and $\|A+B\|\le3m$ therefore yield

$$
q_T-q_X\ge \frac{w d^4}{72L^5}>0 .
$$

The estimate persists for aligned refinements. The bounded sign kernels converge in squared-integral norm under midpoint sampling, hence in operator norm with the integration weights. Taking the positive magnitude is continuous in operator norm on this bounded sequence. This does not prove the same inequality for every random finite order.

## Why the spatial signal folds

The additional explanation of the equal spatial values came after scoring the grid. The entries $\operatorname{sgn}(j-i)-2(j-i)/m$ of PSP form a circulant matrix. Its Fourier eigenvalues off the constant mode are $i\cot(\pi k/m)$ up to orientation. Taking magnitudes and using translated boxes gives the continuum limit

$$
q_X(d)=\frac2\pi\sum_{k\ge1}\frac{\sin^2(\pi k d/(2L))}{k}
\left[\frac{\sin(\pi k w/(2L))}{\pi k w/(2L)}\right]^2 .
$$

Hence $q_X(d)=q_X(2L-d)$ for both positions admissible. The Fourier evaluator checks the finite grid independently and bounds the continuum tail beyond K by $1/[\pi(\pi w/(2L))^2 K^2]$. At K=100,000 both L=1 values are .563394842 with series remainder below 1e−10, apart from floating-point error. The alias can be broken by an independently counted size or changing L. It does not require identifying the two spatial points in the underlying metric.

|Host L|Bins per axis|T near|X near|T far|X far|
|---|---:|---:|---:|---:|---:|
|1|200|.67338|.56335|1.46966|.56335|
|2|400|.62237|.59567|1.02945|.84578|
|4|800|.61008|.60346|.94409|.89985|

Doubling the bins changes any listed variance by less than .000124. At L=1 all four mean absolute discrepancies between orders and grid are below .053, passing .10. Using the L=2 split divided by four to predict L=4 gives relative errors .71% near and 3.81% far. This supports a limited scaling check, without establishing a power law.

## Noise rival and experimental cost

Let $C_S,C_B$ now denote the four-by-four real covariances of the signed probes. Independent classical phase noise with covariance $aI$ on S and $aI+C_S-C_B$ on B makes the two complete Gaussian readings identical, preserving their common commutator. The least allowed a is $\max(0,-\lambda_{\min}(C_S-C_B))$, averaging .41966 ± .00798. Purely adding positive noise to B alone cannot do this because the difference is indefinite. The rival requires a correlated phase source. Bound it using repeated preparations with the field coupling disabled and controlled changes in pulse timing. Without a bound, even joint contrast and phase readings do not uniquely identify the vacuum. For an ideal calibrated comparison of two bright fractions separated by .05, 5,000 independent trials per arm suffice for a five-standard-error separation using worst-case binomial variances. Drift, common calibration uncertainty and host variability cost extra.

## Replay

Set `OPENBLAS_NUM_THREADS=1` and `PYTHONDONTWRITEBYTECODE=1`. Run `python probe.py > probe.dat`, `python probe_grid.py > probe_grid.dat` and `python probe_stats.py > probe.log`. The [order calculation](probe.py) uses real diagonalization of −D², checked against direct complex positive frequencies on the first family at both counts. [Statistics](probe_stats.py) use the order T near, T far, X near, X far for groups of four.

Grid columns are L, m, d, temporal variance, spatial variance, difference and lower bound. Order columns 1–3 give family, n and availability. Columns 4–11 are box counts, 12–15 commutator phases, 16–23 the S and B variances, 24 the fitted multiplier, 25–27 held-out relative errors, 28–31 S bright probabilities, 32–34 calibrated B minus S bright differences, 35–38 slope, offset and relative spatial errors, 39–42 crossed contrasts (S, B, corrected and affine corrected), 43–47 counted and inferred spans, 48–50 isotropic noise threshold and largest and smallest difference eigenvalues, 51–54 absolute bright differences at fixed coupling.
