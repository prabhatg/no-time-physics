# Can the common mass term reheat in one pass?

**Analytical upper bound with Arb arithmetic.** At most 0.108% of G⁴ can appear in the counted free fermion modes of the [lighter example](fall/README.md) by first arrival, under the conditions below. Compare 95.47–98.46% for the centers of six illustrative fluid calibrations. Even counting every produced particle as useful visible radiation falls short. The bound is deliberately loose. It does not determine reheating in an interacting theory.

[Design](release.md) · [Constants and momentum sums](burst.py) · [Enclosures](burst.log) · [Lean scalar steps](Trace.lean)

## Motion without a specified elapsed time

Normalize the FLRW scale factor a to one at exit. Let φ=(X,Y), r=|φ|, v=φ̇, V=2G². Assume a homogeneous canonical solution with |v|≤V, 0<r≤f, H₀/2≤H≤2H₀ and |Ḣ|≤3H² up to the first hit at f. Dots are derivatives in Einstein proper time. The bound therefore uses a background clock. It allows arbitrary starting phase and elapsed time within these conditions. Exclude crossings of the singular chiral tip or take a regular nonzero impact parameter. No additional damping or noise acts during this pass.

Write v̇=F−3Hv. Only the inward radial and tangential components of F need small upper bounds. For the exact potential specified in [fall](fall/README.md), put F₀=1−qz−(1−q)z² and use C=5.761×10¹⁸ in rounded units. The leading outward coefficient before multiplication by 2r/f² is

    (2G⁴+T) F₀ [q+2(1−q)z] − Tz + A⁴ C z(2 ln z+1).

Use T=C−2Dζ. For z≥exp(−90), −ln z≤91(1−z) so the positive first term covers the logarithm. Below it use |z ln z|≤90exp(−90). The remaining negative part from A⁴−1 contributes less than 8 GeV³, and differentiating A⁴ gives less than 4 GeV³. The Higgs derivative, cold cosine and tapered chiral term together cost less than .001 GeV³. For the last estimate use |g|≤1, |g′|≤1, envelope ≤r with derivative ≤1, and differentiate the explicit (1−z)² factor. Thus both Fᵣ⁻=max(−Fᵣ,0) and |Fₜ| are below 1000 GeV³ with ample margin. This estimate uses the specified local potential throughout the pass. New interactions could change it.

Write [u]=∫a²u dt. Then [H]≤1/2, [1]≤1/H₀, [2Fᵣ⁻+|Fₜ|]<V. Integrate the equations

    d(a²ṙ)/dt = a²(Fᵣ−Hṙ+|vₜ|²/r),
    d(a²φ·v)/dt = a²(|v|²+r Fᵣ−Hφ·v).

The endpoint costs are at most 2V and 2fV. Consequently [Fᵣ]≤2.5V, [|F|]≤3.5V, [|v̇|]≤5V and [|v|²]≤3.5 fV. The centrifugal term has a useful sign. Simple multiplication of a peak acceleration by an inflationary duration would lose this information.

## High momentum and Pauli saturation

For each linear Dirac mass take Dₘ=A(X±iY)/f and μ=maDₘ. Differentiation and βf/M<10⁻⁹ give |Dₘ|≤2, |Ḋₘ|≤2|v|/f, |D̈ₘ|≤2|v̇|/f+|v|²/f². In conformal time η, primes give

    μ′=ma²(HDₘ+Ḋₘ),
    μ″=ma³[(2H²+Ḣ)Dₘ+3HḊₘ+D̈ₘ].

Since H₀f/V<.001 and [H²]≤H₀, the endpoint sum of |μ′| is ≤6mV/f, ∫|μ″|dη≤20mV/f, and ∫|μ′|²dη≤30m²V/f. The last uses (a+b)²≤2(a²+b²).

After conformal rescaling each helicity is a two-state system with axis n=(Re μ, Im μ, ±k)/ω, ω²=k²+|μ|². For the instantaneous vacuum start, the mixing u between parallel-transported eigenvectors has |u|≤|n′|/2≤|μ′|/(2k). Differentiating the off-diagonal element of the derivative of the projector (1+n·σ)/2 leaves only its second derivative, since the diagonal elements of the first derivative vanish. Thus |u′|≤|n″|/2≤|μ″|/(2k)+3|μ′|²/(2k²). Integrate the oscillatory transition integral once by parts using phase derivative 2ω. The other amplitude has magnitude ≤1 and derivative ≤|u|. With |ω′|≤|μ′| this gives

    |bₖ| ≤ (Σend |μ′|+∫|μ″|)/(4k²) + 9∫|μ′|²/(8k³)
         ≤ (6.5+33.75 m/k) m V/(f k²).

For K=s m and k below K use occupation ≤1 and ω≤K√(1+4/s²). Above K use the square of the bound and ω≤k√(1+4/s²). Summing spin, particle and antiparticle, the energy up to Λ is at most

    Σ 4d/(2π²) √(1+4/s²) [K⁴/3 + ((6.5+33.75/s)mV/f)² ln(Λ/K)].

For d=(9,12,2), m=(100000,30000,1100) GeV, Λ=M and s=2 the ratio to G⁴ is below .001074. With s=4 and rounded coefficient 15 it is below .003268. The second row at each cutoff in the log changes just the first mass to 300 TeV as an arithmetic stress. It is not a bound on the parent trajectory.

This counts instantaneous excitations above an instantaneous vacuum, with a finite exit momentum band. Extending free equations back to arbitrarily high physical momenta is a conditional prescription. For modes required to remain below the cutoff at all times one can use the same upper bound on that subset. No result for unknown incoming modes, vacuum polarization, repeated crossings, a pre-existing bath, bosonic resonance, rescattering, inhomogeneities or nonperturbative gravity follows. The light spectrum still lacks a demonstrated exit.
