# Can two records identify the same lattice spacing?

## Duration probe

In a zero-temperature, permutation-invariant state with isotropic couplings and matched boundaries, exchange of Euclidean axes maps a gauge-invariant correlator separated by n time steps to the rotated screening correlator n sites apart. Rotate the operator, polarization and summed transverse directions too. This follows by change of variables in the measure and survives interactions if the state shares the symmetry. The two exponential gaps in count units must agree when those gaps exist. A finite thermal circumference, anisotropic ensemble, fixed background or different interpolating channel can spoil the equality. For a simple free check, a mass parameter 1 gives $2\operatorname{asinh}(1/2)=0.962424$ in both directions. A local neutral pair at zero coupling with nonvanishing threshold overlap has threshold twice that. The charged propagator alone is not a gauge-invariant clock.

A decay constant in Euclidean steps is an input to reconstruction. Reading elapsed time from a laboratory phase requires a state preparation, repeated phase comparisons and a frequency standard. At fixed observed phase, $(f,T)$ and $(2f,T/2)$ remain equivalent. The explicit walk counts updates and supplies its own step ratio by construction. A hidden division of updates into substeps can preserve all retained records. Neither device fixes the factor-two rate ambiguity. The transfer and walk have different real-time support even where both give an isotropic leading speed. A time-of-flight test needs synchronized or two-way records, source-lag control and a distance standard.

## Distance probe · analytical expansion and Arb test

Set spacing ℓ=1 first. For the static inverse of the nearest-neighbor three-dimensional Laplacian on an infinite lattice,

$$G(n)=\int_0^\infty dt\,\prod_{i=1}^3 e^{-2t}I_{|n_i|}(2t).$$

In physical units take $R=\ell|n|$, $C=\sum\hat n_i^4$. At nonzero separation the large-distance expansion is

$$\frac{G(n)}{\ell}=\frac{1}{4\pi R}\left[1+\frac{5C-3}{8}\frac{\ell^2}{R^2}+O(\ell^4/R^4)\right].$$

Indeed the first symbol correction is $\ell^2\sum k_i^4/(12 k^4)$. Apply four derivatives to the distributional transform $-R/(8\pi)$ of $1/k^4$, using $\sum_i\partial_i^4R=(9-15C)/R^3$. Contact terms are excluded. The prediction is for a point-source **potential** with calibrated large-distance normalization. A radial force derived by differentiating its smooth expansion has three times the relative correction. A lattice finite difference adds its own stencil terms.

| n per active axis | Axis correction × distance² | Diagonal correction × distance² | Axis inferred ℓ | Diagonal inferred ℓ |
|---:|---:|---:|---:|---:|
| 4 | .317275 | −.167839 | 1.126544 | 1.003509 |
| 8 | .262915 | −.167061 | 1.025504 | 1.001183 |
| 16 | .252889 | −.166773 | 1.005762 | 1.000318 |
| 32 | .250707 | −.166694 | 1.001413 | 1.000081 |
| Leading limit | 1/4 | −1/6 | 1 | 1 |

Entries use the relative deviation $4\pi |n| G(n)-1$ times $|n|^2$, and infer ℓ by dividing this coefficient by its predicted limit and taking the square root in reference units. The diagonal has length $\sqrt3 n$. [Arb enclosures](geometry.log) certify the integral values. The apparent bias is from retaining one asymptotic correction. [geometry.py](geometry.py) uses the [same disk bound](loop.md) through polynomial degree 127 with three Bessel factors, first-panel bound exp(12), and tail ≤$\pi^{3/2}/(32\sqrt{T})$. A 40-node prototype gave an inconclusive error bound at large offsets. The 64-node calculation resolves the deviations.

**Separate optical route.** The free photon group's longitudinal speed is $1-(1+C)(\ell p)^2/8+O((\ell p)^4)$. Take the projection on the initial wave vector, with no ambiguity on symmetry axes. If calibrated delays give the coefficient D of $p^2$ in fractional slowing, and static records give the coefficient K of $1/R^2$ in relative deviation, then

$$K/D=(5C-3)/(1+C).$$

The parameter-free targets are **+1 along an axis and −1 along a body diagonal**. Off-axis this relation vanishes at C=3/5 for K alone. The relation compares asymptotic coefficients in common units, conditional on free propagation, a point source and a single operator. It is a prospective falsifier. No optical data are fitted here.

**Impersonator.** Smear one source with weight $1-\lambda$ on its site and $\lambda/2$ at each x neighbor, $0\le\lambda\le1$. The factor $1-\lambda(1-\cos k_x)$ adds $\lambda(3\hat n_x^2-1)/2$ to $K/\ell^2$ without changing the free photon. At λ=1/4 the x ratio becomes 2 and the diagonal remains −1. An axis-averaged scalar smearing instead gives a contact term at this order. Test by rotating the apparatus and swapping probe profiles, using the same charge calibration. In gravity this only predicts the response of a hypothetical Newtonian potential with this kernel. A transverse wave equation does not determine the constraint sector or universal source coupling.

## What could distinguish the proposals?

* In a synthetic lattice or calibrated simulator, fit K on held-out separations and D on low momentum beams, resolve the sign reversal, and repeat with different probe profiles. Count rejected preparations and null records. Using the spacing itself as the only ruler makes the absolute scale circular. Rescaling momentum and distance inversely leaves phase records invariant.
* For independent equal-variance fractional delays, the squared sensitivity to $\ell^2$ is proportional to $(1/4)^2+(1/6)^2$. Relative to one axis this gives 13/9, or 1/18 after profiling a common additive offset against that same fixed-offset one-axis baseline. With a free lag per source there is no two-record determination. The [parent timing controls](../LAW-0294/lattice.md) remain conditional on geometry, redshift and source physics.
* For high-energy charged tracks the sign of the hard correction motivates a search for energy loss. For photons the free conversion bound of Wilson matter is absent here. For a tensor wave sharing the photon kernel the free equal-momentum delay difference is zero by hypothesis. No source-specific propagation bound, decay width, chiral nuclear prediction or cosmological expansion history follows.
* Preserve the [four-line control](../LAW-0292/tests.md). On 10,000 earlier synthetic trials the fourfold frequency 0.369502 ± 0.004827 competed with independent 0.018641 ± 0.001353. A common detector gate can correlate outcomes. The calibrated triple ceiling is 0.050449 under the earlier assumptions. Inject upstream of all shared gates, retain silent starts and rejected events, reverse propagation and condition on preparation. The new walk leakage factor is a matrix element and has no automatic interpretation as a coincidence probability.

All predictions above permit a fundamental metric reproducing the same count and pointer statistics. The assumed lattice has adjacency, a preferred set of axes, imposed isotropy and a choice of units. No absolute scale or observer-independent order has been derived.
