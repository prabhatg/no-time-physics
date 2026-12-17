# The missing diagonal measurement

**Certified at the symmetric leading saddle.** The same charged line, leading photon kernel, entire rest correlator, kinetic slope and **every axial pair spectrum** can coexist with a wrong moving gap. Equal microscopic axis weights, a stable vacuum and positive transfer do not remove this ambiguity. The rival spends one extra mixed derivative coupling. It tests inference from calibration. It does not refute a prediction from a specified action with that coupling forbidden.

[First test](plan.md) · [Larger volumes](volume.md) · [Weaker coupling](soft.md) · [Light reference](light.md) · [Pole boxes](boxes.csv) · [Certificates](check.log) · [Lean](Rival.lean) · [Z3](identities.py)

## A local rival

Use [LAW-0190](../../LAW-0190/stability.md), two complex charged flavors, the face-center kernel, full auxiliary disk with barrier coefficient one and its stable zero saddle. At fixed spatial torus L³ and infinite Euclidean time take the leading large-N neutral inverse and bilinear response with charged propagator G and bubble B. Write

    A(P) = 1/g + κ e₃(s) + λ e₄(s)
    Γ(P) = A(P) − B(P)
    C(P) = B(P) + B(P)² / Γ(P)
    sμ = 2(1 − cos Pμ).

Here eⱼ denotes the elementary symmetric polynomial of degree j in the four sμ. The original has κ=λ=0. In this note κ and λ name new coefficients, distinct from the constant 1/g−B(0) and disk barrier in LAW-0190. For the comparisons λ=0 and κ≥0. Add to the microscopic action

    N κ Σ_v Σ_{i<j<k} |Δᵢ Δⱼ Δₖ σ(v)|²,

with forward unit differences and neutral auxiliary σ. Each cube uses eight corners. This gauge-invariant term is nonnegative, respects permutations and reversals, and vanishes on every uniform configuration. The original saddle bound survives. In any chosen time direction, the part crossing a slice boundary is a sum of squares of differences between neighboring slices of spatially differenced fields. Its Boltzmann kernel is positive semidefinite since a Gaussian of a difference is the Fourier transform of a positive Gaussian measure. Multiplication by this kernel preserves the parent reflection construction, including the disk restriction. Equivalently expand the cross exponential in products after splitting its two self terms. [Lean](Rival.lean) checks the square identity. The positive-kernel argument is analytical.

The new term vanishes at σ=0 with no mixed link derivative. The leading gauge Hessian, its coupling normalization and charged propagator are unchanged. Relative flavor symmetry suppresses quadratic gauge mixing. Coupling an external source to the matter bilinear shifts the matter term alone. Completing the square gives C above, with strictly positive B² at the pole. At **zero spatial momentum and along every axis** only two or fewer symbols sμ can be nonzero, so the deformation vanishes for all frequencies. This preserves all these bilinear correlators and their residues. The leading spatial effect at fixed frequency is fourth order in spatial momentum, preserving the rest kinetic slope in a smooth continuation. Only discrete momenta are measured on each torus.

## Which calibration closes the ambiguity?

**Proved algebra and certified real implications.** Restrict to translation-invariant Hermitian quadratic deformations of one neutral scalar, even under each reversal, symmetric under axis permutations, with offsets at most one in each component. Fourier transformation gives a polynomial affine separately in each sμ. Permutations equate coefficients of monomials with equal support size. Hence write a + b e₁ + c e₂ + κ e₃ + λ e₄. Matching the static and rest inverses at zero and nonzero negative temporal symbols gives a=b=0. At that massive rest pole, matching the spatial slope gives c=0, since the temporal derivative is unchanged.

For x,y,z the three spatial symbols and t the temporal one, the surviving term is

    κ xyz + t [κ(xy+xz+yz) + λxyz].

A positive-semidefinite time-difference coefficient throughout [0,4]³ is equivalent to κ≥0 and 3κ+4λ≥0. Necessity follows at (4,4,0) and (4,4,4). Sufficiency follows by separate affinity at the eight vertices. This also leaves the static part nonnegative. This is a condition on the added term alone. At a planar subthreshold pole z=0, x,y>0, t<0, a positive κ lowers Γ at the original root and lowers the energy. One exact planar energy fixes κ if B and the rest contact are known. A further body-diagonal energy with xyz>0 fixes λ. With only planar data the λ direction remains completely invisible. Beyond this range or with more fields, further coefficients can survive.

[Lean](Rival.log) checks the cleared two-axis identity, elimination from calibration, planar coefficient uniqueness, monotone root comparison, slice square and derivative sign. [SMT](identities.log) checks the adjacent permutations on 16 coefficients, real positivity and identification implications, including the surviving four-axis rival. No uniqueness of the underlying field theory is inferred.

