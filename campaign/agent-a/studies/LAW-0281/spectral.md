# Spectral gravity and a sign obstruction for signed cutoffs

[Primary forecast](plan.md) · [Direct Hessian](direct/README.md) · [Lean](Core.lean) · [Intervals and tests](response.py) · [Log](response.log) · [Repair design](stability.md)

## How the two fields enter one operator

Treat the coframe and unitary internal connection as variables of a Euclidean action. Use the Hermitian covariant Dirac operator with the torsion-free spin connection and, for a test charge, ∇+iA. Set ℏ=c=1. On an infinite flat reference space use localized perturbations or action densities in the limit of large periodic boxes. Subtract the flat density **times invariant volume**, including its variations. For a Dirac mass m use D²+m². The single-species bosonic action is κ Tr exp[−(D²+m²)/Λ²] with that subtraction. Ordinary covariant fermions can be coupled to the same operator. This adopts the [spectral action principle](https://arxiv.org/abs/hep-th/9606001) as a kinetic boundary condition. It is not the logarithm of a fermion determinant. Unitary equivalence under frame rotations, bundle gauge transformations and coordinate pullback of the spin data preserves the trace. The spin geometry and positive value of Λ are supplied. Selecting this action does not derive the metric or cancel dynamical vacuum loops.

## Exact in momentum at quadratic order

Let x=q²/Λ² and F(x)=∫₀¹ exp(−xu(1−u)) du. For one massless Dirac field the infrared terms in units κ/(4π)² are −Λ² R/3 and (2/3) FμνFμν. Here F without indices is the parameter integral. For quadratic curvature use [Codello and Zanusso, Eqs. 5.1–5.3](https://arxiv.org/pdf/1203.2034), U=R/4 and tr Ω²=−Riem²/2 in the spin sector. Replace Riem² by 4 Ric²−R² at this order with the same form factor between the curvatures. Boundaries and topology-changing variations are excluded. The coefficients B of Ric² and C of R² satisfy

    x²B = 2x/3 + 4(F−1) + x(F−1)
    x²C = (2−3F)x/12 − (F−1)/2.

For δg=2h let P=I−qqᵀ/q², hₜ=P h P. In units κ Λ⁴/(4π)² the quadratic action becomes

    K[h] = 4 H(x) tr(hₜ²) + 2(F−1) (tr hₜ)²,
    H(x) = (1+x/4)F(x)−1.

Indeed R² contributes 4x²(tr hₜ)² and Ric² contributes x²[tr(hₜ²)+(tr hₜ)²] in these units. [Lean](Core.lean) checks the algebraic reduction. At x→0 the tensor expression is x[tr(hₜ²)−(tr hₜ)²]/3. This is the full Fierz–Pauli form for our source convention. The transverse trace eigenvalue at finite momentum is (10+x)F−10, beginning at −2x/3, the Euclidean conformal sign. This scalar direction is not being counted as a physical propagating particle. A constrained Lorentzian theory and a contour prescription would be required. We test a necessary transverse tensor condition.

The gauge coefficient multiplying FμνFμν is F+2(F−1)/x. Thus the transverse kinetic shape is proportional to A=xF+2(F−1)=−4xF′, strictly positive for x>0. A single exponential has equal directional slopes and massless tensor and photon zeros with positive two-derivative coefficients. For a conserved Lorentzian source the low-energy continuation has the same null cone in both sectors. The exact Euclidean action has a further tensor zero. The [independent spin calculation](direct/README.md) agrees with [Kurkov, Lizzi and Vassilevich](https://arxiv.org/abs/1312.2235), after removing the volume term. We make no priority claim for this form factor or its large-momentum limit.

For a heat time t>0 and mass m multiply the tensor by t⁻² exp(−tm²/Λ²) and use argument tx. The gauge shape gets t⁻¹ exp(−tm²/Λ²). At fixed t=1 a mass rescales all entries and leaves the normalized spectral shape unchanged. The [branch test](branch.md) compares the sum of a tree response and this continuum correction. In the single heat case the tensor zero is at q/Λ between 2.6015618714158764 and 2.6015618714158770. It is **above** the proposed low-energy domain q≤Λ.

## Why a signed profile still fails globally

Allow a real signed measure dμ(t) on t>0 with ∫(1+t⁻¹+t⁻²)d|μ| finite, absorbing fixed mass factors. This includes every finite signed sum of positive heat times. Require positive infrared slope ∫dμ/t>0. Define

    K(x) = ∫ H(tx) dμ(t)/t²
    P₀(x) = ∫ [1−F(tx)] dμ(t)/(t² √x).

Integration by parts in u gives 2yF′(y)=1−(1+y/2)F(y). Consequently

    x^(3/2) P₀′(x) = K(x).

The bounded derivative |F′|≤1/6 and the assumed moments justify differentiation on compact positive intervals. Dominated convergence gives P₀(x)/√x → ∫dμ/(6t)>0 at zero. At infinity |P₀(x)|≤∫d|μ|/t² divided by √x, so it tends to zero. It must descend somewhere. **Every such profile has a negative tensor response at some positive spacelike momentum.** Even a signed profile tuned to eliminate the volume moment cannot stay nonnegative everywhere. This statement does not cover arbitrary non-Laplace spectral functions, independent nonlocal counterterms or new degrees of freedom.

[Lean](Core.lean) checks the primitive identity and the descent theorem. On an interval whose right value is lower, add a small increasing linear function. The maximum cannot be at the right endpoint. A nonnegative derivative would supply a higher nearby right point, a contradiction. The derivative-to-secant inequality is checked algebraically. The integral, limits and differentiability are analytical inputs.

[Arb](response.log) encloses integrated alternating Taylor bounds, using ∫[u(1−u)]ⁿ/n! = n!/(2n+1)!. At x=8 the single exponential gives −.04001789. For t=(1,2) and weights (−1,4), the volume moment vanishes and the gravitational moment is one, yet at x=π²/4 the tensor is −.03590782. The signed gauge response also becomes negative by x=16. This is distinct from cancellation of bosonic and fermionic determinants by the [supertrace partners](vacuum/README.md).

## Local repair and the exchange test

Add a bare positive term a x to the tensor kernel. For the single exponential a=1/12 suffices for positivity for all x>0. Jensen gives F≥exp(−x/6). For 0<x<12, compare this bound to (1−x/12)/(1+x/4). The log ratio starts at zero and has derivative −1/6+16/[(12−x)(4+x)]≥1/12. Above 12 the claim follows from F>0.

Now impose the stronger hypothesis that physical TT exchange after removing local polynomial contacts has propagator D(x)=1/(a x+K(x)) and admits an unsubtracted positive spectral representation ∫dρ(s)/(x+s), s≥0. This would make xD(x) nondecreasing since each x/(x+s) is nondecreasing. But H is bounded for x≥0 (xF≤4 by splitting at u=1/2). Therefore K is bounded and xD→1/a. At any negative K with positive denominator, xD>1/a, which contradicts monotonicity. The [Lean order argument](Core.lean) applies to **every finite positive a** for which the repaired denominator stays positive. At a=1/12 the [explicit witness](response.log) drops from 14.72368738 at x=16 to 13.10652938 at x=64. The bare repair passes Euclidean positivity and fails this exchange test.

This excludes a specified fundamental propagator, not every metric theory. A gauge-dependent field need not have a positive spectral density. A finite-cutoff effective action need not extrapolate through these momenta. Neither a finite-order curvature truncation nor a spacelike zero by itself establishes a physical Lorentzian ghost. The signed-profile and exchange arguments are distinct from the numerical lattice results.
