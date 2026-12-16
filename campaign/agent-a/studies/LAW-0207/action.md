# One gauged source, its decay pole and the energy it carries

[Primary forecast](plan.md) · [Lean](Pole.lean) · [Exact algebra](algebra.py) · [Two-body calculation](pole.py) · [Metric](metric.py) · [Extensions](cuts.md) · [Audit](audit.md)

## What generates the response?

**Analytical model definition.** Use signature +−−−, ℏ=c_light=1 and the charged particle mass as unit. Let D be the spin covariant derivative plus i e Σ wᵢ Aᵢ. The background metric is external. Start with a Dirac particle and its antiparticle, a real neutral auxiliary pseudoscalar φ, and two Stückelberg fields. Per invariant volume use

    L = ψ̄(i γ·D − 1)ψ + φ ψ̄ iγ₅ ψ − c φ²/2
        + Z [(∂φ)²−n φ²]/2
        + Σᵢ [−Fᵢ²/4 + (aᵢ Aᵢ−∂θᵢ)²/2].

Here a=(μ,1), w=(1,1/4), μ=.5 or .25. The soft matching is e²=16π²/z₀=.499698104… from the [previous response](../LAW-0206/action.md). In the code z₀=Σ(N_s+4N_D)E₁(v/64)/3 for the five inherited mass rows. This reproduces the same screened spacelike exchange e² Σ wᵢ²/(Q+aᵢ²). The two gauge shifts Aᵢ→Aᵢ+∂αᵢ, θᵢ→θᵢ+aᵢαᵢ act with phase −e Σwᵢαᵢ on ψ. The source bilinear is neutral. At Z=0 eliminating φ gives the attractive local term (ψ̄iγ₅ψ)²/(2c). Unit Yukawa coupling fixes the convention for the interpolator. It cannot fix an independent finite kinetic operator. A rescaling of φ alone rescales both amplitudes and the inverse derivative, leaving the width unchanged.

**Chosen reduction.** Keep the quadratic neutral response irreducible with respect to φ and sum its repeated propagation. Fix the charged pole mass and its field subtraction on shell. Use the zero-invariant subtraction for the production form factor. Regulate the cut by a common upper squared invariant U. For the equal-mass pair U=20 gives relative momentum two. This is an effective spectral cutoff, with no claim of a gauge-preserving regulator of all microscopic loops. There is one constant fit per m=1.50 or 1.99, n=m². These are alternatives, not two predictions of a single fitted mass. No imaginary part, boost, stress or derivative is fitted. The primary choice is Z=0.

## Normalization from the same intermediate states

**Analytical optical reduction with certified evaluations.** Define the sign so the propagator is 1/F, with

    F(s)=Π(s)−c+Z(s−n),    Π(s)=∫^U ρ(t)dt/(t−s),    s=p².
    d(s)=F′(s),    F(s★)=0,    R=1/d(s★).

The plan and [independent spectral test](rival/README.md) use the opposite overall sign for the inverse. The root, positive inverse slope convention d and width are identical. At a simple pole the normalized external coupling per end is √R with a consistent complex branch. This is the Laurent residue of this interpolator. It is neither a probability nor a count of constituents.

On the upper lip, Im Π=πρ. Divide the integrated squared production amplitude by 2π, including the identical-particle factor. For the pair, the pseudoscalar spin trace is 4(p·q+1)=2t, and integrated phase space β/(8π), β=√(1−4/t). Thus

    ρ_f=t β/(8π²),    d₀=∫₄ᵁ ρ_f(t)dt/(t−n)².

The two vector orderings of the Dirac loop add. The parity-odd numerator reduces to the four-gamma trace with γ₅, leaving the fermion mass times ε^{μνρσ} k₁ρ k₂σ. Shifting the combined three denominators and integrating the loop gives the [inherited coefficient](../LAW-0206/pair/README.md)

    Cᵢⱼ(s)= e² wᵢwⱼ/(2π²) ∫_{x,y≥0,x+y≤1}
             dx dy/[1−(1−x−y)(aᵢ² x+aⱼ² y)−sxy].

This tensor contracts to zero with either vector momentum. The polarization sum gives |C|²λ/2, phase space √λ/(8πt), λ=(t−A)(t−B), A=(aᵢ+aⱼ)², B=(aᵢ−aⱼ)². Sum over i≤j. The primary calculation matches the local φ Fᵢ F̃ⱼ operator at n and holds its coefficient fixed,

    ρᵢⱼ=(2−δᵢⱼ) Cᵢⱼ(n)² λ^(3/2)/(64π² t),    A<t<U.

The heavy pair contributes dispersion even when it cannot be emitted. The [running comparison](cuts.md) removes the per-depth vertex approximation. The [charged corrections](cuts.md) add the virtual and real production channels. They do not include the complete next correction to the decay amplitude.

## Continuing the pole

**Analytical formula, Arb/Acb certificates.** For a cut set w(t)=√[(t−A)/(t−B)], y=w(U), h=w(s), J=∫w(t)dt/(t−s). The change of variables v=w(t) gives

    J=2 atanh y + h [log((y−h)/(y+h)) + iπ].

