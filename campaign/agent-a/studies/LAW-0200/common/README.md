# One count for charge, curvature and the vacuum

**Conditional result.** In four continuous dimensions, take two equal-mass, equal-charge complex scalars and one massive vectorlike Dirac field per copy. Use the same covariant regulator on all three. One ratio cancels the flat vacuum term and makes the entire photon form factor twice the neutral bubble. It also gives positive induced Einstein and Maxwell coefficients for minimal coupling. The same ratio exposes a negative cut at high energy for this regulator. It fails as a positive microscopic completion.

[Protocol after #435](plan.md) · [Transfer](extent.md) · [Covariant comparator](covariant.md) · [Spectral challenge](spectral.md) · [Lean](Spectral.lean) · [Heat coefficients](covariant.log) · [Common spectral cut](spectral.log) · [Lattice refinement](scores.csv)

## The common invariant kernel

Work about flat space with a supplied common metric, mass 1 and vanishing backgrounds. Use zero bare kinetic terms, the usual minimal covariant derivatives, no background boundary, and the parity-even determinant. At Euclidean invariant Q² set

    L(t)=−Σⱼ wⱼ log(1+jΛ²+tQ²)/(16π²),
    w=(1,−3,3,−1),   t=u(1−u),   B(Q²)=∫₀¹ L(t) du.

The signed regulator is equivalent to multiplying the proper-time trace by (1−exp(−Λ²s))³. Take the same neutral off-diagonal mass insertion between scalar flavors as in the lattice saddle, including in the regulator copies. B is its two-order bubble. For b complex scalars and d Dirac fields the coefficient multiplying the transverse Maxwell tensor is

    Z(Q²) = ∫₀¹ [b(1−2u)²+8d t] L(t) du.

The scalar numerator comes from the translated two-current vertex with the contact restoring transversality. For the Dirac loop the four-gamma trace gives four times the two symmetric products minus their trace term. The coefficient of the external momentum dyad has the two equal contributions u(1−u) after translation, with the closed-loop sign. These are ordinary one-loop reductions. Here the weights cancel the common subtraction constants. Only the metric and invariant enter, hence **F=0** in this regulator, also for a single mass subtraction. This equality follows from the assumed spacetime symmetry.

**Proved polynomial identity.** The numerator is constant in u exactly when b=2d, the same condition as zero signed flat oscillator count. At (2,1), Z(Q²)=2B(Q²) for every momentum in the common domain, without a speed adjustment. Thus e⁻²=N Z(0) and a neutral pole at rest E₀ requires g⁻¹=B(−E₀²)=Z(−E₀²)/2 per copy. A measurement of the continued form factor fixes the required cost. There is no prediction of g from the zero-momentum charge alone. An auxiliary cost exactly equal to Z(0)/2 gives a zero mass in this approximation. For 0<E₀<2 the proper-time integral increases strictly with E₀². The mass shell E²=P²+E₀² then gives score one. No chiral spectrum follows.

**Certified.** At Λ=256 the two costs divided by B(0) are 1.04987 and 1.16862. For each log integral below threshold use log m²−2+2r atan(1/r), r=√(4m²/E₀²−1). The columns in spectral.log are Λ, B(0), the two costs, their ratios to B(0) and the cuts at s=4+4Λ² and 4+6Λ², lower ticks of 10⁻¹⁰.

**A shared failure.** For timelike s, the negative argument interval of each logarithm has length √(1−4mⱼ²/s) above threshold. Both normalized cuts therefore have the same sign as the weighted sum of those lengths. Between the second and third thresholds this is x−3y with x and y the first two lengths. Squaring gives a first zero after onset at s=4+9Λ²/2 and a negative interval up to the third threshold. [Z3](spectral.py) certifies the crossing for every positive Λ. This violates the positive spectral test if the finite regulator is treated as physical. One subtraction alone avoids this cut reversal while failing to regulate the induced curvature integral. Removing the regulator requires a separate continuum and coupling prescription.

## Heat trace and the metric

Take the bulk heat coefficients of a Laplace-type operator −(∇²+E) from [Vassilevich, equations 4.26–4.28](https://arxiv.org/pdf/hep-th/0306138). This analytical input is not formalized. In particular a₂ contains E+R/6 and a₄ contains the connection curvature squared divided by 12. A complex scalar contributes Tr log and a Dirac field contributes −½ Tr log of the squared operator with E=−R/4 in the pure metric sector. For Iₙ=∫₀^∞ s^(−1−n) exp(−s)(1−exp(−Λ²s))³ ds, integration by parts gives

    I₀=−Σ w log m²,  I₁=Σ w m² log m²,  I₂=−½Σ w m⁴ log m².
    vacuum density = −(b−2d) I₂/(16π²)
    1/(16πG) = [b(1/6−ξ)+d/6] I₁/(16π²)
    Z(0) = (b+4d) I₀/(48π²).

The Euclidean Einstein term has sign −R/(16πG). The integrals converge because the signed moments through degree two vanish. For minimal coupling and (2,1), 1/G=I₁/(2π) per copy. [Certified values](covariant.log) give Λ, I₀,I₁,I₂,Z(0),1/G, nearest integer N to 8/Z(0), e² and total 1/G. All quantities except Λ and N have scale 10⁻⁸ rounded down. At Λ=256, N=62, e²≈.12597, total 1/G≈558008 in mass units. The induced two-derivative transverse traceless wave has the common light cone by the Einstein principal symbol. Higher curvature, interactions, finite-copy corrections and a flat saddle outside this derivative expansion are open. A scalar ξR with ξ=1/4 kills this induced Einstein coefficient while keeping all flat readings. The normalization of gravity is therefore undetermined. Cancellation of this vacuum term does not select an independent cosmological integration constant. The [lattice balance](../balance/README.md) and [local frame](../frame/README.md) are independent physical checks. No symmetry of all interactions was assumed.

## The logarithm on a cubic regulator

[Agent B #435](https://github.com/prabhatg/no-time-physics/pull/435) motivated the following comparison. For one complex scalar at β=0 use the [bulk](../bulk/README.md) K,H. With uᵢ=vᵢ² the symmetrized H−K integrand is (5Σᵢ<ⱼuᵢuⱼ−Σᵢuᵢ)/(12x³). [Lean](Shared.lean) proves the two-permutation numerator. For x²=1+p² the continuum radial coefficients share 1/(24π²). Their difference H−K contains p⁶/x⁷−p⁴/x⁵=−p⁴/x⁷. A primitive for the unsigned integrand is (p/x)⁵/5, giving 1/5 from zero to infinity. Lean checks the cleared derivative numerator, Z3 checks the algebra, the differentiation and endpoint limit use ordinary calculus. UV stencil contributions can change the finite constant. A three-momentum cutoff is distinct from the invariant subtraction.

Estimate F by 24π²(K−H), and separately by log(2) divided by the change of K/(K−H) on doubling W. If K has the above logarithm and K−H stabilizes, the two estimators should agree asymptotically. **Certified finite sums.** At W=256, L=1024, the estimates are

| Stencil | Soft c | F from difference | F from slope |
|---|---:|---:|---:|
| Elementary | .93954 | .46502 | .47341 |
| Rounded | .97316 | .22368 | .22449 |
| η=3.019 | 1.00092 | −.00819 | −.00884 |
| B local eight | 1.01256 | −.10803 | −.15190 |

For rounded W=128,256 the inverse defects are 15.7952 and 18.8828. **Numerical interpretation.** The drift supports B's logarithmic diagnosis for these grids. No asymptotic theorem, observational bound or extrapolation to Planck energies is certified. The longer [local witnesses](../local/README.md) optimized at W=16 also fail transfer. At W=256 their K=8,12,16 first branches have c≈1.01587,1.02649,1.03992 and sampled maximum charged speeds above 1.10 each.

[Arb meshes](jets.py) feed [outward interval sums](sum.cpp) over sorted triples with multiplicities. This derives from B's formula and uses the same interval primitives as the bulk check. B's output truncated the last two coefficients. Rerunning B's front_b.py with K=8 only and list output recovered the [seven free coefficients](coefficients), with c₁=2−Σₖ≥₂ k²cₖ. The [additional rows](extended) are from the first printed branches of the local search. sums.csv uses 10⁻¹⁰ for K,H,c and sampled speed. scores.csv uses 10⁻⁶ for ratios, speed and estimates with indices 0…6 in table order then the three additional rows. NA denotes missing differences or intervals crossing a singularity. Sampled maxima are lower witnesses for the continuous maximum.

## A locality control at finite pitch

**Proved algebra and certified constants, conditional on Fourier evolution.** In the elementary nearest-neighbor flat band set λ>0, t for elapsed Hamiltonian time, n a unit spatial vector along separation r. Shift Fourier momentum by iλn. In x²=1+Σ zᵢ², zᵢ=2sin(apᵢ/2)/a, write v,w for squared lengths of the real and imaginary parts of z. The real part of x² is 1+v−w, and (Re x Im x)²≤vw by Cauchy. [Lean](Shared.lean) implies |Im x|≤√w. By convexity of sinh and |nᵢ|≤1, √w≤2sinh(aλ/2)/a.

The retarded kernel sin(tx)/x is entire in x² and periodic in p. Shift the contour and integrate cos(sx) from 0 to t. Its site matrix element on the infinite lattice is bounded by

    |t| exp[−λ(|r|−vλ |t|)],   vλ=sinh(aλ/2)/(aλ/2).

For Weyl operators of single-site positions the commutator norm is at most this expression times the product of their amplitudes by the central commutator formula. [Arb](lr.log) gives vλ<1.002607 for λa=1/4. Periodic images require summing their envelopes. This Lieb–Robinson type estimate concerns a finite-range linear control. It does not imply exact vanishing before a front, or control the interacting gauge and frame degrees of freedom. See [local tests](../local/README.md) for other stencils.

All covariant comparisons use an input metric. The lattice studies use a supplied pitch and canonical time. Neither demonstrates emergence of units or excludes a fundamental metric giving the same records.
