# Why damping a point interaction fails after matching

[Forecast of the fourth-order sign](uv-plan.md) · [Scalar implications in Lean](High.lean) · [Arb and Z3](verify.log) · [Numerical angular check](direct.log) · [Low-energy matching](matching.md)

## The obstruction

Use the real singlet part of the [LAW-0211 model](../LAW-0211/spin/README.md) at unbounded momentum. This is a test of a three-dimensional reduction. At the outset set the independent fourth-order kernel to zero. Change basis exactly, then truncate the transformed energy **after** including the correction forced by elastic matching. The result has trial energies unbounded below, even though the first-order change alone produced a bounded equation. The effect can be located quantitatively.

Let a and b denote the attraction divided by free energy on increasingly broad high-momentum log packets, before and after tapering the tree interaction. Count one exchange as order λ, physically second order in the probe charges. The limiting attraction through λ² at λ=1 is

    T(a,b) = b + (a²−b²)/2.

For 0≤b≤a≤2 this is at least a²/2 because b(2−b)≥0. For a>2 concavity gives at least min(a,a²/2). Thus **a>√2 excludes every such repair** with the bounded generator and common approximate eigenpackets specified below. For the benchmark a=1.70255804, b=.91702733, T=1.94590971. To pass just this trial, the original irreducible interaction must add at least **.94590971** of the free energy as repulsion at fourth order, or another premise must change. No sufficiency follows. For a=5/4, b=1/8 the scalar obstruction switches off. An arbitrary new positive term can also reverse the test. See the [solver witnesses](verify.log).

## Exact form calculation

Let E be multiplication by √(m²+p²), with m>0. Use the attractive signed V₀,V₄ and skew S of [matching](matching.md). Write

    A=−E^(−1/2) V₀ E^(−1/2)/2,    B=−E^(−1/2) V₄ E^(−1/2)/2,
    G=E^(1/2) S E^(−1/2).

Because [S,2E]=V₄−V₀, G+G*=B−A. The energy of exp(λS)(2E+λV₀)exp(−λS), between E^(−1/2) legs and divided by two, is

    exp(−λG*) (I−λA) exp(−λG).

Expanding, the added **attraction** at λ² is −[G*(A+B)+(A+B)G]/2. Suppose unit vectors f have Af→af and Bf→bf in the sense of vanishing norm residuals. Then the expectation of the added attraction is

    −(a+b) Re⟨f,Gf⟩ + o(1) → (a²−b²)/2.

The error is bounded by ‖G‖ times the sum of the residual norms. A common independent term enters unchanged at this order. Its effect on one-shell scattering is separate from the change between representations. The [Lean proofs](High.lean) cover the scalar reduction, passage to the limit, uniform bound, required repulsion and loss of any lower bound when the physical test norm tends to zero.

## Why the packets and operators exist here

Here and below singular integrals are symmetric limits excluding |q−p|<ε. Work on full momentum space with measure d³p/(2π)³. Only the spin singlet is needed. Put h(k)=k²D_P(k²)∈[1,W], nondecreasing. Kernels A and B are dominated by const/(√(pq)|p−q|²) for radial magnitudes p,q. The Schur weight p^(−3/2) works by scaling ∫d³q/(q²|p−q|²)∝1/p, finite at both singularities and infinity.

For S and G use [the kernel](matching.md) with t=(E_q−E_p)/|q−p|. The following argument supplies a norm bound uniform in the cutoff and in dilation.

