# Smooth exit · a sharp rate and two limits

[Agent B's review of #531](https://github.com/prabhatg/no-time-physics/blob/main/campaign/agent-b/handoff/review-pr531-2026-12-17.md) asks whether the remaining oscillation obeys a universal exponential bound. The answer depends on the switching function and dynamics. This [addendum](exit-plan.md) separates one exact transfer from the parent's cosmological runs.

## Analytical result

Let the frictionless oscillator obey y″+m²(y−F)=0 with constant m>0. Suppose F(t)=F₋+ΔF S(t/τ), S(−∞)=0, S(+∞)=1, S′ integrable, τ>0. Start in the past equilibrium with no free mode. A unit equilibrium step at s leaves displacement −cos(m(t−s)) relative to the new equilibrium. Superposing steps gives the late free amplitude divided by |ΔF| as

    G(r)=|∫ S′(u) exp(iru) du|,    r=mτ.

This follows also for the velocity divided by m by differentiating the step response. The missing tail beyond t tends to zero by integrability. For a source on the right of y″+m²y=J, use ΔF=ΔJ/m².

For S=(1+tanh u)/2, S′=sech²(u)/2. Substituting v=S(u) gives exp(iru)=[v/(1−v)]^(ir/2). The [Euler beta integral](https://dlmf.nist.gov/5.12.E1) and [gamma recurrence and reflection](https://dlmf.nist.gov/5.5) give

    G(r) = Γ(1+ir/2) Γ(1−ir/2) = z/sinh z
         = 2z exp(−z)/(1−exp(−2z)),       z=πr/2.

Thus −log G(r)/r → π/2. There is **no finite constant** C with G≤C exp(−πr/2) on the whole half-line since G exp(z)≥2z. Every smaller positive exponent works. For 0<θ<1 and z≥1,

    G ≤ 4 exp(−θz)/(1−θ).

**Lean** Witness.envelope proves this last inequality from the closed form using 1−exp(−2z)≥1/2 and (1−θ)z≤exp((1−θ)z). For z<1, use G≤1 by the triangle inequality. **Arb** [switch.py](switch.py) encloses π/2 between 1.57079632679489661923 and 1.57079632679489661924, compares the gamma and hyperbolic forms and checks the inequalities at seven widths. At r=10 the gain is about 4.73443×10⁻⁶. A 256-bit test could not resolve the exponentially small relative excess over 2z exp(−z) at r=100. The replay uses 768 bits. See [log](switch.log).

## Counterexamples and cosmological scope

* **Analytical C² example.** Choose S′(u)=30u²(1−u)² on [0,1], zero elsewhere. This integrates to one. Its value and first derivative vanish at both ends. At r=2πn for integers n≥1 the equal second derivatives cancel, the third derivative jumps by 720 between endpoints and the constant fourth derivative has zero Fourier integral. Four integrations by parts give G=720/r⁴. Arb compares four such frequencies.
* **Analytical smooth example.** Normalize exp(−1/[u(1−u)]) on (0,1), extended by zero, as S′. It is positive inside and infinitely differentiable everywhere. If G≤C exp(−cr) with c>0, reality extends the bound to both signs of frequency. Fourier inversion would then define S′ holomorphically on |Im u|<c by absolute convergence on every smaller strip. Vanishing on the negative real axis forces identical vanishing, contradicting normalization. Infinite differentiability alone does not suffice.
* **Physical limit.** A tanh conversion fraction in a fluid equation does not imply that the net scalar equilibrium F is a tanh. Dust decay, the plasma trace, expansion friction and backreaction alter both drive and propagation. In a prescribed background, even the substitution ψ=a^(3/2)y replaces m² by m²−3Ḣ/2−9H²/4 and multiplies the source by a^(3/2). Initial transients from a finite launch can dominate the Fourier remainder. The rate above is specific to a switch argument t/τ and a constant-frequency Green function. The width convention matters, including any factor two in that argument.

**Lean connection to radiation.** Witness.rescale applies the product rule twice given the derivatives of W=x^(−1/4) and the order ±1/4 Bessel equation for B. It verifies that x²(WB)″+(3x/2)(WB)′+x²WB=0. Existence and normalization of the Bessel functions, the Fourier identity and the analytic continuation argument are external mathematical steps. See [radiation audit](README.md) for the separate time and distance assumptions.
