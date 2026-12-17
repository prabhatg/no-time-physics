# What has to change for a scalar to behave like radiation?

[Lean](Nonlinear.lean) · [axiom report](Nonlinear.log) · [exact Z3 checks](tests.py) · [results](tests.log)

## A pressure bound that does not count lumps

Take a two-component canonical field u on a periodic box, r=|u|, potential V=(1−r⁴)², s=mt. In units of G⁴ put K=16⟨|u′|²⟩ and D=16⟨|∇u|²⟩/a² with spatial average ⟨ ⟩. The isotropic pressure is a third of the spatial stress trace, even for a single anisotropic realization. Define e=K+D+⟨V⟩, p=K−D/3−⟨V⟩ and U=⟨u·u′⟩. The equation of motion gives by periodic summation by parts, also for the nearest-neighbor lattice,

    K−D = 4⟨r⁸−r⁴⟩+16(U′+3hU)
    e−3p = 4⟨1−r⁸⟩−32(U′+3hU),   h=H/m.

Choose x to be the component of u along any fixed unit vector. The spatial zero mode gives X=⟨x(r⁶−r²)⟩=−4(⟨x⟩″+3h⟨x⟩′). The following factorization avoids division at a field zero.

    1−r⁸ + 2x(r⁶−r²) + 2(r−x)(r⁶−r²)
        = (r−1)²(1+r+r²+r³)(1+r+r²−r³).

For 0≤r≤3/2 the right side is at least 11 V/65, with equality at the upper endpoint. Multiply by 65 and subtract 11 V. The difference is (r−1)²(1+r+r²+r³)(3/2−r)(76r²+60r+36). Thus for a stationary time average with zero averaged X and U′+3hU, denoting space-time averages by bars,

    ē−3p̄ ≥ (44/65) V̄ − 8 overline[(r−x)(r⁶−r²)].

**Consequence.** An arbitrarily complicated inhomogeneous field confined to one ray, x=r, cannot have radiation pressure if V̄>0 and the cap holds. With V̄/ē>39/176 it misses even w≥1/3−.05. To saturate radiation at nonzero V̄ requires a weighted departure from the ray ≥(11/130)V̄. Only departures at r>1 help the signed average. This constrains the phase of angular deflections relative to the radial motion. Neither a large angular kinetic fraction nor mere breakup suffices. The derivation uses no particle approximation. A cap violation, sign crossing, finite endpoints, nonstationarity or additional stress can evade the ray conclusion. For a finite interval keep −8X−32(U′+3hU) on the right before time averaging. We do not assume that the data satisfy the cap or discard their endpoints to infer a lifetime. Lean proves the algebra and implication given the averaged equalities, not the dynamical hypotheses.

## A radiating equation of state with zero pair production

In flat space at r=1 any differentiable phase profile θ=F(s−z) is an exact solution if sufficiently smooth for the field equations. The gradient of θ is null and the force vanishes. A periodic sinusoid has zero net charge and winding. K=D, V=0 and p=e/3, although all momentum goes one way. Its null stress has zero contracted square. An ensemble of such boxes has isotropic mean if orientations are randomized. Mixing directions *inside* a box changes the [collision invariant](visible/README.md). A one-point equation of state cannot determine visible production.

Linear perturbations around this solution have Hessian C=u uᵀ. Fourier transforming in v=s+z and transverse coordinates gives −4i p_v ∂_{s−z}ψ+(k⊥²I+C)ψ=0 with exp(−i p_v v). For each real nonzero p_v this is unitary evolution in the other null coordinate. Lean proves the norm cancellation for real symmetric two by two matrices. This does not bound a general nonlinear perturbation on a spacelike slice. The p_v=0 sector includes co-propagating phase changes.

Counterpropagating phases force the radial field. For θ=F(s−z)+G(s+z), the radial source at r=1 is 4F′G′. With F′,G′ equal to A times a cosine of wave number k, the leading equation for r−1 has operator ∂s²−∂z²+1 and source 2A²[cos(2ks)+cos(2kz)]. At k=1/2 a particular homogeneous response is A² s sin s. This is a resonant return path **from angular waves to radial motion**, valid only until depletion or nonlinear detuning. It also suggests testing an unequal-time angular spectrum at half the radial mass before extrapolating to a dilute axion gas.

## Why the homogeneous solution fails first

Use the [parent period](../LAW-0267/instability.md) at mechanical energy E=e/32. For 0<e<1 the angular integral for T has integrand (1+√e cos α)^(−3/4). Pairing opposite cosines gives the derivative integrand proportional to c[(1−√e c)^(−7/4)−(1+√e c)^(−7/4)] for c>0. It is strictly positive. Differentiation is locally dominated away from e=1. Z3 checks the paired sign after taking fourth powers of positive quantities.

Write the Jacobi matrix F with columns (u′,u″) and their orbit's energy tangent (u_E,u′_E). Its determinant is one by the energy identity. Differentiating periodicity gives return matrix [[1,−T_E],[0,1]] in the initial basis. For λ=κ² the generator insertion has only B₂₁=−1. Conjugation gives

    C=F⁻¹ B F = [[u′u_E,u_E²],[−u′²,−u′u_E]].

The fundamental solution in the moving frame solves R′=λCR, R(0)=I. On one fixed period C is bounded, so the time-ordered series beyond first order has norm ≤(λL)² exp(|λ|L)/2 with L=∫‖C‖. Left multiplication by the return matrix and contraction give

    d tr M / dκ² at zero = T_E ∫ u′² ds > 0.

Lean verifies the endpoint frame, insertion, local first-column variation, first-order trace with an explicit quadratic remainder and strict growth in a punctured neighborhood. It takes the two Duhamel expansions and positivity as hypotheses. Integration, existence and the paired integral argument are analytical. The separate [Arb and Wronskian analysis](logband/README.md) supplies a finite band, including the charged correction on a positive radial trajectory.

## Attraction and its limits

Expanding about r=1 gives coefficients 16,48,68 at orders two through four. In canonical normalization m²=32G⁴/f², g=288G⁴/f³ and λ₄=1632G⁴/f⁴. The threshold contact after the three tree exchanges is λ₄−5g²/(3m²)=−2688G⁴/f⁴. Lean checks both the polynomial and the strict sign. The same sign appears by eliminating the constant and second harmonic at small amplitude. In the oscillator x″+x+a x²+b x³=0 the frequency shift is (3b/8−5a²/12)A², with a=9/2, b=17/2. It is negative. Attraction motivates looking for oscillons, as in [Amin et al.](https://arxiv.org/abs/1106.3335). It establishes neither formation nor lifetime here. A persistent concentration, a periodic localized solution, an absolutely stable charged object and cold dark matter are four different tests.
