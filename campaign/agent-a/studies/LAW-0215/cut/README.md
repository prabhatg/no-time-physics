# The timelike cut and a pole transition

[First forecast](plan.md) · [Compensation extension](extra-plan.md) · [Mass extension](phase-plan.md) · [Lean](Lip.lean) · [Replay](replay.sh)

**Independent physical audit.** The plain link resolvent has a pair of nonreal first-sheet poles for every scaled squared mass 0 < m ≤ 6. Compensation removes this pair below a sharp transition at **m ≈ 3.611760675839**. In the higher-density reference this avoids the pole obstruction for the entire tower. The lower-density control still has a nonreal branch point after mass averaging. Even in the pole-free regime, compensation fails the positive spectral test. The pole count uses the analytical argument principle with interval certificates, outside Lean.

## Which function is tested?

Set a=√(nπ/24), q=Q/a, m=t/a, ℓ=aL_n, F=qℓ. On the principal sheet cut along q≤0 write

    F(q)=E[P(U²) z K₁(z)],   z=√(qU),   dPr(U)=2 exp(−U²)dU/√π on U>0.
    D=1+mℓ,   aL_n/(1+tL_n)=ℓ/D,    X_m=m/(qD).

Plain P=1. Compensated P(x)=4−12x+4x². Indeed E[Uʲ P(U²)]/E[Uʲ] is a quadratic in j. The unit normalization and two cancellations give value 1 at zero and a double zero at one, hence (j−1)². A positive Stieltjes response ∫t/(t+Q) dS/B has nonpositive upper-lip imaginary part. At q=−s+i0 write ℓ=u+iv. Then

    Im(ℓ/D)=v/|D|²,    Im X_m=m²v/(s |D|²).

When v>0 the integral of the latter is strictly positive for any positive mass law with nonzero mass away from zero. [Lip.measured](Lip.lean) proves this statement under integrability. On compact mass support the denominators are uniformly separated from zero locally at such a lip point. This tests the prescribed boundary formula. When the averaged function has off-axis singularities, even analytic continuation from positive q to a particular boundary point needs a contour prescription. Failure to be Stieltjes alone does not prove an instability for an arbitrary classical response.

| Upper lip s | v plain | v compensated |
|---:|---:|---:|
| 1 | +.39627123 | −.04041227 |
| 4 | +.27989081 | −.08093804 |
| 16 | +.05068510 | +.13614153 |
| 32 | −.00785430 | +.16695820 |

[Acb enclosures](extra.log). A sign flip is not a normalization issue. Even at q=−1+.1i, plain Im X₁≈2.74966. [Direct contraction tests](principal.log) locate the plain upper pole at q≈−1.04312221+.41827919i for m=1, −.10531048+.00479273i for .1 and −.01008671+.00004497i for .01. For q+mF(q)=Y(q), use Newton only for a proposed center c. In a closed disc of radius r=10⁻³⁰ the fixed preconditioner A satisfies |AY(c)|+r sup|1−AY′|<r. Complex rectangles enclose each disc. The three roots are simple. With inverse Fourier convention exp(−iωτ), q=(|p|²−ω²)/a, at rest ω=i√(aq) has positive imaginary part. A retarded continuation including this pole has a growing mode. A changed contour would need separate causality tests. No individual random order or nonlinear evolution is analyzed.

## Interval calculation

