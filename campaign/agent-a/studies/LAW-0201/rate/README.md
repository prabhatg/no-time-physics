# One slope predicts two binding errors

**Certified finite comparisons.** [Design](plan.md) uses the [previous certificates](../../LAW-0200/bulk/README.md) at side 32π, P=2 and both contact settings. Their input tables are pinned here. S is the deficit below the free pair threshold divided by √8−√(m²+4). The test precedes recoil. Replaying these finite combinations does not rerun the previous billion-mode sums.

For each pair W,V compute log[(S_W−1)/(S_V−1)]/log(V/W) and the Richardson value (V²S_V−W²S_W)/(V²−W²). Both doublings pass the factor-four test at 10%. [Arb bounds](rate.log) in 10⁻⁸ ticks give

| mass | exponent 32→64 | intercept 32→64 | intercept 48→64 |
|---|---|---|---|
|1.50|2.01103–2.01114|.99997383–.99997407|.99999024–.99999061|
|1.99|2.01830–2.01867|.99983613–.99983931|.99992351–.99992758|

**Conditional prediction.** On a separate 8π box use the same rounded dispersion X²=1+Σfᵢ and vᵢ=∂ᵢX. Expand the pair bubble at zero transfer. Its temporal slope is ⟨1/(16X⁵)⟩ and the magnitude of its spatial slope after periodic integration by parts is ⟨5v₁²/(16X⁵)⟩. Use the discrete quadrature of their difference D as a single Lorentz-breaking insertion. Finite sums need not satisfy exact integration by parts. [Interval C++](D.cpp) uses cubic symmetry, Arb grid inputs and outward adjacent binary64 endpoints including square roots. [Table](D.csv) gives W and bounds for W²D in 10⁻¹⁰ units.

At fixed rest cost, adding P²D to the bubble shifts the pole in E² by −P²D/B′, taking the continuum derivative B′=∫₀¹ x(1−x)/[1−m²x(1−x)] dx/(16π²). At E=√(m²+4), this predicts W²(S−1)=2W²D/[E(√8−E)]. This approximation neglects higher transfer terms. [Check](rate.py) gives observed/predicted ratios at W=64 within .887% and .756% of one. W=16 misses by 15–19%. Both finely sampled coefficients are forecast at W=128,256. No fitted slope, infinite-refinement theorem, finite-volume removal or post-recoil gap follows from this fit test.
