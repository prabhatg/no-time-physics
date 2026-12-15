# Two independent limits on identifying real time

## Identical finite lags and identical threshold

This first challenge concerns the local pair at infinite Euclidean period. At fixed total momentum P let μ be its positive spectral measure in x=exp(−E). Its lag j is ∫x^j dμ. For any finite last lag J put f(x)=(1,x,…,x^J)ᵀ and G=∫ffᵀdμ. G is positive definite if the support has at least J+1 distinct values. The infinite-volume Gaussian pair satisfies this uniformly in P. Here is one way to check the support condition.

E has a unique minimum at zero and a unique maximum at (π,π,π) modulo periods. A constant sum E(k)+E(P−k) would therefore require P=(π,π,π). The Hessians of E at these extrema would have to be negatives of one another. Their diagonal magnitudes are A/√(9A²−12AB+3B²) evaluated at B=1 and 1/27 respectively, different for all positive m. This contradicts constancy. Continuity now gives an interval of energies at every P, and the positive weights charge every open subinterval. The positive minimum eigenvalue of G is bounded away from zero by compactness for each fixed J.

Add a heavy atom at y=exp(−H(P)), H(P)=12+Σ_i(1−cos P_i). The m=.1 two-body band ends at 10.13873541. Set

$$
c=G^{-1}f(y),\quad
\epsilon=\frac{1}{2\sqrt{(J+1)(1+\|c\|^2)}},\quad
d\widetilde\mu=(1-\epsilon f(x)^\top c)d\mu+\epsilon\,d\delta_y .
$$

Since ‖f‖≤√(J+1), the old spectrum retains at least half its weight. The first J+1 moments agree exactly by Gc=f(y). Every Hankel positivity test still holds, and the low threshold is unchanged for every P. The construction is analytic and periodic in P because the original massive band and weight are analytic and G has a uniform gap for fixed J. It specifies a positive Gaussian spectral completion for this neutral observable. No common local microscopic action for the original charged flavors is implied.

The altered old continuum has the same stationary velocity bound. In the two independent momenta the new amplitude is smooth and bounded with all derivatives, so integration by parts applies outside that bound. The heavy component has velocity (sin P₁,sin P₂,sin P₃) and a positive coefficient at every P. Its ballistic speed is √3 by selecting momenta just short of the diagonal maximum, where the Hessian is nonsingular. Thus *even noise-free finite vacuum lags for every P and knowledge of the entire lower edge* do not fix that speed among positive completions. More complete Euclidean data or stronger microscopic assumptions can eliminate this ambiguity.

[Finite-box arithmetic](adversary.py) uses the exact periodic spatial momenta, groups equivalent two-line partitions, then uses 110 decimal digits to compare moments. The reported deviations are numerical checks of the construction. At L=16, label 110 and J=8 the heavy fraction of the lag-zero signal is 1.50×10⁻⁹ and the next lag changes by −5.44×10⁻¹⁴ relative. Arbitrarily small weight can matter for this asymptotic front. A finite-sensitivity detector need not resolve it. A prescribed single mode with rank-one moments would fail the invertibility hypothesis. This test is not an equality claim for the main extended pair projectors or periodic thermal histories.

## Identical compact fields on all sampled volumes

This [second challenge](extension.md) applies directly to the full compact finite ensembles. Let B_{ij}(x) be the imaginary part of the fine spatial plaquette. Add

$$
\Delta S=\frac{\beta}{16}\sum_{x,i<j,\ell}
 \left(B_{ij}(x+48\hat e_\ell)-B_{ij}(x)\right)^2
$$

where i,j,ℓ are spatial directions. The 48 is chosen adversarially as the least common multiple of the three fine sides 8,12,16. Every term vanishes identically configuration by configuration on each of them, including uniform holonomies and quantized flux backgrounds. The likelihood, both charged determinants, time correlators, transition probabilities for unchanged update proposals, and all recorded tests on those boxes coincide. This is also true at finite temporal period. The modification preserves spatial cubic symmetry and gauge invariance. Being a real nonnegative slice potential, its insertion sandwiches the positive time transfer by multiplication operators. In the enlarged center construction half-slice potentials can equally be absorbed in the middle positive weight. It breaks permutation symmetry between time and space and uses an intentionally long spatial range. The declared action rules it out independently of any measurement on these boxes.

At quadratic order around trivial connection the spatial curl stiffness acquires a common positive multiplier

$$
h(\kappa)=1+\tfrac14\sum_i(1-\cos(48\kappa_i)).
$$

Both transverse modes have E=4 asinh √(h Σ sin²(κ_i/2)) in coarse units. The infrared speed remains exactly one. At axial κ=π/2+π/96 the physical derivative with respect to 2κ is

$$
\frac{\sqrt h\cos(\kappa/2)+\sin(\kappa/2)\,h'/\sqrt h}
 {\sqrt{1+h\sin^2(\kappa/2)}}=6.61871054\ldots
$$

Here h=5/4 and h′=12. The local curl sees this branch. Nearby packets can attain velocities above six. For example, a frequency and momentum window about the chosen point selects a nonzero transverse weight. The transverse Hessian entries are nonzero there since the summed sine squares and h each have positive transverse second derivatives. The axial derivative varies analytically and is nonconstant, so there are nearby nonsingular stationary points. The same window argument as in [the free derivation](derivation.md) gives a lower bound of 6.61871054 on the rival's outer Gaussian ballistic speed. This statement does not extrapolate that number to the interacting phase.

On a new coarse side L=10 the n=1 fine axial momentum is π/10. The quadratic energies differ, .62321341 and .74967707. The [compact check](aliases.log) also finds strictly positive added action on a random L=10 spatial field. A box whose fine length does not divide 48 distinguishes this particular rival. Independent locality and four-axis assumptions retain their own force. No single extra size excludes every possible long-range construction.
