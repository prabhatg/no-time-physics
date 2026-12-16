# A positive electric spectrum can hide a negative fermion current

**Certified algebra under a dispersion reduction.** For the common signed-mass prescription, no nonzero positive combined cut of finite total weight can keep the resolved Dirac current positive. Even without finite total weight a two-derivative scalar intervention fails if the soft electric moment is finite. This excludes these regulator-weighted probes as physical observables in a positive Hilbert space. It does not prohibit using a signed regulator temporarily.

[Forecast](plan.md) · [Contact forecast](contact.md) · [Lean](Moments.lean) · [Z3](guards.py) · [Arb](integrals.py) · [Stress audit](../gravity/README.md) · [Recoil](../transfer/README.md)

## Common law

Use a supplied four-dimensional metric and the [previous balanced count](../../LAW-0200/common/README.md). Each of N copies has two complex scalars and one Dirac field of equal unit charge and common squared mass t≥1 at each component of a signed mass weight dw(t). Apply that weight to every loop. The flat vacuum cancels before weighting. At timelike mass squared s=4u let rₜ=√max(0,1−t/u), Rⱼ=∫rₜʲ dw(t) and ρ=R₁. Normalize the per-copy form factors at Euclidean squared momentum z by

    Z(z)=2B(z),    B(z)=∫₁^∞ ρ(u) du/(u+z/4)/(16π²).
    Iₖ=∫₁^∞ ρ(u)u^(−k) du,    M=I₀,   J=I₁.

Assume unsubtracted dispersion, no independent gauge or gravitational stiffness and no extra local terms. The underlying heat weight W(τ)=∫exp(−τt) dw(t) satisfies

    W(τ)=τ^(3/2) ∫ √u ρ(u) exp(−τu) du / Γ(3/2).

This follows by shifting u by t in the inner integral. Conversely this formula specifies the prescription for continuous ρ (equivalently the one-sided fractional derivative of order 3/2 of √uρ divided by Γ(3/2), in distributions). Only local convolutions and the indicated Laplace transforms are required. A positive heat weight need not represent positive species. With ρ≥0 the integrals of W/τ² and W/τ are 2M and J. The minimal induced heat coefficient and photon then obey

    1/G=NM/π,    e²=8π²/(NJ),    D(z)=1/[zNZ(z)],    C=D(∞)=2π²/(NM)=2πG.

The last relation follows by monotone convergence. With curvature coupling ξR the inverse G acquires a factor 1−4ξ, unobservable in flat charge measurements. The [independent gravity calculation](../gravity/README.md) calls this M by the name J and this ρ by the name M. These are induced coefficients in mass units. Supplying a bare coefficient changes the inference.

For a compactly supported finite signed regulator with zero zeroth and first mass moments, Abel convolution gives ∫₁ᵁ √uρ(u)/√(U−u) du=(π/2)∫(U−t)₊ dw(t)=0 above the support. This precludes nonzero nonnegative ρ. A single difference of two equal-count masses gives ρ≥0 but a 1/u tail, hence infinite M. The unsubtracted physical mass alone has divergent J. See [subtracted supersymmetry](../ward/README.md).

## Resolved probes

Integrating each mass component first gives

    Rⱼ₊₂(u)=(j+2)/(2u^((j+2)/2)) ∫₁ᵘ v^(j/2) Rⱼ(v) dv.

For positive ρ both successive averages are nonnegative. Exchanging nonnegative integrals gives ∫u^(−k)R₃=3Iₖ/(2k+1), ∫u^(−k)R₅=15Iₖ/[(2k+1)(2k+3)]. The free vector pair cuts in common units are R₃ from the two scalars and H=3ρ−R₃ from the Dirac current. At finite M

    ∫ H du=0,    ∫ (1−1/u) H du = −2J < 0.

Hence the negative part has unweighted area at least 2J. Different weights for scalars and fermions do not help if the full identity is kept with the scalar bubble. For x=R₁ᶠ−R₁ˢ and y=R₃ᶠ−R₃ˢ it requires y=3x. Then 2uy′=3(x−y) and (uy)′=0. Regular threshold data force x=y=0.

An on-shell squared-mass insertion at each scalar vertex, as in a Hermitian symmetrization of φ†(−D²)φ, gives the cut divided by u² as χ=ρ−2R₃+R₅. The first and second inverse moments are 0 and 8I₂/35. Thus ∫(1−1/u)χ du/u=−8I₂/35<0 even for finite J alone. This uses regulator masses in the operator. A completion with a physical fixed mass at the vertices changes the test. [Lean](Moments.lean) checks the moment arithmetic in common integer units and positivity of finite weighted sums. Z3 checks real implications. Integral transforms and dispersion hypotheses are analytic inputs.

**Bandwidth bound.** On [1,U], H≥0 implies (uR₃)′≥0 and ρ≥R₃/3. Consequently M≥v R₃(v) log(U/v)/3 for 1<v<U. Joint stress positivity requires ρ≥R₃, hence R₃′≥0 and M≥(U−v)R₃(v). [Ledger](../ledger.py) uses v=4 and ρ>.63 on [2,4] in the nine examples to give conservative ceilings. The sign brackets are sharper.

## Finite tests

Use ρ=r₁[1+(u−1)/L²]^(−j/4) with L=8,16,64 and j=5,6,8. [Scales](scales.csv) give I0 (zero-momentum integral J), M0 (M), B0, charge and induced coefficients. Decimal fields use lower 10⁻⁹ ticks with upper endpoint one higher unless stated. Arb maps u=1+x²/(1−x)⁴ and encloses the integral on [0,1]. All nearest counts N to 4/B(0) pass the 1% electric test against 1/8. Holding the L=16 integer fails at both other scales.

[Running](readings.csv) lists work D/2 for unit mean-square transverse or static sources and changes against the physical subtracted reference ∫₀¹ log(1+zx(1−x))dx=2(atanh(r)/r−1), r=√[z/(4+z)]. Mixed z=1/16,1/4 are accessible at spatial P=2 by continuation below the cut. All twelve L=64 changes pass 1%. [Neutral readings](neutral.csv) set alternative costs B(−m²), m=1.50,1.99. Holding the L=16 costs takes both through instability at L=64 and loses the shallow pole above the edge cost at L=8. With refitting the drive is (√(4+P²)−√(m²+P²))/(2−m) in 10⁻⁷ ticks. This uses imposed covariance before recoil.

[Sign brackets](cuts.csv) give L,j and lower ticks of 2⁻²⁰ for u at positive-to-negative crossings of H and χ. [Evaluator](cuts.py) integrates the averages by the Euler hypergeometric identity. The last five fields are sampled at twice the lower H marker. The derivative of u^(3/2)H has sign of 1+1/[2(u−1)]−(j/4)u/(u+L²−1), strictly decreasing through zero, so H crosses once. No uniqueness assumption is needed for χ.
