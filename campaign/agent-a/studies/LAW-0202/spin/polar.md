# White contact in the overlap pole

**Certified coefficient under the one-loop reduction.** [Forecast](contact.md) · [Exact Clifford expansion](clifford.py) · [Intervals](contact.py) · [Bounds](contact.log) · [Numerical cross-check](test.py)

For constant link covariance c let δM denote only the term proportional to c in the pole mass. The limit of its one-loop coefficient as μ=am→0 is

    δM / (c m) = ⟨f(W,R)⟩ + o(1),    R²=1+2Σᵢ<ⱼuᵢuⱼ,
    f=−(3R³+3R²W+2R²+18RW−19R+9W²+9W−18)
          / [4(R+1)²(R+W−1)].

At zero external momentum a constant photon covariance allows taking the **internal fermion momentum** k as the independent integration variable. Differentiation at zero external momentum then leaves the internal momentum fixed. This change of variables would require differentiating the covariance for a nonconstant photon. The free overlap polar root has a uniform gap and the only massless point is k=0. The internal inverse is O(1/|k|), its first mass derivative O(1/|k|²), locally integrable in four dimensions. The derivative at zero external momentum determines the term linear in μ at the analytically continued pole.

## Derivation

Let U,V be the free polar unitaries at external p and internal k. Write the external root as Rₚ. For a single link direction j define eⱼ=iγⱼ and

    J=sin((pⱼ+kⱼ)/2)+eⱼ cos((pⱼ+kⱼ)/2),
    T=[cos pⱼ−eⱼ sin pⱼ]/2.

J is the off-diagonal first coefficient of the Wilson kernel and T the diagonal second coefficient. Expand both identities V†V=1 and V†A=A†V for the full polar operator. Its internal-to-external and external-to-internal first coefficients are −U L† V and L respectively, with

    L=(J−V J† U)/(Rₚ+R).

The external second coefficient is U times

    [U†T−T†U+L†J−J†L]/(2Rₚ) − L†L/2.

Inserting the exchange as well, the one-loop inverse correction per unit covariance from this direction is

    (1−μ/2) U { [U†T−T†U+L†J−J†L]/(2Rₚ)
              + L† [(1−μ/2)V Dμ(k)⁻¹−1/2] L }.

Put b=(W−1)/R and H=(V−1)/(V+1). The second bracket equals H/2 at μ=0 and its derivative is −1/[2(1+b)]. At p=0, U=−1. The scalar mass derivative is therefore the identity coefficient of L†L divided by 2(1+b). Terms from differentiating the external prefactor have zero average by the chiral identity. For wave-function renormalization take one quarter of the sum of external directional derivatives projected onto the corresponding eᵢ. At p=0 the derivative of Rₚ vanishes, that of U is eᵢ and the derivative of U†T−T†U is −eᵢ+δᵢⱼ eⱼ. Subtract the wave-function coefficient from the scalar mass derivative. This is the pole prescription, since the tree inverse starts at μ+iγ·p.

[Clifford calculation](clifford.py) chooses an orthonormal basis with axis X along j and axis Y along the remaining internal sine vector. Z represents either of two perpendicular axes. The real Clifford generators square to −1 and distinct ones anticommute. The wave sum is invariant under the choice of perpendicular axes. Set V=b+Xs+Yt, with s=sin kⱼ/R and t²=1−b²−s². The code differentiates the expression above and reduces it to a quadratic in cos kⱼ. Summing uses Σcos kⱼ=4−W and Σcos² kⱼ=4−R²+(W−1)². Exact polynomial simplification checks the stated f. A separate [numerical test](test.py) takes the polar part of an 8×8 two-mode matrix with the same vertices using singular values. Symmetric differences and step halving reproduce f within 10⁻⁵ at five momenta. The numerical check is diagnostic only.

## Error control

For n subdivisions per angle in [0,π], compute the mean and variance of uᵢ=1−cos kᵢ exactly by interval trigonometry. Evaluate f at the vector of means. On each box the difference from the true average is bounded by half the sum of the variance times the supremum of the absolute second derivative in each variable. This follows by replacing one coordinate at a time by its mean. [Code](contact.py) uses the derivative of R with respect to uᵢ, (W−uᵢ)/R, and its derivative −(W−uᵢ)²/R³. Permutation-equivalent boxes are combined exactly.

For the origin box of side h=π/n, |numerator|<50 by Arb, denominator ≥16W and W≥2|k|²/π². Integrating this bound on the positive orthant of the radius 2h ball gives normalized contribution ≤50h²/128. The final [36-panel interval](contact.log) is [−1.21567951, −1.20257130], endpoints given in 10⁻⁸ ticks. This is a derivative at zero variance. At fixed physical C, c=C/a² eventually becomes large, invalidating perturbative predictions.

## Extending the diagnostic beyond a single atom

**Exploratory, conditional power counting.** In the full [static vertex](../static/README.md) the one-loop shifts remain linear functionals of the input covariance. The contribution from C alone is therefore identical. The remaining lattice covariance obeys

    0 < L₁(X)=q/X+∫ dβ(s)/(X+a²s) ≤ b/X,   b=q+∫dβ(s)<∞,

where X is the dimensionless lattice symbol used here. For the leading scalar and Wilson additive coefficients the remaining integrands are positive. Replacing q by b in the Maxwell terms gives upper bounds, and keeping q gives lower bounds. For overlap the additive cancellation applies mode by mode after the spin and parity projection.

For a Euclidean external momentum of order μ and fixed physical m, the non-contact overlap correction after subtracting the zero-mass, zero-momentum value scales at most as O(b μ[1+|log μ|]) in lattice units. To see this, hold the photon momentum fixed. Outside a ball of radius twice the external scale the first differences of the internal free fermion propagator are bounded by a constant times μ/|k|². Both polar vertices and their first derivatives remain bounded since the free polar root has a gap. The photon brings at most b/|k|² up to a lattice constant. Inside the ball, integrating b/|k|² times O(1/μ+1/|k|) costs O(bμ). For the pole this comparison assumes the usual infrared continuation of the mass shift, with no extra power enhancement. It concerns the ultraviolet expansion at one loop. In particular it is not a nonperturbative claim that the anomalous dimension or a charged pole exists at arbitrarily large C/a².

**Certified implication with an explicit budget.** If one imposes a bound t>0 on the magnitude of the leading fractional contact correction alone, then 1.2 C/a²≤t. Under the physical-mass [tensor prescription](../../LAW-0201/positive/README.md), positivity requires 2πG(q−4C)≤3Cq. For q≥8C, [Z3](guards.py) checks

    G ≤ 5t a²/6.

This optional gate asks for small individual loop effects. Strong interactions, cancellation with independent counterterms, or a different gravitational spectral law can invalidate its use. No value of G is inferred from this budget.