1. When q/p lies outside [1/4,4], the bound is const·max(p,q)^(−3) times 1 or √(E_p/E_q)≤max(1,√(p/q)). The same Schur weight works in both directions.
2. Split output into dyadic shells R≤p<2R with input on a fixed enlargement. Their input overlap is bounded. Rescale both vectors by R. Away from the diagonal on comparable shells ordinary integration suffices. Near it put q′−p′=ρω. Remove the radial factor h(Rρ). For ρ<1/4 Taylor expansion gives kernel b(p′,ω)/ρ³ plus a uniformly O(ρ⁻²) remainder. The leading b is smooth and odd in ω because t→v·ω and the remaining factors are even. The energy ratio tends to one. All required derivatives are uniform because the dimensionless energy is √((m/R)²+p′²) on an annulus, with only differences, inverse energies and bounded ratios entering. The remainder is Schur integrable.
3. Extend b smoothly in p′ to a periodic box using a cutoff equal to one on the shell. Fourier coefficients decay uniformly at least as (1+|n|)⁻⁴. Each term is a modulation times convolution. By oddness its multiplier uses ∫h(Rρ) sin(ρ ξ·ω)dρ/ρ on a truncated interval. Bounded sine-integral primitives and monotonicity bound this by const·W independently of frequency and truncation. Plancherel and summability give uniform boundedness and strong convergence as ε→0. Sum squared shell estimates. This also covers multiplying h by the monotone spectral filter below.

S is skew-adjoint by symmetry of the cut. Bounded G implies exp(λS) preserves the kinetic form domain. These statements concern forms. No choice of a self-adjoint extension for an unstable Hamiltonian is needed.

Dilate a fixed annular packet to momenta R times larger. A,B in scaled coordinates converge strongly to massless kernels with h=W. The same Schur majorant applied to the absolute input dominates pointwise integration and the resulting L² functions. On normalized radial singlets write f(p) proportional to p^(−3/2) times a unit L² function of log p. Homogeneity gives scalar convolutions with integrable positive kernels. Take smooth profiles L^(−1/2)φ(log p/L), φ supported in (0,1). For each fixed translation the residual in L² vanishes as L grows. Dominated integration gives the two approximate eigenvalue relations with eigenvalues the kernel integrals. The limits are R→∞ first and then L→∞, or a diagonal sequence. Physical trial states E^(−1/2)f have norm squared ≤1/R. A negative limiting form therefore violates every lower bound after normalization.

For x=q/p, c the angle cosine, D=1+x²−2xc and δ=(1−x)²/D, the integrals are

    (αW/2π) ∫₀^∞ dx ∫₋₁¹ dc [2−(1+c)δ/2] / [D(1+ζδ)].

Take ζ=0 and 4. [Independent integration](direct.py) uses inversion x↔1/x and log(D/(1−x)²). [Certified constants](verify.py) evaluate the [parent analytic primitives](../LAW-0211/spin/README.md). No refit or statistical uncertainty is included.

## Higher orders induced by the same map

Exploratory extension. Under dilation G also converges strongly. On smooth compact annular inputs subtract the local odd term times the value of the input, whose integral on a centered sphere is zero. The remainder is integrable as above, converges pointwise almost everywhere, and outside an enlarged annulus is bounded by const·min(1,p^(−5/2)). Extend by the uniform bound. The limiting G preserves radial singlets and commutes with log translations. Hence in the radial Fourier representation it is a scalar multiplier and commutes with its adjoint, A and B. The normalized energy on the broad packets therefore tends to

    (1−λa) exp[λ(a−b)].

Indeed the limiting operator is (I−λA) exp[λ(A−B)], and bounded power series preserve the approximate eigenpacket property. Coefficient n≥1 is −[(n−1)a+b](a−b)^(n−1)/n!. All are nonpositive. [Hard.higher and Hard.trunc](High.lean) check this sign and the finite sum inequality. The exact limiting energy at λ=1 is −1.54111 in free units. This is the series of induced operators alone. Physical loop coefficients need not have these signs.

## Connecting to gravity

The [six-group stress rivals](gravity/README.md) with half or all of row 16 removed have a=1.615±.00021 and 1.4583±.000076. Both exceed √2. Their taper-only b values near .870 and .786 pass, while the induced fourth-order ratios near 1.796 and 1.540 fail. Even their most favorable bounds a²/2 exceed 1.30 and 1.06. This calculation uses the same filtered charge spectrum that entered the stress test. A physical cutoff, new short-distance dynamics, a different current or a repulsive irreducible term can evade it. The packets extend beyond the Planck regime. This calculation cannot infer the fate of ordinary atoms.
