# How early must a perturbative description fail?

[First design](plan.md) · [Additional channel](scalar-plan.md) · [Parent action](../../LAW-0230/gravity.md) · [Photon results](unit.log) · [Longitudinal results](scalar.log)

The inherited normalization fails even in ordinary matter scattering. At the weakened normalization one nonlinear channel gives a high-energy perturbative ceiling of about **425 μ** in the decoupling approximation. A lower cutoff is possible. The fitted linear poles alone cannot give the exact cutoff.

## Two independent Maxwell fields

Take the parent's example with separate free Maxwell fields A and B and no direct interaction. Work around the flat vacuum in 3+1 dimensions, signature −+++, c=ℏ=μ=1. Write M²=1/(8πG), r=1−2p, s and t=s/r the squared masses and Aₒ=t/(t−s), Bₑ=s/(t−s) the residues. With metric perturbations normalized as 2h/M_site, the linear coupling of a canonically normalized eigenmode to one field has magnitude √residue/M. Opposite placements reverse the odd coupling on one end. Traces vanish classically. Both fields can occupy one leaf without sharing any other interaction.

**Pole widths.** At rest, sum the Maxwell pair stress over the two transverse polarizations of each photon. Its time components and spatial trace vanish and the summed squared spin-two projection is 2m⁴, checked in [unit.py](unit.py). Divide by five initial polarizations and use two-body phase space 1/(16πm) with the identical-particle factor 1/2. Each open Maxwell species contributes at leading order

    Γ/m = residue m²/(80π M²) = residue m² G/10.

