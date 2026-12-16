# Controlling the integrable singularity

[Code](coefficients.py) · [Results](coefficients.log)

Use evenness in each coordinate and set 0≤kᵢ≤π. The denominator in G₃ or Z is X. In F it is D. Put d=3 for the static test and d=4 otherwise, λ=0 for X and λ=1 for D. For j=1,…,d−1 let uⱼ=1−cos kⱼ and

    A=Σuⱼ+λΣᵢ<ⱼuᵢuⱼ,    B=1+λΣuⱼ.

Integrating the last angle exactly in 1/[2(A+B u_d)] gives 1/[2√A√(A+2B)] by the tangent half-angle substitution. For H=⟨X/D⟩ multiply this integrand for F by (8/3)Σuⱼ using symmetry before selecting a maximal angle.

Split the remaining cube by its largest angle πs. Write kⱼ=πs yⱼ with y₁=1 and 0≤s,yⱼ≤1. Symmetry supplies d−1 copies. The integrand becomes

    (d−1)s^(d−3) / [2 √T √U],    T=A/s²,    U=A+2B.

At s=0 the singularity is removable. [Arb](coefficients.py) uses eight equal panels and twelve Gauss–Legendre nodes per panel in each remaining coordinate, with outward intervals for the nodes and weights.

## Error envelope

**Analytic reduction and certified inequalities.** For a single variable at a time, extend to a complex disc of radius ρ=1/12 around any point of the real segment, keeping all other variables real. Put r=πρ/2, v=cosh r, u=sinh r. We verify Re T and Re U stay positive, with integrand magnitude below three.

For a complex yⱼ the real part of uⱼ decreases relative to a nonnegative value by at most cosh(πsρ)−1≤s²(cosh(2r)−1). The real part of the maximal u₁ is ≥2s². Slopes of A and U in uⱼ are bounded by 5 and 7 respectively. Thus Re T≥2−5(cosh(2r)−1), Re U≥2−7(cosh(2r)−1).

For complex s put zⱼ=πs yⱼ/2 and sinc(z)=sin(z)/z. For |Im zⱼ|≤r the real and imaginary parts of sin zⱼ have magnitudes at most v and u. The integral sinc(z)=∫₀¹cos(tz)dt gives the bounds v and b=(v−1)/r on the two parts, and |sinc|≤u/r. Its real part at y₁ is at least j=sinc(π(1+ρ)/2)−(v−1)>0 by monotonicity on the real segment. Use

    uⱼ/s²=π² yⱼ² sinc²(zⱼ)/2,
    uᵢuⱼ/s²=π² yⱼ² [sin(zᵢ) sinc(zⱼ)]².

The imaginary part of the latter bracket has magnitude ≤vb+u²/r. Real parts of squares are bounded below by minus the squared imaginary part. Hence

    Re T ≥ π²[(j²−3b²)/2−3(vb+u²/r)²],
    Re U ≥ 2−18u²−48v²u².

The second estimate uses uⱼ=2sin²(zⱼ) and bounds the imaginary part of sin(zᵢ)sin(zⱼ) by 2vu. These bounds use the maximum dimension four. [radius()](coefficients.py) checks the inequalities, magnitude and 16v²<17 for the extra factor in H.

For panel width l and n nodes, the Gauss remainder for the panel mean, using Cauchy's derivative bound on radius ρ, is at most

    sup|f| (l/ρ)^(2n) / [(2n+1) binom(2n,n)²].

Indeed integrate the squared monic shifted Legendre polynomial in the degree 2n−1 Hermite interpolation remainder, whose pointwise factor is bounded by sup|f|/ρ^(2n). Positive quadrature weights of unit sum let the tensor-product errors telescope over at most three axes. The code inflates every result accordingly. It uses no numerical value of the target integral to bound the error.
