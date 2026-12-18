# Can a difference-field meter pay for the signed stress?

**Independent physical challenge.** In a flat patch, driving the sum of two canonical fields continuously with fresh signs costs positive energy even when the two light fronts cancel at the difference port. With a fixed final energy budget, the covariance between canonical density and those same signs goes to zero as the driving spot shrinks. A top-hat witness attains the square-root power of the bound. Matching both pressure and density faces an even stronger restriction.

[Protocol](plan.md) · [Analytic checks](check.py) · [Intervals and solvers](check.log) · [Lean](Energy.lean) · [Axioms](Energy.log)

## Input and target

Use a flat inertial slab from 0 to L, in natural units. The free equations for φ,σ of masses 0,m have the same source g(f∗ξ)/√2. Here ξ is space-time white noise of unit covariance, Gaussian or an independently scattered symmetric mark process with finite third moments. The deterministic spatial filter f has support inside a ball of radius a≤L, is square integrable and may be signed. A normalized source has ∫f=1. There is no temporal smoothing. A spatially extended simultaneous kick is a preparation in a specified frame. A physical device would have to prepare the spot in advance or resolve the propagation delay. The homogeneous initial fields are fixed independently of the future signs.

Let S be the integral of ξ over the unsmeared past cone of (L,0). Its variance is V=πL⁴/3. Compare to the signed target λ=β M² S/V of LAW-0275 with reduced Planck mass M. Recovering its response to the same signs requires Cov(ρ,S)=β M². This is a necessary condition for that joint law. If only a marginal variance is measured or the driving records are hidden, this test alone cannot reject a rival. The covariance can be operationally defined using recorded launch signs and a gravitational reading with other stresses independently subtracted.

## Work from a source

At every spatial point, a time increment dT adds velocity variance g²∥f∥₂²dT/2 in each field. The mean kinetic energy increment is half the sum of these variances. The linear work against the previous velocity has zero mean by adaptedness. Between kicks the free evolution conserves mean energy density by spatial translation invariance of the ensemble. Equivalently, in Fourier space each forced oscillator exchanges kinetic and potential energy without changing their sum. Thus at the target,

    e = g² L ∥f∥₂²/2,
    q = (v₀²+vₘ²+m²σ̄²)/2,      e+q ≤ B = 3 M² H².

Here v₀,vₘ and σ̄ are final background velocities and massive field value. The comparison H is supplied. A normalized spatial spot obeys ∥f∥₂²≥3/(4πa³). With g fixed, pointlike white driving has infinite cost in this model. The bound grants the full energy budget to the free fields. The work reservoir must supply e on average and carry the balancing stress and momentum. An external drive contributes a source to the divergence of the scalar stress. No cancellation or extra gravitational response from the reservoir is assumed here.

## Canonical stress and the cone wall

The exact scalar density contains a term linear in fluctuations,

    δρ₁ = v₀ δφ̇ + vₘ δσ̇ + m²σ̄ δσ.

The quadratic terms are uncorrelated with S by sign symmetry. In linear pressure the last term changes sign. Gradients start at quadratic order because the background is homogeneous. Define D₀,Dₘ as the integrals over the past cone of the spatially filtered velocity Green functions, and G as the corresponding integral for the massive field itself. Then

    Cov(ρ,S) = (g/√2)(v₀D₀+vₘDₘ+m²σ̄ G).

The time derivative here acts on the propagator at fixed launch region. Differentiating the *joint* cone covariance would move the wall and change the answer.

For a launch shell of lookback time t, a massless response at delay r samples the spherical average at radius r with weight r. Shift the launch by distance d from the filter. The fraction on this sphere inside radius t is [t²−(r−d)²]/(4rd) in partial overlap, zero or one beyond it. Differentiate r times this fraction at r=t. One gets (1−t/d)/2 for d<2t and zero for d>2t. The boundary is continuous before differentiation. The d=0 singularity in the derivative is square integrable in three space dimensions. Integrating in t gives

    D₀ = ∫ f(x) W(|x|) d³x,       W(d)=L/2−L²/(4d)−3d/16.

Write ε=a/L, μ=mL, A=√(4πε³/3). Cauchy gives |D₀|≤∥f∥₂ L^(5/2) D with

    D² = (π/4)(ε−2ε²+11ε³/6−3ε⁴/4+9ε⁵/80).

For the massive Green function subtract the interior tail m² j(m√(t²−r²))/(8π) from the massless kernel, with j(z)=2J₁(z)/z. It is the average of cos(zX) over one coordinate X of a uniformly filled unit disk, by angular integration. Hence |j|≤1 and |j′|≤|z|/4 since E X²=1/4. The time derivative of the tail includes a surface delta. Its total absolute weight at delay t is bounded by m²[4πt²+πm²t⁴/3]/(8π), using the sphere area and the interior derivative bound m²t/4. For the field itself the total weight is at most t+m²t³/6. Integrate over t and use ∥f∥₁≤A L^(3/2). With the same divisor ∥f∥₂ L^(5/2), this bounds |Dₘ| and |mG| by

    F = D+A(μ²/6+μ⁴/120),       J = A μ(1/2+μ²/24).

Cauchy in the three final state coordinates and 4eq≤B² now give

    |Cov(ρ,S)|/M² ≤ P √(D²+F²+J²),       P = 3(HL)²/√2.

If the response must have δp=−δρ in covariance as for vacuum stress, the average of density minus pressure divided by two isolates the potential. The necessary bound then tightens to **P J**. Even granting a device that isolates just the potential projection on the difference field (φ−σ)/√2, its gain m²|σ̄|/√2 is ≤m√q. Only the tail survives in that response, so its bound is P A μ³/48. The difference component alone is not the full canonical potential.

## Witness and limits

A uniform ball and equal budget split e=q=B/2, with q entirely in v₀, yield |Cov(ρ,S)|/M² = P A |1/2−3/(8ε)−9ε/64|. A reversal of v₀ flips the sign. This witness gives a kinetic pressure with the same sign as density. It verifies sharpness of the power in the density bound only.

| μ=1 | Full density ceiling divided by (HL)² | Witness divided by (HL)² | Difference component ceiling divided by (HL)² |
|---|---:|---:|---:|
| ε=.1 | .78094 | .44814 | .002861 |
| ε=.01 | .26377 | .16065 | .00009046 |
| ε=.0001 | .026585 | .016279 | 9.046×10⁻⁸ |
| ε=.000001 | .002659 | .001628 | 9.046×10⁻¹¹ |

At ε=10⁻⁶, μ=1, the pressure-matched ceiling is 2.352×10⁻⁹ (HL)². A pure meter can instead increase its gain as g decreases. This evades an energy test on a passive reading, but gives no corresponding increase in the gravitational source. Colored or state-dependent pumping, nonminimal metric couplings, spatially varying coherent backgrounds and a correlated reservoir need separate bounds. HL=.01 is a local comparison. HL=1 is a normalization stress only. Curved expanding cones and backreaction are required for a cosmological exclusion. The experiment supplies duration L, spatial radius a, a frame and a metric. Neither scale is derived from the marks.

Run bash replay.sh from this directory with the parent environment. Lean checks the increment, budget product and three-term projection identities. SymPy checks the shell integration and witness, Arb evaluates the stated bounds, and Z3 tests resource signs and the passive-gain loophole. The Green function and stochastic continuum steps are analytic.