Carry the upper boundary value into the lower half plane for each open channel. The physical lower boundary uses −iπ. Below threshold B<s<A use 2 atanh y−2u atan(y/u), u=√[(A−s)/(s−B)]. At m=1.5, μ=.5 the mixed channel is exactly at threshold. Its factor t−A kills the singular first derivative of J in the product limit. Use J(A)=2 atanh y there, the physical continuation at the displaced pole, and retain the other sign in [the log](pole.log).

Write Mⱼ=∫tʲ w(t)dt. With A=4,B=0 the pair contributes (M₀+sJ)/(8π²). For each vector pair remove its constant prefactor. Its transform is

    M₁+(s−A−2B)M₀+AB² M₋₁/s+(s−A)(s−B)² J/s.

[Exact partial fractions](algebra.log) and direct contour-free quadratures on the physical sheet at n±.04i test values and derivatives. Real mass subtraction sets c=Re Π(n+i0). A separate prediction keeps c₀=Π_f(n) when switching on the vector pairs. For m=1.99, μ=.5, U=20, c₀=.283546585413 and c=.283963384612 before charged dressing. Keeping c₀ moves the mass by −.00051795248 and gives Γ=.00011904875. With c, the shift is +7.50472×10⁻⁸, Γ=.0001162571244, R≈4.884594+.013212i. For U=12,20,36 the recalibrated Γ/gap is 1.22343%, 1.16257%, 1.11083%. The dependence on the cutoff survives one subtraction.

For each local two-body root take a Newton proposal b, d_b the midpoint derivative and radius r=10⁻³². Bound L=sup |1−F′/d_b| on the enclosing complex box. The disk lies below the cut, L<.01 and |F(b)/d_b|+rL<r. The contraction principle gives a unique root **in the disk**. No claim about every sheet or the full spectrum follows. The interval Taylor extension uses the same argument with enlarged disks. Positive ρ and Z≥0 give Im F with the sign of Im s on the physical sheet. The [spacelike check](window.log) also tests the real axis.

Set √s★=M−iΓ/2, E_P=√(s★+P²). Equating imaginary parts gives Re E_P Γ_P=MΓ exactly for Γ_P=−2 Im E_P. At P=5,6,8 the shallow two-body .5 widths are .0000429905, .0000365982, .0000280637. The relative discrepancy from nominal time dilation is below 4×10⁻⁸ here. This tests the scalar covariant reduction. The [microscopic moving shell](pair/README.md) fails two 1% tests at P=8. It would be invalid to use the scalar identity as evidence of closure of that shell.

## Hilbert variation before eliminating the cuts

**Analytical minimal completion with proved and certified substeps.** Realize each positive weight by a canonical continuum of scalar channel fields X_t in the same quadratic source action. Add ∫dt [(∂X_t)²/2−t X_t²/2+√ρ(t) φ X_t] and keep the local φ terms above. This represents the cuts once, replacing the computed loops in this sector. Solving gives X_t=√ρ φ/(t−s). Vary the full invariant volume and kinetic operators before this elimination. With k²=s, p²=r, l=k−p, the two channel legs give the kinetic tensor and the mass term. The two mixing insertions contribute 1/(t−s)+1/(t−r) to the scalar coefficient, and the channel mass contributes −t/[(t−s)(t−r)]. Thus

    A=Z+∫ρ dt/[(t−s)(t−r)],    H=−c−Zn+∫(t−s−r)ρ dt/[(t−s)(t−r)],
    Γ^{ab}=A(kᵃpᵇ+pᵃkᵇ−η^{ab}k·p)−η^{ab} H,
    sA+H=F(s),   rA+H=F(r),   lₐΓ^{ab}=F(s)pᵇ−F(r)kᵇ.

This fixes the minimal divided difference away from coincident invariants. Continue both legs to the same sheet. At the double pole A=d, H=−s★d, and RΓ^{ab}(p,p)=2pᵃpᵇ. The cancellation uses the **same** derivative that controls the decay. A free-source insertion instead leaves |1−d₀R| between 9.47% and 9.57% for the shallow corrected benchmark. The normalized identity alone cannot determine d.

[Independent quadratures](metric.log) test the unequal spacelike pairs −(.25,1) and −(1,4). With momentum P along z and transfer √Q along x, E²=s★+P²+Q/4, the minimal normalized 00, xx and zz entries are 2(s★+P²), 0 and 2P²+Q/2. Tested Q=0,.25,1,4. These complex quantities describe analytic residues. A detector measures a real transition distribution including background and support. The auxiliary representation supplies a specific transverse completion. An extra curvature term proportional to (lᵃlᵇ−η^{ab}l²) preserves the Ward identity. Even all elastic one-insertion data can miss the [two-channel curvature rival](stress/README.md). A microscopic variation of the regulated Dirac and gauge kernels, including the triangle, seagulls and stress of the radiation apparatus, remains open.
