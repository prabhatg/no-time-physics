# A mobile compressible surface

[Protocol](plan.md) · [Additional control](additional.md) · [Background and exchange](kernel.py) · [Test](fluid.py) · [Arb and solver log](fluid.log)

**Motion of a locally conserved perfect fluid does not remove the growing root of the frozen angular model.** At x=.997 the corrected density profile gives Im ω/q_hub≈.700263, close to the prescribed-source .699858 of [LAW-0237](../../LAW-0237/matching.md). The finite wave number calculation bounds the response from this fluid alone. Other subleading gravity terms, radial evolution, global constraints, material microphysics and the physical cutoff are separate questions.

## A weak hydrostatic barotrope

A flat-density core cannot support a pressure gradient through a finite derivative dP/dρ in a single barotrope. An entropy profile would require an additional variable. Instead let x=R_L/R_star, h=(x−.99)/.01 in the taper, μ=mR_star=10⁻⁵. Write the density in pM²m² units as ρ=3T_c f with

    f=(1−.001x²) F,    F=1 for x≤.99,   F=(1−h)²(1+2h) in the taper.
    T(x)=3T_c ∫₀ˣ z² f(z) dz / x³,     T(1)=1000.

The gravitational equations and lapse choices are those of [the previous shell](../../LAW-0237/exterior/README.md). The kernel reuses its Einstein exchange and derivative routines. The density change applies to the entire interior. The exact polynomial integral gives T_c≈1015.73926467. Since f decreases, T stays between its endpoint values. A common interval Newton inclusion for 999≤T≤1017 gives 998<Q<1020 throughout, where Q is the visible Z−P_potential in the earlier notation. In this paragraph P denotes material pressure. The leading visible metric gives d ln N_L/dx=μ²xQ/2. Hydrostatic conservation dP/dx=−(ρ+P)d ln N_L/dx gives at first weak order

    P(x)=(μ²/2) ∫ₓ¹ ρ(z) z Q(z) dz,    c_s²=dP/dρ=μ² x f Q/(−2f′).

This specifies a barotrope on the sampled densities by monotonicity. A conserved particle density is obtained up to normalization by integrating d ln n=dρ/(ρ+P). The equilibrium is constructed for this one weak profile. The equation of state is inferred, with no independent nuclear interpretation. Corrections to the force from active pressure and pressure in the conservation factor enter at the next weak order.

Since −f′≥.002 x F and ρ decreases, P/ρ≤2.55×10⁻⁸ and 0<c_s²≤2.55×10⁻⁵ in the open star including the center by continuity. At the surface c_s² tends to zero. The pressure enclosure at h=.7 uses 12 and 48 subintervals, integrating the polynomial weight exactly and bounding Q by interval Newton over each monotone mean-load range. There P/ρ≈5.337×10⁻¹¹ and c_s²≈8.62129×10⁻¹¹. The Newtonian Jeans reference in leaf units is k_J²=m²ρ/(2c_s²), from the short-distance Einstein coupling 1/(8πpM²). This is a scale comparison, without a modified-gravity Jeans claim.

| q_hub R_star | q_L/k_J | q_L times density length |
|---:|---:|---:|
| 10 | .507 | .0170 |
| 10⁶ | 50,722 | 1,698 |

Here q_L=b_L q_hub, and the density length is R_star f/|f′|. The longer wave fails both local tests. The high wave number is a finite reference for which a perfect-fluid description must separately be justified.

## Conserved perturbations and the sound denominator

Use the proper rest frame on the visible leaf and metric η_ab+h_ab of signature −+++. In this section h_ab is the metric perturbation. For exp(Γ_L τ+i q_L X) write r=Γ_L/q_L=a_L Im ω/(b_L q_hub), δ=δρ/(ρ+P), v the longitudinal coordinate velocity and H the spatial trace. Freezing the background coefficients, the principal conservation equations including the metric forcing are

    r(δ+H/2)+i v=0,      r(v+h₀X)+i(c_s²δ−h₀₀/2)=0,
    (r²+c_s²)δ=h₀₀/2+i r h₀X−r² H/2.

For nonzero r the transverse velocities obey v_⊥=−h₀⊥. A pure gauge perturbation h_ab=∂_a ξ_b+∂_b ξ_a produces zero δ at constant density, a test that fails if the shift is omitted. A negative squared sound speed or a real-frequency resonance would invalidate the denominator argument. The cold static limit r=c_s=0 is singular. The growing branch at finite r has a uniform bound even as c_s→0.

For .68≤Im ω/q_hub≤.72 the interval map gives 1/3≤r≤2/5. In maximum component norm the equations imply |δ|≤9‖h‖ and |v|≤4.2‖h‖. Z3 checks these inequalities. Perturbing the covariant perfect-fluid stress gives δT₀₀=δρ−ρ h₀₀, δT₀ᵢ=−(ρ+P)vᵢ−ρ h₀ᵢ, δTᵢⱼ=δP δᵢⱼ+P hᵢⱼ. Thus ‖δT‖≤10(ρ+P)‖h‖ for the stated sound range.

## What finite feedback can change

Use the [prior response](../../LAW-0237/exterior/shell.py) in units q_hub=1 for its principal symbol, normalizing metric perturbations per unit χ_L/(M√p). In the frozen harmonic Einstein iteration the trace-reversed inverse has component norm ≤6/(b²+a²γ²), γ=Im ω/q_hub. The denominator is greater than one and the dimensionless leaf source J has each component below two in absolute value. The zeroth metric therefore has norm ≤12. The material stress insertion is bounded by

    η=60(ρ+P)(μ/(q_hub R_star))² < 3.946×10⁻¹⁸

at q_hub R_star=10⁶. A geometric series bounds the change in the metric by 12η/(1−η). Contracting the scalar equation with J/2 and transforming by the map volume D=aζb²>.48 gives |ΔLL|≤16·2·12η/[2D(1−η)]<1.55×10⁻¹⁵. Only LL receives this insertion in the disjoint leaf propagators. Corrections to the branch coefficients from the new density profile are already included and much larger.

The [interval log](fluid.log) gives a pole between .7002628222480 and .7002628222487 within that feedback budget. With Euclidean time τ_E=iτ the wave vector has time entry −Γ_L. The zeroth leaf response −2(J−I tr J/2)/(b²+a²γ²) gives δ≈−1.476827435 and v/i≈.154331493 per unit χ_L/(M√p) in the stated sign convention. Ignoring the shift instead gives δ≈−3.21911. A finite material motion thus need not imply a large change in the gravitational determinant.

**Scope of the bound.** The isolated stress insertion is a frozen, gauge-fixed diagnostic. Stress conservation in a perturbed metric contains connection terms, so δT alone need not be transverse in the unperturbed flat frame. Full finite-frequency gauge consistency needs the corresponding background curvature terms, link corrections and constraints at that order. The small insertion is not a gauge-invariant prediction of the total subleading correction. As a separate robustness test, at .68 and .72 the principal LL entries are respectively >4 and <−4, RR<−1 and |LR|<.01. Any real continuous two-by-two correction bounded by .5 per entry there preserves opposite determinant signs, even if nonsymmetric. A growing root follows if elimination remains regular throughout the bracket. Neither that complete error bound nor a global mode has been established.

The calculation uses metric proper rates and spatial wave numbers. The causal order supplies neither standard here. A fundamental metric with identical observations is allowed. Run bash replay.sh with the parent dependencies. Eight Z3 checks give six exclusions and two controls.
