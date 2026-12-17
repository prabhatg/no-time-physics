# Independent finite-density calculation

## Interval action and smearing

In duration-2 diamonds without fixed endpoints, the coordinate volumes are 2 in d=2 and 2π/3 in d=4. The expected or fixed count is n. The realized count is N, and nₖ counts strict ordered pairs whose open interval has exactly k elements. Define c=(2,−4,2) in two dimensions and c=(1,−9,16,−8) in four, zero outside the listed indices. Before smearing evaluate N−Σ cₖ nₖ. The prefactor is 2 in two dimensions and (4/√6)ℓ² in four with ℓ=(V/n)^(1/d). These conventions are geometric action units, with the coupling stripped off.

Keep each point independently with probability e. The expected bracket conditional on the original order is

$$
eN-e^2\sum_k n_k F_k(e),\qquad
F_k(e)=\sum_j c_j {k\choose j}e^j(1-e)^{k-j}.
$$

Use the effective length (V/x)^(1/d), x=en, in the prefactor. Conditional averaging avoids additional thinning noise. With Poisson parents the thinned process is exactly Poisson with mean x. Fixed-count parents instead give binomial thinning. At e=1 the original action is recovered.

For the independent curvature probe center time T=t−1. With Ω=1+bT², conformal metric Ω²η, the causal relations are unchanged. Vary the retention probabilities as e Ω⁴ at each site, keeping the effective length fixed. This implements constant retained density in the new proper volume. At e=1 only the left derivative exists as a thinning experiment. The derivative of the count term is 4eΣ Tᵢ². In the pair term each endpoint contributes 4 T² times its original term. Interior variations replace Fₖ by

$$
4\sum_{i\ \mathrm{interior}} T_i^2(F_k-F_{k-1}).
$$

Condition on whether that point is retained to see the identity. The uniform control replaces T² by 1. [Exhaustive enumeration](checks.log) verifies both derivatives and the action by summing over every subset of a nine-point example. The primary action needs only intervals. The prescribed source explicitly needs the auxiliary T coordinate.

## Exact means

For ordered endpoints a,b write v=Vₐᵦ/V. Let Mⱼ be the integral of vʲ over a≺b divided by V², including the probability of that ordering. The single-tip moment Jⱼ integrates the same volume ratio from a fixed tip to one random point. By nesting future diamonds Mⱼ=JⱼJⱼ₊₁. In d=2, Jⱼ=1/(j+1)² from independent null coordinates. In d=4 normalized radial null coordinates 0<u<v′<1 have density 12(v′−u)², and the interval ratio from the past tip is (uv′)². Integrating gives

$$
J_j=\frac{3}{(j+1)^2(2j+1)(2j+3)}.
$$

For a Poisson process the expected pair sum is x² times the average on a≺b of exp(−xv)Σ cₖ(xv)ᵏ/k!. On expanding in (−xv)ʲ/j!, the multipliers are (j+1)(j+2) and (2j+1)(2j+2)(2j+3)/6 respectively. Multiplying by Mⱼ gives the two-dimensional mean action 2[1−exp(−x)] after subtracting the pair term. For a fixed parent count replace exp(−x) by (1−e)ⁿ. In four dimensions the product is the moment ∫₀¹ z²ʲ g(z) dz, where

$$
g(z)=2z-12z^2+(6-12\ln z)z^3+4z^4.
$$

The mean bracket becomes x−x²∫ g(z)exp(−xz²) dz on [0,1]. For fixed parents replace x² by e²n(n−1) in front of that integral and the exponential by (1−ez²)^(n−2). This follows by selecting the two labels then expanding the remaining binomial probabilities.

## Independent curvature expectation

The first variation differentiates both endpoint volumes and the interior interval volume. In each power j multiply the moment by 4(2Aⱼ+j Cⱼ), where Aⱼ is the conditional mean of Tₐ² weighted by vʲ and Cⱼ the mean square time of a uniform interior point under the same weighting. For a derivation, let Lⱼ and Uⱼ be the first and second moments of u+v′ with weight (uv′)²ʲ. Direct integration yields Lⱼ=2(j+1)/(j+2) and Uⱼ=16(j+1)²/[(2j+3)(2j+5)]. Hence
$$
A_j=1-2L_{j+1}+U_{j+1},\qquad
X_j=1-L_{j+1}-(L_{j+1}-U_{j+1})(1-L_j/2).
$$

Xⱼ averages TₐTᵦ. For fixed a the time from a to the future tip is l and the conditional mean of Tᵦ is 1−l+l Lⱼ/2 by isotropy in that subdiamond. In a centered duration-2 diamond the time and single-space-coordinate variances are 1/15 and 2/15. Boosting and scaling to the interval a,b gives conditional variance (Tᵦ−Tₐ)²/20−τₐᵦ²/30. Adding the midpoint square gives

$$
C_j=3A_j/5+2X_j/5-4M_{j+1/2}/(30M_j).
$$

[Exact rational simplification](derive.log) gives the mean bracket derivative 4[x/15−x²∫ h(z)exp(−xz²) dz] with
$$
h(z)=2z/15-3z^2-(54+144\ln z/5)z^3+(158/3-36\ln z)z^4+16z^5/5+z^6 .
$$

The uniform control differentiates x in the unsourced bracket with dx/db=4x and keeps the prefactor fixed. The joint area at T=0 is unchanged by the T² variation. In the convention (1/2)∫√−g R, the linearized bulk slope is 6V=4π. The constant conformal control instead rescales the joint, giving slope 8π. These two probes distinguish the boundary term from an Einstein coefficient.

## Why convergence takes so many points

Set L=ln x+Euler's constant. The fractional deficit in the joint mean is L/√(πx)+1/(2x), up to an exponentially small correction. For the curvature derivative it is

$$
\frac4{3\sqrt{\pi x}}\left[
7.2 L-34.2+\frac{3\sqrt\pi}{8\sqrt x}\left(158/3+18(\ln x-\psi(5/2))\right)
+\frac{16}{5x}+\frac{15\sqrt\pi}{16x^{3/2}}\right].
$$

Extend the two integrals to infinity and use the gamma integral and its derivative, with ψ the digamma function. For z≥1 both absolute kernels are bounded by 200z⁶ using ln z≤z. The integral tail is at most 100 exp(−x)/(x−2.5), by substituting z² and bounding its power exponentially. The normalized error is below 10⁻³⁶ for x≥100. Both deficits decrease in the extended formulas for x≥512, since L>6.75 and every separate summand decreases. [Arb checks](forecast.py) enclose the adjacent integers at the crossings with tail allowances. The bounds are specific to the continuous Poisson expectation in this geometry.
