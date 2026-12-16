# Can the split transfer predict cosmological slip?

[Design](plan.md) · [Calculation](slip.py) · [Numbers](slip.log) · [Parent](../../LAW-0231/sky/README.md) · [Agent B's implementation](https://github.com/prabhatg/no-time-physics/blob/0005f5161/campaign/agent-b/drafts/review-2026-12-14/pr497/speeds.py)

## A normalization correction

For a visible observer with lensing L and slow response D, a pure trace term bₛ leaves L unchanged and adds 2χ to D per unit of dust where χ=bₛ/a₀ and a₀=1/q. Use the same scalar charge for both species, fixed sources and q=physical wavenumber squared in the parent's mass units. Agent B's printed numbers reproduce. Its code uses χ=.1×4/(q+4), so **bₛ=.1[1/q−1/(q+4)]**. This is a filtered massless response with a negative massive residue. A separately positive diagonal massive scalar with residue .1 and squared mass 4 gives χ=.1q/(q+4). It preserves the long-distance massless coupling. At q=.01,1,10 the two predictions for 4Σ−3μ_dyn=1−6χ are respectively (.40150,.52000,.82857) and (.99850,.88000,.57143). The sign of the scale trend tests the normalization. Treating a negative diagonal residue as an independent positive scalar would be inconsistent. A signed cross residue alone has no such implication. The shape correction is exact by partial fractions. The scalar is a rival, outside the original tree.

## Fixed-source projection

In the linear static flat dust limit write the visible time and spatial potentials as Ψ and Φ in the convention −(1+2Ψ) and (1−2Φ). Remove the common Einstein Poisson factor from Ψ and (Ψ+Φ)/2 to obtain D and L. With q>0 define

    u = 1 + [tq/(q+s)+sq/(q+t)]/(t−s)
    v = st/[(q+s)(q+t)]
    d = (4u−1)/3 + 2χ,      e = (4v−1)/3 + 2χ
    Σ = (uV+vH)/(V+H),       μ_dyn = (dV+eH)/(V+H)
    η = Φ/Ψ = 2Σ/μ_dyn − 1.

V and H denote density perturbations at the visible and hidden sites. Denominators must be nonzero. For linear, aligned deterministic Fourier modes with a velocity tracer of the visible contrast δ_V take θ_V=−∇·v_V/(aHubble)=f_V δ_V. With the standard positive sign for the lensing numerator, the ideal deprojected [E_G lens and velocity statistic](https://arxiv.org/abs/2007.12607) is

    E_G = Ω_m0 [F u δ_V+(1−F)v δ_H]/(f_V δ_V)

if the Poisson normalization uses a common dust background and F is the visible fraction. For survey ratios one must use cross spectra with the selected tracer and match projection kernels and bias. The scalar has no direct light response. At fixed velocities and densities E_G cannot see that scalar. Both E_G and the inferred slip can change once growth is fitted.

For locked contrasts δ_H=δ_V, F=1/6.4, Ω_m0=.30 and f_V=.8, one has E_G=.375Σ. These are supplied, distinct from the [homogeneous calculation](../evolve.py).

| q | Σ | μ_dyn bare | η bare | η positive scalar | E_G |
|---|---:|---:|---:|---:|---:|
| .01 | 1.01219 | 1.01625 | .99201 | .99103 | .37957 |
| 1 | 2.13840 | 2.51786 | .69858 | .67202 | .80190 |
| 10 | 8.11525 | 10.48699 | .54768 | .52688 | 3.04322 |

In a **different** ensemble, V and H are uncorrelated with rms ratio h=5.4. The squared lens coherence with visible density is u²/(u²+h²v²), retaining .038994, .788364 and .998773 under either scalar shape. The corresponding dynamical coherence d²/(d²+h²e²) changes from .87447 to .86444 for the positive scalar at q=1. Perfect deterministic alignment would instead give unity in both channels. Coherence is conditional on the source covariance.

## Growth counterexample

Two initially equal dust contrasts need not remain equal. To exhibit the failure, impose a common Einstein–de Sitter background with Ω_m0=1, ignore feedback on that background, use the static kernels instantaneously and evolve the two contrast components with derivatives in log a,

    δ″+δ′/2 = (3/2) [[F d,(1−F)e],[F e,(1−F)d]] δ,    q=q_initial/a².

On equal contrasts the difference of right-hand sides is proportional to (1−2F)(d−e). Different populations and nonzero q break equality even with universal scalar coupling. Starting at a=1 with both contrasts and their derivatives equal to the same infinitesimal amplitude, at a=2 the hidden-to-visible contrast ratio is 1.01034 for q_initial=.01 and 2.04975 for 1 in the bare model. At q_initial=1, E_G changes from 1.41562 to 1.40355 on adding the positive scalar. The final column of [the log](slip.log) transports initially independent unit-variance contrasts, each with initial derivative equal to itself. Coherence then changes too. The q→0 bare locked control recovers f_V=E_G=1. Two maximum step sizes agree to 1e−10. This is a numerical counterexample to a locked-source extrapolation. The imposed common expansion, Euler law, Poisson closure, lack of screening and absent extra initial modes prevent any claim of a full cosmological prediction. A true calculation needs stable perturbations of all three metrics on the same solved background.

## Observational limits

* [Planck VI](https://arxiv.org/abs/1807.06209) infers cold and baryon densities about .120 and .0224 under base ΛCDM. Their ratio motivates the illustrative 5.4. No population or production mechanism is derived. The [parent third-to-second TT peak ratio](../../LAW-0231/sky/README.md#observational-boundaries) 2518/2586≈.97370 requires photon and baryon perturbations, neutrinos, recombination and projection. This dust test predicts none of those.
* Additional finite massive Yukawa terms leave v_c² proportional to 1/r asymptotically outside compact sources, including the positive scalar alternative. The filtered massless shape changes the normalization. Neither yields flat outer speeds without additional extended matter or dynamics. No [SPARC](https://arxiv.org/abs/1606.09251) fit or screened short-range force sign follows.
* An isotropic kernel acting on a single spherical plasma source cannot displace a lens centroid. A genuinely displaced hidden population can contribute when v is appreciable, as can ordinary collisionless dark matter. The scalar changes the mass dynamics but does not directly bend light. There is no simulation of the [Bullet Cluster offset](https://arxiv.org/abs/astro-ph/0608407).

All duration and length scales here are background inputs, including redshift evolution and Fourier scale. A fundamental metric with identical records remains allowed.
