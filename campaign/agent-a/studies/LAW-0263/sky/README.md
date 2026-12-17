# Can a conserved stress make counts identifiable on the sky?

**Even an angular detection would leave a fundamental metric viable.** A retarded Gaussian source and a particular metric response give a spatial test against a homogeneous rival. An ordinary metric carrying the same source duplicates every prediction. This independent challenge to [#564](https://github.com/prabhatg/no-time-physics/pull/564) uses the [parent background](../../LAW-0262/density/README.md), [design](design.md), [code](sky.py) and [log](sky.log). The response changes here. The parent's sharp-cone numbers do not transfer.

## Construct a stochastic geometry and its stress

Use the supplied flat FLRW metric g, conformal time η, a=1 today, Ωₘ=.315, ΩΛ=.685 and c=H₀=1. Define a centered Gaussian measure B with variance equal to background four-volume, as for the continuum approximation to independent marks. At event i take

    k_i(q) = 1[η_q < η_i] [(η_i−η_q)²−|x_i−x_q|²]₊⁵
    D_i = ∫ k_i dV_g,     ψ_i = A b(η_i) ∫ k_i dB / D_i
    g̃ = exp(2ψ) g.

Only the observer and the tagged shell at ηₑ are scored. Use a smooth switch b zero up to ηₑ/2 and one from ηₑ onwards to avoid a singular early response. The white measure has a smooth enough kernel for this use. On compact slices bounded away from the singular origin, the kernel has four bounded continuous derivatives in the event coordinates. Mean square increments through order three are O(distance²) by the fourth derivative bound. Higher Gaussian moments give continuous versions of those derivatives by Kolmogorov continuity. Differentiation under the integral in mean square and integration along coordinate lines then give a C³ version. Sharp top-hat cones would fail this argument.

This is a causal phenomenological rule on a prescribed background. A, the polynomial weighting and the switch are added assumptions. Since D²/∫k²dV scales as four-volume, the local rms scales as its inverse square root. For Poisson marks one must supply the mark normalization and density to convert A to a count amplitude. Using the perturbed volume to redraw the noise would be a different nonlinear model.

Specify the entire stress, including momentum and anisotropy, by the four-dimensional conformal Einstein identity (compare [Dąbrowski et al.](https://arxiv.org/abs/0806.2683)). All derivatives on the right use g.

    8πG T̃_ab = G_ab[g] − 2∇_a∇_b ψ + 2g_ab □ψ
                 + 2∇_a ψ ∇_b ψ + g_ab (∇ψ)².

The right side is G_ab[g̃], so ∇̃ᵃT̃_ab=0 exactly by the contracted Bianchi identity. If a variable vacuum component −(ρΛ+ρ*ψ)g̃_ab is assigned, the remaining stress must have divergence +ρ*∂_bψ for constant ρ*. The assignment is arbitrary. For vanishing first derivatives and mixed spatial Hessian ψ₁₂=1, the required 8πG T̃₁₂ is −2. A comoving ideal fluid alone fails. Z3 checks this pointwise stress condition and its shear witness. Conservation is analytical and built in by constructing a geometry first. This supplies no independent matter equation, proof of positive energy or derivation of a vacuum action. In particular the extra stress need not be realizable by the current particle model.

## A measurement with an explicit mask

Place supported comoving emitters on a tagged coordinate shell of radius L=η₀−ηₑ, with aₑ=1/3.33. All photons received at one observer event originate on the same conformal-time slice. Null covector components stay constant along the rays since the metric is conformal to Minkowski and their norm vanishes. A comoving clock measures frequency proportional to exp(−ψ)/a (compare [Visser](https://arxiv.org/abs/1502.02758)). The measured residual in ln(1+z) is ψ₀−ψₑ exactly, using common local atomic standards. Hold the standards independent of the fluctuating source. A fluctuating standard is another degeneracy. A common observer term and a possible dipole are projected away. This setup requires supplied shell tags and comoving supports. Selecting by observed redshift would change the statistic.

At shell separation d, the normalized covariance per A² is K=∫k_i k_j dV_g/Dₑ². In u=√a, dη=2du/√(Ωₘ+ΩΛu⁶), dV_g=u⁸ dη d³x. For slice radius R=ηₑ−η, the numerator's spatial integral is R²³ J(d/R) and the denominator before squaring uses R¹³ J₅, where Jₚ=2π Beta(3/2,p+1). The overlap J is zero at separation h≥2, J₁₀ at zero, and otherwise

    J(h) = π/(6h) ∫₀¹ r(1−r²)⁵ { [1−(r−h)²]₊⁶ − [1−(r+h)²]₊⁶ } dr.

Piecewise Gauss quadrature integrates the degree-23 radial polynomial exactly in exact arithmetic. The outer time integration is numerical. Doubling from 96 to 192 nodes changes the covariance entries by less than 10⁻⁸ of the point variance. The tests include positive definiteness and the coincident kernel.

Take 48 rays in twelve four-ray groups centered near cosθ=±.62 and six equally spaced longitudes. Let Q span the orthogonal complement to the monopole and three Cartesian direction columns. In units of .003 log-redshift choose an illustrative Gaussian instrument covariance Nᵢⱼ=δᵢⱼ(1+.1 cosθᵢ)²+.1 exp[−dᵢⱼ²/(.08 L²)]. Take a point rms .003 by setting A=3.32022×10⁻⁶. For amplitude ratio r relative to this choice, projected data u and covariance C(r),

    C(r) = Qᵀ [N + r² K/K₁₁] Q
    ln L = −(uᵀ C⁻¹u + ln det C + 44 ln(2π))/2.

A homogeneous process defined by replaying ψ along one reference comoving worldline has the same full unconditioned worldline law and vanishes under projection. A second rival adds independent fluctuations with the same projected signal trace. A third uses the identical Gaussian source on a fundamental background metric. The table gives expected log likelihood ratio under the injection (Gaussian relative entropy) and one synthetic draw, seed 263. All comparisons use fixed model parameters.

| Rival | Expected log ratio | Synthetic log ratio |
|---|---:|---:|
| Homogeneous | 4.991 | −2.747 |
| Independent equal power | 3.746 | .180 |
| Matched metric | 0 | 0 |

The injected model loses to the homogeneous one on the retained draw. The expected contrast does not guarantee selection. No measured data enter. A survey needs a selection function, tracer physics, lensing and peculiar velocities, realistic covariance and nuisance calibration. These numbers have no DESI or Euclid sensitivity interpretation.

Clock ratios are records, while η, a(η), the atomic reference and H₀ are supplied. Angular separations are records, while L and the radial shell use the reference geometry. A fundamental metric remains allowed. Run `bash replay.sh` with the parent requirements.