## Finite moving experiment

Set D=24,48, M=π√2/D, m=sinh(M/2) and spatial momentum (2π/D,2π/D,0). Thus |P|/M=2 exactly. Use 1/g=B(0)+1/(2π²) on **each** torus. Only within a torus do the candidates use an identical contact. All relative momenta k are periodic integer modes 2πn/L. For k and P−k separately form

    b = ∏ⱼ (2+cos kⱼ)/3
    c = cosh E = (cosh M + 2)/b − 2
    u = sinh E = √(c²−1).

Then B(iω,P) is the mean over all L³ modes of

    4 (c₁/u₁ + c₂/u₂) / [b₁ b₂ (c₁c₂ + u₁u₂ − cosh ω)].

This follows by summing both time directions of the product of the free face lines. Each summand increases below the smallest E₁+E₂. With λ=0 the extra term is −2κxy(cosh ω−1) in the planar test. Γ decreases strictly with ω². Opposite signs of Γ at positive endpoints below the edge give a unique isolated root and positive bilinear spectral residue. This is a discrete separated level on a torus. It alone does not prove an infinite-volume bound state.

Use v=√(ω(P)²−ω(0)²)/|P|. The target gap in units of M is √8−√(4+(ω(0)/M)²). The measured comparison subtracts the actual pair energy from the minimum over all momentum partitions of the two charged levels. The three-speed spread uses the face charge and the free fine Wilson reference ωγ=4 asinh(√2 sin(π/(2D))). The latter is a prescribed comparison, distinct from a finite-momentum measurement of the induced photon.

**Certified intervals** for D=24, L=96. The common charged speed lies in [1.0000287,1.0000289], reference light in [.9978668,.9978669], rest pair energy/M in [1.5073897,1.5073899] and target gap/M in [.3239861,.3239865].

| κ | Pair v | Three-speed spread | Gap/M | Gap excess over target |
|---:|---|---|---|---|
|0|[.9998829,.9998832]|[.216,.217]%|[.3241831,.3241835]|[.060,.061]%|
|1|[.9958537,.9958540]|[.419,.420]%|[.3306134,.3306138]|[2.045,2.046]%|
|8|[.9668919,.9668922]|[3.427,3.428]%|[.3765512,.3765516]|[16.224,16.225]%|

At κ=1 the gap changes by **1.983–1.984%** relative to the original even though both pass the 1% speed gate. This weaker coupling was chosen after the κ=8 test. Independently calibrate the diagonal gap with uncertainty below half their separation, about .0032 M, including the correlated uncertainty in the separated edge. A pure low-momentum speed comparison cannot substitute for it.

**Controls and failures.** On the original L=D tori the first diagonal cannot share momentum equally. All eight moving cases miss both speed and gap gates. At D=24,L=48, the baseline and κ=1 both pass both gates, with opposite signs of the gap error. At D=48,L=96 the original speed passes while the gap misses by 1.006–1.007%. Fixed κ=8 now shifts the gap by only .236–.237% relative to the baseline at that volume. A scaled κ=512 shifts it by 15.459–15.460% but requires a growing coefficient. Near fixed P/M and ω/M the extra inverse scales as κ M⁶. These tests do not establish different limiting cones for fixed couplings. Volume errors, continuum corrections and the contact trajectory need separate control.

## Independent checks and boundaries

Run **bash replay.sh** with Lean 4.19 Std, Z3 Python, NumPy and SciPy. [Floating proposals](propose.py) use arrays, shifts and root finding only to nominate intervals. [Verifier](check.py) imports none of those packages. It uses integer arithmetic on a 10⁻³² grid with outward rounding, Machin's formula for π with alternating arctangent bounds, half-angle roots and first-quadrant cosine recurrence, and a cosh series through degree 38 with tail below 2/40! for arguments below one. A separate count groups exact cosine symmetries and verifies L³ entries. Every denominator is checked positive, each edge bracket encloses the minimum, and signs are checked at both proposed pole endpoints. The negative control corrupts the first rest bracket. The [log](check.log) uses 10⁻⁷ for velocities, gaps and energies and 10⁻⁵ for relative changes or spreads. The −1 label in [boxes.csv](boxes.csv) marks the common rest test.

The mathematical review used the supplied LAW-0190 equations and common research goals, with independent proposal and verification code. The new neutral gradient is an extra physical assumption, absent in the original determinant-only proposal. At finite N it can feed back into charge and photon measurements. No equality of those finite-N calibrations has been shown. The time direction for the transfer, spatial pitch, axis equality and oscillator energy convention are supplied. A fundamental metric remains possible. The strongest discriminant in this class is a resolved diagonal gap after a matched axial spectrum.