This agrees with the [usual spin-two partial widths](https://doi.org/10.1140/epjc/s10052-020-8153-x). Aₒs=Bₑt makes these ratios equal. One species already gives **258.804** at G=3.39927. Such a result invalidates the narrow-pole expansion. It is no prediction of the true width. At G=10⁻¹² the contribution is 7.61×10⁻¹¹, below 9×10⁻⁹ of the mass spacing in width. Extra species, mixing and other decays require additional checks.

**A direct unitarity test.** Prepare opposite photon helicities from A and convert into opposite helicities from B. No crossed tree diagrams connect distinct Maxwell sectors. With x=E² at center of mass energy E, each pair supplies a stress of magnitude x in its helicity-two projection. Rotation gives d²₂₂=(1+cos θ)²/4. The amplitude has coefficient x² times the timelike propagator divided by M². In the expansion 16π Σ(2J+1) a_J d^J, ordering each pair by the positive helicity fixes a direction with full solid angle, without double counting. Equivalently the two final helicity orderings cancel the factor 1/2 for identical particles. Up to an overall sign,

    a₂ = G x [1 ± Aₒ x/(x−s) + Bₑ x/(x−t)]/10.

For different channels |2a₂|≤1 follows directly from unitarity of S=1+2ia. This is a necessary test for a weak Born expansion with the usual asymptotic wave assumptions. It has no forward pole at this order. Higher orders in massless gravity require an infrared prescription. A large Born term requires substantial corrections.

| G | Placement | First E with absolute a₂=1/2 | a₂ at E=2.5 |
|---|---|---:|---:|
| 3.39927 | Same | .682394 | −213.899 |
| 3.39927 | Opposite | 1.102008 | 7.56875 |
| 10⁻¹² | Same | √s−2.764×10⁻¹⁰ | −6.29×10⁻¹¹ |
| 10⁻¹² | Opposite | √s−2.764×10⁻¹⁰ | 2.23×10⁻¹² |

The weak case needs narrow resonance resummation. Its same-site high-energy crossing at 208018 is beyond the more restrictive helicity test below. Opposite-site cancellation leaves st/[(x−s)(x−t)] inside the brackets. Z3 excludes earlier crossings using the rational root brackets, excludes a high-energy return below the bound for the weak same-site case, and excludes any violation for the weak opposite case at E≥4. All six exclusions use exact rational inputs. E is a collision energy. A classical oscillation frequency alone does not set the collision energy of a macroscopic apparatus.

## A surviving nonlinear amplitude

Use the [metric tree class](https://arxiv.org/abs/1709.05128) with matter coupled separately, and the [dual link method](https://arxiv.org/abs/1503.02700). The chosen potential belongs to the classical tree construction designed to remove the extra Boulware–Deser mode. Classical constraints, positivity of the linear kinetic terms, and control of scattering are distinct tests. No general stability or quantum ghost-freedom conclusion follows here.

Take M_l=M√p on each leaf, M_c=M√r at the hub. Send M_l,M_c to infinity and s to zero with β=M_l/M_c and Λ³=s M_l fixed. Work on the nonsingular branch near the identity. For each link the map from leaf to center is Y=x−∂π/Λ³ with Jacobian J. Its inverse is x=y+∂ρ/Λ³ with J⁻¹=1+Σ, Σ=∂∂ρ/Λ³ in mixed indices. At linear order ρ=π. The terms purely in the link Hessian are total derivatives since the elementary symmetric Hessian polynomials are antisymmetrized. Vector modes occur at least quadratically in the interacting decoupling limit, and give no tree exchange with only scalar and tensor external lines. Indeed the pure single-vector variation of each flat link is a boundary term and mixed vector–tensor terms are suppressed by the mass. Einstein self-interactions vanish at fixed energy in this limit.

One leaf tensor variation of the potential yields h_l·X₁(∂∂π), X₁(U)=tr(U)1−U. Only this mixing remains on that end because the square root at zero tensor is J itself. On the other end δ tr S=tr(J h_c(Y))/M_c. Changing integration variable to y multiplies J by det(J⁻¹). The determinant term subtracts the identity. The full surviving hub mixing per link is

    −β Λ³ h_c · [adj(1+Σ)−1]
    = −β Λ³ h_c · [X₁(Σ)+X₂(Σ)+X₃(Σ)],

where X₂=e₂(Σ)1−Σ X₁ and X₃=adj Σ. Tensor products denote index contraction. This derivation keeps the hub dynamical. Sending β to zero would remove the channel.

The kinetic term is −h·G_lin(h), with G_lin the linearized Einstein tensor. For P=∂∂ρ, G_lin(ηρ)=X₁(P) and G_lin(∂ρ∂ρ)=−X₂(P). Thus shift each leaf by ηπ/2 and the hub by −β Σ_links (ηρ−∂ρ∂ρ/Λ³)/2. This completes the square through the quadratic Hessian coupling. The remaining scalar terms can interact among themselves but there is no remaining tensor vertex with fewer than three scalars. No scalar exchange cancels the one-tensor contact at this order. The quadratic scalar terms are

    3/4 [Σ_i ρ_i □ρ_i + β² (Σ_i ρ_i) □(Σ_i ρ_i)].

The canonical even scalar is φ=N(ρ_L+ρ_R)/√2, N²=3(1+2β²)/2. Its three-scalar coupling to the shifted hub tensor is −β h_c·adj(∂∂φ)/(√2 N³ Λ⁶). The outgoing helicity-two hub state is a normalized superposition of the tensor mass modes at high energy. Unitarity applies to a normalized superposition too.

For two even scalars into one even scalar and one hub tensor, take the scattering plane xz. The coefficient of the product of all three wave labels in the adjugate is solely the yy component E⁶ sin²θ/16. That coefficient already includes permutations. A unit circular tensor has |ε_yy|=1/2. Divide by √2 for the identical incoming scalar pair, then by √(3/8) to convert sin²θ to d²₀₂ and by 80π to project. Either outgoing helicity alone gives

    |a₂| = β (E/Λ)⁶ / [64 · 80π N³ √(3/8)].

[scalar.py](scalar.py) checks the adjugate, kinetic shifts, plane-wave coefficient and angular norm symbolically. The dynamical limit, external-state identification and normalization are analytical arguments. The threshold from |a₂|=1/2 is 6.80 Λ. For weakened gravity Λ=62.534, so the ceiling is 425.304, about 116 times the larger pole mass. The inherited formal value 3.468 is below that mass and violates the high-energy premise. Use the independent photon failure there.

This test treats the specified two-derivative action and potential at tree level. Other amplitudes, loop corrections, new operators or modes, curved backgrounds and screening can change the usable range. Passing these selected channels at weak G gives no lower bound on the full cutoff. The local and remote placements retain the dimensionless linear contrast under this change in G, while the absolute linear transfer shrinks with G and its passive return with G². This cost is essential for an actual measurement. Both duration and length here enter through background asymptotic kinematics.