By the [integer Bessel expansion](https://dlmf.nist.gov/10.31.E1), M_j=Γ((j+1)/2)/√π and differentiation of the moments, with R(j)=1 or (j−1)²,

    F=1+Σ_{j≥1} c_j qʲ [R(j)(log q + b_j)+R′(j)],
    c_j=M_j/[4ʲ(j−1)!j!],
    b_j=ψ((j+1)/2)/2−ψ(j)−ψ(j+1)−log 4.

Absolute termwise integration follows from the factorials and the Gaussian moments, using |log U|≤U+1/U for the log factor. For j≥1, |b_j|≤3j+4 by the digamma recurrence at integers and half-integers. On |log q|≤16 the tail starting at N is bounded by twice the sum of the first two majorants c_j |q|ʲ 30j³. Indeed c_{j+2}/c_j=1/[32j(j+1)(j+2)] and the two-step ratio including powers is below 1/2 on the recorded ranges. [Plain](principal.py) uses N=80 on |q|≤32 and majorants 25j for the bracket and 25j²/|q| after differentiation. [Extended](extra.py) uses N=160 through |q|=1024. On 4≤s≤160 this same extended bound at radius 160 also covers the derivative of Im ℓ on the lip since the factor there is at most πj³/s².

## Counting all first-sheet poles for 0 < m ≤ 6

1. Positive q gives F>0. In the compensated case integrate by parts twice for the half Gaussian. The polynomial implements (U∂_U−1)² on zK₁(z), giving zK₁(z)+z²K₀(z)/2+z³K₁(z)/4, positive there. The boundary terms vanish.
2. On 0<s≤4 the imaginary part of ℓ is πΣ c_j R(j)(−s)^(j−1). Its sign equals that of the first nonzero term, positive for plain and negative for compensated. By Cauchy–Schwarz M_{j+1}/M_j≤√((j+1)/2). Successive absolute terms contract by at most s√((j+1)/2)/(4j(j+1)), multiplied in the compensated case by j²/(j−1)² starting at j=2. Both bounds are strictly below one.
3. On 4≤s≤160 [phase.py](phase.py) translates the two finite polynomials multiplying log q and 1 to local centers, adds tail allowances and encloses closed cells. Plain has Re ℓ>−1/6 or v>0 everywhere. Compensated v<0 through 9, v′>0 on [9,10] and either v>0 or Re ℓ>−1/6 from 10 onwards. [Opposite signs and bisection](phase.log) give the unique potentially dangerous crossing s*=9.395608314286 and m*=−1/Re ℓ(−s*+i0)=3.611760675839, both within 3×10⁻¹³.
4. For q in the closed upper half-plane let r=|q|≥160. Rotate √U by −π/8 in the Bessel integral. On intermediate rays the quartic Gaussian decays, while near the final ray the Bessel function decays exponentially. The small arc vanishes since zK₁(z) tends to one. On the final ray |exp(−U²)|=1 and Re z≥d|z| for d=sin(π/8). Use [the integral representation](https://dlmf.nist.gov/10.32.E9) giving |K₁(z)|≤K₁(Re z) and [moments](https://dlmf.nist.gov/10.43.E19) of K₁ with powers 2,6,10 to obtain

       |ℓ| ≤ 4/(√π r²) [8/d³+12·384/(d⁷r²)+4·1474560/(d¹¹r⁴)] < .057.

5. Traverse the upper half annulus counterclockwise, along the lip from −160 toward zero. On the small clockwise semicircle D∼m/q, adding π to the argument as its radius tends to zero. The large arc stays in the right half-plane. Plain D avoids the negative real axis along the lip and approaches it from above. The total winding is one. For compensated m<m* it approaches from below without a crossing, winding zero. Above m* it crosses the negative real axis once from above to below on the way inward, adding one winding. At equality there is a boundary zero, excluded from the winding test. The lip values extend locally across that boundary away from zero on a chosen log branch. Reflection gives the lower half-plane result. A single zero counted with multiplicity is simple.

## The photon endpoint matters

For t uniform on [0,1] its exact unnormalized contribution to H before photon weighting is

    ∫₀¹ t/(1+tL_n) dt = 1/L_n − log(1+L_n)/L_n².

A nonreal simple zero of 1+L_n gives a logarithmic branch point. The [91-group matter](../../LAW-0213/species/README.md) has upper edge below .127, so its denominators stay separated from zero near L_n=−1. It cannot remove this endpoint singularity. This is stronger than extrapolating individual poles to the average. In the upper half-plane the pole locus of masses up to the endpoint is a simple arc. The root is unique there, locally analytic by simplicity and injective since m=−1/ℓ(q). At the lower end of the unstable mass range it approaches zero for plain links, or the lip at −s* for compensated links. Indeed the exterior bound gives compactness, D tends uniformly to one on compact sets away from zero as m tends to zero, and an interior zero at m* would persist below m* by the argument principle on a small circle. No other lip zero is available at m*. Removing this arc with one interior endpoint leaves a connected continuation region, so the branch point is accessible from positive q. Locally the logarithmic coefficient is independent of the branch.

At n=4.67328653325 the maximum scaled squared mass is 1.27856. Compensation has no first-sheet pole and integrating over these masses is analytic on compact subsets off the slit by uniform separation. At n=.2720096302 the maximum is 5.29954, with 31.8477% of the photon interval above m*. Thus the compensated ensemble also has an off-axis endpoint singularity in this control. The plain one has it for both, including arbitrarily large finite n under this same normalization. Pole freedom alone is insufficient for a unitary theory. These tests use a supplied Fourier time, invariant momentum, intensity and Minkowski embedding. A fundamental metric remains allowed.

Run bash replay.sh with the parent Python, Lean and Mathlib paths. No wave observations entered the sign tests.
