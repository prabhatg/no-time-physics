# Can a single central charge fix the normalization?

[Agent B #698](https://github.com/prabhatg/no-time-physics/pull/698) · [Preregistered extension](B-plan.md) · [Finite orders](charge.py) · [Results](charge.log) · [Transfer](transfer.log)

## Three readings on shared diamonds

For a free massless scalar in 1+1 dimensions, use null coordinates u,v and the flat-space chiral normalization

$$\langle\partial_u\phi\,\partial_{u'}\phi\rangle=-1/(4\pi\Delta u^2),\qquad
\langle T_{uu}T'_{uu}\rangle_c=c/(8\pi^2\Delta u^4).$$

Wick's two cross contractions give c=1 for one scalar. Independent equivalent copies add. This coefficient is dimensionless. Calling it c here never denotes light speed. The continuum coefficient is a target. A finite diamond has a nonstationary state, boundaries and sampling effects.

Each size uses eight independent unit diamonds. Order by u. The real commutator D acts by the sum of signed prefix differences in u and v divided by four. For the SJ Wightman matrix take the positive part of iD. Use the real symmetric part $|iD|/2$ for separated derivative packets. The antisymmetric contraction vanishes by spacelike support. Two least-squares stencils in boxes of half-width .065 differentiate exactly a linear u term and annihilate constants and linear v. These use the **supplied embedding**. Apply identical weights to the continuum $-\log|\Delta u\Delta v|/(4\pi)$ to reduce window bias. Denote the ratio of measured to continuum contractions by X at each of three gaps.

* Direct estimate averages X². The cross estimate averages $X_iX_j$ on distinct orders at the same gap before averaging gaps. Its expectation is the square of the ensemble mean. It drops sampling scatter **and** any physical host scatter. It cannot automatically replace the expectation of the squared field covariance in a single geometry.
* The anomaly proxy uses spacings d=.16 and d(1+w) on another strip, w=40(d/2)². The coordinate map about the center is x→x+40x³. For point derivatives the Jacobian-to-separation factor is $A=[(1+3w)/(1+w)]^2$. The finite response $(AX_2-X_1)/(A-1)$ would give one for the continuum current with the same calibration. This implements a point-split subtraction inspired by the Schwarzian transformation. It shares the two-point function and supplied coordinate map. It is **not** an independent calculation of an anomalous effective action.
* Entropy uses the [double spectral cutoff](https://arxiv.org/abs/1611.10281) implementation of LAW-0325. Keep singular values of D above √n/(4π), restrict to the half-size diamond, repeat the cutoff with the local count, and sum λ log|λ| over generalized eigenvalues of W relative to its commutator. Fit the endpoint slope $6(S_{4800}-S_{1200})/\log 4$. Its continuum interpretation assumes that the physical cutoff follows the mean event spacing.

| n | Direct stress c | Cross stress c | Anomaly proxy | Entropy S | Coincident stress variance |
|---:|---:|---:|---:|---:|---:|
|1200|1.922 ± .501|1.314 ± .405|1.070 ± .277|1.974 ± .035|8207 ± 1063|
|2400|1.010 ± .115|.929 ± .104|.773 ± .198|2.080 ± .017|30856 ± 5343|
|4800|.845 ± .060|.821 ± .060|.869 ± .096|2.194 ± .010|191263 ± 23470|

Errors are delete-one order SE, with no independent-pair inflation. The 4800 stress estimate passes the loose ±.2 gate, yet its discrepancy from one is three sampling SE. The entropy slope gives c=.955 ± .162. The eight paired size blocks give an estimated joint covariance for cross stress, anomaly proxy and entropy slope. Approximate Gaussian AIC scores with common constants removed are 16.07 for fixed one, 3.46 for one fitted amplitude (.835 ± .043), 6.00 for three amplitudes. This comparison uses an estimated covariance from only eight blocks. It does not include cutoff or boundary systematics. There is no demonstrated continuum departure from one. The local variance exponent between the endpoints is 2.27 vs expected 2 with a shrinking box. It is a contact statistic, without a prediction for the cosmological term.

**Arithmetic and convergence.** The first partial eigensolver budget failed to enclose the retained subspace. Increasing the budget to about 5.5√n solved that test. Check invariance under D, evaluate the low singular-value complement by 80 Lanczos steps, and compare 40 steps. At 4800 the cross estimate changes from .820985 to .820890. Omitting the complement gives .809156. One dense local check at 1200 differs by 3.44×10⁻⁵ relatively. Arb certifies the cross arithmetic on the stored decimal ratios and the stellar quadrature. The spectral solve and the population c have no rigorous enclosures.

**Thermal and massive controls.** In the convention of null temperature T, replace $1/d$ by $\pi T/\sinh(\pi T d)$ in the fourth power. The current decays as $\exp(-2\pi T d)$, the stress as $\exp(-4\pi T d)$. At d=.22, T=2, a one-channel simulator would target 1.62626 vs 5.40654 for the vacuum in unit-diamond stress-correlation units. A proposed measurement is to reconstruct the null derivative from a calibrated phase and propagation-speed record, subtract the disconnected part and compare both gaps and temperature settings. The thermal calculation adds the smooth KMS correction to the SJ correlator before differencing. It tests transfer through those stencils, without deriving thermalization. At 4800 its cross result .652 ± .097 fails the gate. In the massive reference the derivative ratio at spacelike mass separation y is $yK_1(y)+y^2 K_0(y)/2$, giving .1392 at four and .00593 at eight.

[Massive order test](hosts.log) repeats the m=8 radial-pressure contraction using two finite derivative windows. At n=3000, center ±.11 and width .05, direct 8.58 ± 1.60 vs 2.04 becomes 2.31 ± 1.87 vs 2.02 for cross hosts. The difference 6.27 ± 1.46 diagnoses a large same-host term. At center ±.19 and width .085, the cross statistic .207 ± .107 is still high against .0331. The derivative tensor need not be positive between distinct packets. A negative cross estimate is preserved at 1600. Convergence remains unresolved.

## Conditional gravitational prediction and its missing input

For one Gaussian time window of width σ use the vacuum spectrum $c\,\omega^3/(48\pi^2)$ at positive frequencies. The variance of the centered averaged stress is $V=c/(96\pi^2\sigma^4)$. Set σ=1. The [star](../LAW-0328/noise.md) has pressure amplitude α. Assume $\delta\alpha=\lambda T_{\rm filtered}$ in these units. This is an added constitutive map, with λ=1 for the forecast and no fit. The surface time shift is differentiated with respect to α in [transfer.py](transfer.py). At leading order the variance is $(D'(\alpha)\lambda)^2 V$.

| α | D′ | Predicted at c=1 | Using c=.820890 | Arb enclosure at c=1 |
|---|---:|---:|---:|---:|
|.05|.937656|.000927932|.000761731|.000930 ± .000004|
|.03|.936502|.000925650|.000759857|.000930 ± .000007|

These are static susceptibility predictions for projected samples. They do not specify a conserved dynamical source for the star. A mirror sector responding equally doubles the variance. Doubling λ at unchanged c quadruples it. The normalized two-temperature slope from the parent channel is $c\times3.62193649\times10^{-6}$ in units for a single channel, giving 2.97321×10⁻⁶ at the measured cross estimate. An unheated copy changes the noise without that slope. **The normalization of one field does not determine its coupling to the material.**

For 8192 Gaussian synthetic stress samples and independent timing error SD .02, fixed, fitted-variance and mean-only AIC at .05 were −46096.59, −46094.63 and −36977.22. Data generated from the fixed model test discrimination under the assumed errors. The Gibbs clock gives TN=.5 per draw by construction. Separate averaging gives .50000342. A pure dephasing probe with phase exposure 20 predicts $\exp(-200V)=.809705$ under the Gaussian surrogate and gives .810295 ± .002709. Higher cumulants of an actual quantum stress need separate treatment.

## Matter transfer

[Charge and singlet chains](matter.log) supply the normalized dilation matrix (T−V)/gap to the compact improvement profile 16s²(1−s)², using the same annular transfer as the scalar. The profile and coupling are put in by hand. Its integral is 8/15, and the wall response vanishes. At six sites raising the staggered mass from .3 to .4 changes thermally filtered ruler RMS from .72496 to .70853 for U(1), and 1.06068 to 1.04138 for the SU(2) singlet. Singlet and number constraints survive. Detailed balance is checked for every line at inverse first-gap temperature .8. A second free color doubles bond-energy noise at 16,64,128 sites. No claim of doubled noise in interacting singlets follows.

The 1+1 source-free Maxwell incidence equation leaves only the spatially constant flux. Fixing it removes local energy noise. A mixture of global fluxes 0 and 1 gives energy variance 1/16. This is a constraint control on rings, without a photon SJ field. [Four-dimensional Maxwell transport](order.py) separately checks conformal invariance of the constitutive tensor.

[Mass extension](mass.log) uses the previous two-state block algorithm at 34 and 36 sites. At 36 the four-size extrapolation gives +.287% vs +.390% at 32. All nine sizes give +.466%, the direct error is −.216%, and changing the retained dimension 48→64 changes the last squared mass by −.00000960. The 30 and 32 inputs use the prior dimension 48. This mixed fit is exploratory, with no continuum certificate.
