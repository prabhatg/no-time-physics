# The generator and its limits

[Protocol](plan.md) · [Dynamics extension](dynamics.md) · [Positive-spectrum check](tests.py) · [Scores](tests.log) · [Power routing](copy.md)

## One interaction for all the incident carriers

**Physical input.** In null coordinates with transverse Euclidean plane take the leading small-deflection logarithmic eikonal of [LAW-0225](../LAW-0225/pulse.md). See [Adamo, Cristofoli and Tourkine, Eq. 3.4](https://arxiv.org/pdf/2112.09113) for the two-body shockwave normalization. The extension to arbitrarily many coherent carriers, straight paths and a common matching surface is our model assumption. Take c=ℏ=1. The dimensionless kick is 4gG times the product of opposing null momenta times a log. All phases use radians. g multiplies the independently supplied G.

**Analytical.** For each crossing pair of null sheets use two real constraint fields u,v on the transverse plane. In units where the reference radius is L, use the stationary functional

    I = ∫ [∇u·∇v/(2π) + ρ₊ v + ρ₋ u] d²x  + boundary term.

Variation gives Δu=2πρ₊ and Δv=2πρ₋. Fix the inverse Laplacian by the Green function log(|x−y|/L), with no added harmonic tidal fields. Equivalently work in a large disk of radius B and subtract the boundary monopole contribution. In the infinite limit add −Q₊Q₋ log(B/L) to the displayed bulk functional, canceling the boundary term from integration by parts. Here Q± are total incident null momenta. The stationary result is ∫ρ₋u=∫ρ₊v. Take one sheet to have a normalized uniform disk form factor d. The kernel becomes ℓ(r)=log(r/L) outside d and log(d/L)−1/2+r²/(2d²) inside. Swapping the two sheets gives the same kernel. Away from overlap the point and disk answers coincide. The scattering operator is

    S = exp(−iV),   V=4gG Σᵢⱼ eᵢ pⱼ ℓ(|Xᵢ−Yⱼ|).

Both the power carriers and the visible meter are in this sum. There is no exception for a neutral particle, reversible control or power later returned. The phase is diagonal in position and longitudinal momentum. Kicks −∇V on the two ends of each term are equal and opposite. Longitudinal momenta commute with S, their conjugate coordinates get the corresponding derivative of the phase, and charges commute as spectator labels. The eikonal itself supplies no charge or rest-mass spectrum. The two fields are constraints. Their mixed gradient is indefinite as a dynamical energy. Promoting both to independently propagating oscillators would require a different stability argument.

[Finite-difference control](tests.log) solves a Dirichlet sine mode of −Δ and checks reciprocity against an independent right side on each grid. The maximum error falls from .003219 to .0000502 as intervals increase from 16 to 128. This checks the sign and normalization of the inverse operator on a test box. It does not simulate colliding Einstein waves.

## Removing the prescribed switch

**Analytical construction.** Let zᵢ run right and zⱼ left with unit coordinate speed. Set H₀=Σᵢ kᵢ−Σⱼ kⱼ, k=−i∂z. First freeze each pair phase Vᵢⱼ at its carrier label. For a smooth increasing step F from zero to one and f=F′, take

    W=exp[−i Σ F(zᵢ−zⱼ)Vᵢⱼ],
    H=W H₀ W† = H₀ + 2 Σ f(zᵢ−zⱼ)Vᵢⱼ.

The interaction integrates to one phase per complete encounter for any initial offsets since d(zᵢ−zⱼ)/dt=2. The kinetic changes in the two signed energies are each −f Vᵢⱼ, exactly balanced by the interaction. Thus the switching work of an externally imposed f(t) disappears in this first-order model. [Numerical characteristic quadrature](tests.log) changes the launch offsets and tests a reversal of the generator. Merely reversing velocities at fixed scalar potential need not reverse the sign of the interaction. A delta crossing is local in the longitudinal coordinate. Finite width smears that locality. An elliptic constraint on each transverse plane does not establish relativistic causality. The linear generator on the unrestricted line is unbounded below. The [negative-energy witness](solve.log) excludes a claim of pointwise positive bare energy.

**Positive extension for finite spectra.** Restrict the incoming free space to kᵢ>0, kⱼ<0. Let Π select a compact range in these positive energies and a bounded transverse aperture containing the tests. All functions of the transverse coordinates commute with H₀. For a momentum-dependent Vᵢⱼ write Dᵢⱼ=√(eᵢpⱼ) on Π, extended by zero, with eᵢ=kᵢ and pⱼ=−kⱼ. Use a bounded self-adjoint dressing generator

    A = 4gG Σ ℓᵢⱼ Dᵢⱼ Π F(zᵢ−zⱼ) Π Dᵢⱼ,
    W=exp(−iA),    H=W H₀ W†.

Bound the log outside the working aperture if necessary. H is positive by unitary equivalence on W Dom(H₀). Along free propagation, each bounded F converges strongly to zero in the past and one in the future by translation and dominated convergence. The projections commute with the translation. Thus W in the free interaction picture converges to I and exp(−iΠVΠ), respectively, by the bounded exponential series. In the convention Ω±=lim exp(iHt)exp(−iH₀t) at t→±∞ we get Ω₋=W, Ω₊=W exp(iΠVΠ), so Ω₊†Ω₋=S on the allowed band. No measurement time is selected. This is an explicit positive autonomous realization of the scattering rule. The check in the script verifies only a two-state noncommuting conjugation.

**What failed.** Spectral projection makes the positive generator longitudinally nonlocal. A fixed envelope made the simpler chiral model local in the sharp longitudinal limit but did not ensure positivity. Both descriptions supply an external evolution coordinate, free velocities, ordered asymptotic regions and a boundary convention. Neither derives the generator from unmarked order. Both freeze transverse motion during passage. If one adds K⊥=Σ k⊥²/(2p) to H₀, the outgoing dressing no longer commutes with free motion. The preceding scattering proof then fails. The leading transverse recoil changes K⊥ even though longitudinal energy is unchanged. Exact mass-shell energy closure needs subleading longitudinal recoil and the stress of the routing hardware. This is a specific obstruction to a single local, positive, fully dynamical apparatus.

## Duration and support cost

With compact spectral half-width h p̄ and finite second position moment, the momentum amplitude extended by zero has Dirichlet boundary values. Remove the mean position by a linear phase. The first Dirichlet eigenvalue on the interval implies σz≥π/(2h p̄), attained by a cosine. Spectator variables can be integrated out in this inequality. For p̄=p/N and T=100N/p, σz/T≥π/(200h). Even h=.01 misses the proposed width and h=0 is an ideal limit. Integrated scattering with arbitrarily long incoming tails remains mathematically meaningful. The old overlap window is not realized by this trial. The spatial and timing costs in [the scan](copy.csv) are lower bounds, not a verified paraxial operating point.
