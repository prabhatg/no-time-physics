# What can actually be predicted at delay one?

The earlier A/B examples were fitted on T=12. [The new T=24 test](../trace/README.md) rejects both fixed continuations under its marginal error rule. Allowing one amplitude per momentum rescues the B and free first-harmonic shapes. The A shape still fails. The following **exploratory** analysis asks what survives changing the spectra, and finds an identifiable filtered observable. Lag in a thermal trace is never read as elapsed real time.

## Axial source, same normalization as LAW-0182-joint

Let U and V be the first and second sine harmonics. Couple −fU. Under positive thermal transfer at T=24 write the diagonal response in terms of a positive measure w on E≥0, normalized to the measured equal-time correlation. Constant connected components at E=0 have no commutator response. In the real, reflection-symmetric autocorrelation use

$$
K_j(E)=\frac{e^{-jE}+e^{-(24-j)E}}{1+e^{-24E}},\quad
C_j=\int K_j\,dw,\qquad
R(t)=2\theta(t)\int \tanh(12E)\sin(Et)\,dw .
$$

The previous A, B and free impulses at t=1 were .213080, .302777 and .269017. A response measured to .0448 would separate the first two fixed predictions. The three-way half-gap is .01688.

**Why the requested precision fails.** The [new fitted witnesses](infer.log) share the threshold .77442694, obey all 65 axial T24 boxes and 35 T12 boxes, and give .0701368 and .2844388. Their separation requires a worst-case error of at least .10715 for a single prediction from those boxes. Even imposing the free threshold gives examples .189609 and .284809. The budgets are three times the larger of the two jackknife standard errors, separately per coordinate. This is a deterministic uncertainty experiment, without joint coverage or a bound on winding bias. [Arb](certified.py) independently rechecks both decimal witnesses for the first threshold on all 65 T24 entries. No conclusion about two distinct microscopic actions follows.

**A different pulse we can bound.** Use unit area, f(t)=exp(t/2)/2 up to t=0, then zero. Observe at t=1. Convolution replaces the instantaneous kernel by

$$
h(E)=\tanh(12E)\frac{E\cos E+\frac12\sin E}{E^2+1/4}.
$$

We searched for linear envelopes using a discretized dual program and then rounded outward. At every nonnegative energy,

$$
-.647+3.993K_1-3.536K_4 \le h \le .163+.756K_1+2.644K_2.
$$

[Interval replay](certified.log) uses 128-bit Arb on 654 adaptive subintervals up to E=16. Above that, use |h|≤1/E, K₁≤2 exp(−16) and positive K₂,K₄. Integrate these inequalities with the three-error boxes of the printed axial T24 data. This gives **.0730464 to .1482771**, or .11066 ± .03762. Old A would give .16620, B .11427 and free .13383 at their original normalization. The new examples give .12110 and .10307. The exclusion of fixed A reuses its failed moments. Both the envelope design and source choice followed scoring. No independent pulse was acquired. For a finite preparation from t=−20, the additional error is ≤2 C₀ exp(−10) < .000015 under the same boxes. Absolute amplitude and duration calibration, linearity and equilibrium are still required.

## What happened to the second channel?

For each momentum, fit positive rank-one matrices with direction (a,b) in the U,V basis. Each line in infer.log gives energy, a, b and positive-frequency coefficient R. At period T the contribution is R times the outer product times cosh[(T/2−t)E]/sinh(TE/2). This assumes unchanged commutator residues between periods, a restrictive hypothesis. Minimize and maximize the impulse numerically subject to 2.99-error boxes for UU, UV, VV, U(V−.82U), (V−.82U)² autocorrelation and a threshold contributing ≥10% of both predicted and central UU(0). Retain the unsuccessful grids. Size 65 is T24 alone, size 100 adds T12. Grid extrema are feasible examples only.

On the diagonal no all-channel threshold near either proposed value survives. For the residual V−.82U the T24 midpoint lies 3.276 errors above zero. If the true midpoint exceeds its three-error lower limit, positivity implies C₂/C₁₂ ≥ cosh(10 E_min). The upper box on C₂ then requires **infimum ≤.19612**, much lower than either trial. This tension is highly sensitive to a noisy midpoint and multiple comparisons. Permitting an additional low mode with a=0 restores both high UU thresholds. Thus the supposed common field threshold has become operator dependent. A higher-statistics residual measurement with independent starts is decisive for this premise.

## Charge at the same momenta

[Charge fit](charge.log) uses both dressings, each and their mean, including the axial midpoint projection of LAW-0182-joint (three coefficients .5, −10/3, 59/18). At x=exp(−E) use (x^t+x^(T−t))/(1+x^T), with common coefficients normalized at T12 lag one. Require ≥10% there at the slow edge. The earlier fixed weights fail. Refit at their fixed x edges .462, .335, .271 and the largest standardized deviations are 1.426, 1.768, 1.690 across the two periods. The grid also fits each period alone. This permits the same charged thresholds to accompany either new UU spectrum. It does not establish them. At T24 the effective charged energies at center two are .77791, 1.10087 and 1.31174. These Euclidean signals resolve motion. They cannot identify an isolated charged mass or speed at vanishing momentum.

T12 inputs are LAW-0182 t182/moments and columns 18–53 of 2601.fields then 2611.fields, with log determinants in trace/anchors.dat. T24 comes from the new 256 records. Empty-support or low-amplitude alternatives, covariance directions outside these projections and thermal changes remain open.
