# Two nearby cones rule out a comoving perfect-fluid realization

**Independent physical review.** The obstruction uses spatial conservation and fresh random signs. It survives overlapping cones and any homogeneous pressure history. A deterministic homogeneous root-mean-square (RMS) prescription has no such innovation and escapes this particular objection.

[Design](design.md) · [Nearby test](more.md) · [Exact checks](audit.py) · [Output](audit.log)

[LAW-0169](../../LAW-0169/count.md) used additive count noise, and [LAW-0170](../../LAW-0170/gravity.md) used a shared homogeneous drive in a sliding cone. Here use two worldlines, nested bang-to-observer cones, and a separate finite-wavelength response. No cosmological fit or shared evaluator is used. The input geometry and count law are shared with the main test.

## Energy and momentum have to agree

Use signature −+++, c=ℏ=1. Put a weak test component on a prescribed dust FLRW geometry. A separately conserved perfect fluid with dust velocity u obeys

    ρ̇ + (ρ+p) θ = 0,      (ρ+p) aμ + Dμ p = 0,

where θ is the expansion, aμ the four-acceleration and Dμ the spatial derivative in that frame. Geodesic irrotational dust gives Dμ p=0. On each connected synchronous slice p may vary in time but is common across space. With θ=3H, integrating the first equation gives

    D(t) = a³(t) [ρ_A(t)−ρ_B(t)] = constant.

This also works with a random common pressure or a distribution in time. It is a useful control for a shared pump. If the whole extra component is perturbatively small, its product with the induced change of expansion is second order. If the background component is large and clustered, θ varies spatially and this exact contrast law need not hold. Even then, with finite continuous positive θ, an isolated jump at one worldline would require a spatially common pressure impulse which also jumps the density at the second. A single atom crossing just one cone is inconsistent with that regular geodesic closure. The argument allows new carriers, energy flow, nongeodesic motion or singular geometry to change the premises.

## Conditional variance at a later reading

Let ρ at each site include β times the sum of independent equiprobable unit signs on a Poisson sprinkling of density M⁴ in its past cone, divided by the cone volume V. Any uniform offset cancels. β is nonzero. The single-site variance is β²M⁴/V. Along one worldline a later cone contains the earlier one. In a flat dust universe a∝t^(2/3), V∝t⁴. Doubling the proper age multiplies a³ by four and V by sixteen.

First take comoving separation d>2η₂, where η is conformal time from the bang. Then the two sites have disjoint pasts. Normalize D by its first standard deviation to obtain Y. For the entire first record ℱ₁ (even granting all previous marks),

    Y₂ = Y₁/4 + innovation,     Var(Y₂ | ℱ₁) = 15/16,
    Var(Y₂) = 1,     E[(Y₂−Y₁)²] = 3/2.

These are second moments of independent increments, with no Gaussian approximation. The comoving conservation law instead requires zero residual. Matching an equal-time variance precisely misses this distinction.

Now let d=η₂/4. At the same doubling of age, the last conformal interval η₂/8 lies strictly after the first reading. The caps it cuts off are disjoint from each other and independent of ℱ₁. With a=Aη² the cone volume element is proportional to v³(1−v)⁸dv, v=1−η/η₂. Therefore

    Var(D₂ | ℱ₁) / [2 a₂⁶ β² M⁴/V₂]
      ≥ ∫₀^(1/8) v³(1−v)⁸dv / ∫₀¹ v³(1−v)⁸dv
      = 3629108645/68719476736 ≈ .05281048.

The denominator is the variance for independent sites. The rest of the new volume cannot cancel noise on disjoint caps. The volume calculation is exact and also checked as a binomial tail. In the overlapping case this failure can be tested without waiting for disconnected patches to come into contact. A central receiver can compare both second records at η₂+d/2 with ideal null propagation. Actual measurement would require repeated pairs, synchronized dust ages, separation, survey selection, growth, other stresses and signal covariance. A local density inference from gravity would need both Ricci components, ρ=M²(Rᵤᵤ+R/2) in Einstein gravity after subtracting other sources. No detector sensitivity is implied.

## A conserved rival and a signed gravitational test

Supply a vacuum function S, plus a barotropic carrier of density e, pressure b e, b in (0,1]. Choose

    T = −S g + T_carrier,     ∇μ T_carrier^{μν} = ∇^ν S.

Only total stress is conserved. To reproduce the same homogeneous energy ρ and pressure p inferred from the selected mean, prescribe e=(ρ+p)/(1+b), S=(bρ−p)/(1+b). The carrier has nonnegative energy for ρ+p≥0. A dustlike positive mean gives positive S and e for either choice below. The fluctuation is now in S and the carrier responds. One cannot impose the same stochastic history independently on the total density. This is a constitutive model with an extra velocity, a sound speed, initial state, source split and exchange rule. It supplies no microscopic action. Finite marks require weak solutions or a physical smoothing prescription, and large fluctuations could violate positivity.

For a weak externally calibrated perturbation S₀ cos(kx) switched on at zero and held through T, take k≫H and a local inertial frame. The density and pressure perturbations have cosine amplitudes E and P. The momentum has sine amplitude J. For zero initial total perturbation and momentum,

    Ė=−kJ,   J̇=kP,   P=bE−(1+b)S₀,
    E=(1+b) S₀ [1−cos(√b kt)]/b.

The equations retain finite propagation speed √b. The imposed spatial phase must be prepared in advance. This is a transfer-function test, with no assertion that a random cone produces a coherent step. A positive S₀ initially lowers carrier energy by S₀. Its momentum then responds to the pressure gradient. The local limit neglects expansion and metric feedback, with a finite number of cycles, small perturbations compared with the carrier energy and weak gravitational fields.

| Sound speed | E/S₀ at kT=2π | P/S₀ | (E+3P)/S₀ |
|---|---:|---:|---:|
| 1 | 0 | −2 | −6 |
| 1/2 | 10 | 5/4 | 55/4 |

The final column gives the sign of 2M²δRᵤᵤ at a crest relative to zero source. Positive means increased Ricci focusing. Even identical means can yield opposite tidal-volume responses. Inferring this from a lensing or clock survey requires a full perturbed metric and source statistics. Neither time nor distance emerges from this test. Clocks, the spatial mode and the metric are supplied.

Run `bash replay.sh` from here. SymPy checks the cap integral, normalization, ODE residuals and controls. Z3 checks reduced conservation constraints, impulse and variance inequalities and the mean decomposition. The covariance argument, tensor equations and perturbative regime are analytic.
