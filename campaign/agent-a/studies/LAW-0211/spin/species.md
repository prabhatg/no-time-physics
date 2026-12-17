# Which particles constrain the proposed ultraviolet charge?

[Agent B #457](https://github.com/prabhatg/no-time-physics/pull/457) · [Follow-up plan](species-plan.md) · [Lean](Species.lean) · [Interval results](species.log) · [Spin and cutoff analysis](README.md)

**Decision.** Agent B correctly identifies the 49.525 ppm margin as specific to a spinless kinetic operator with an unmodified density vertex. The 29.74% margin for the projected two-Dirac density interaction is confirmed. Including transverse exchange reverses the decision in our instantaneous reduction. The strongest obstruction comes from charged scalars if these same pointlike currents are continued to all momenta by that rule. Their density already makes the model unbounded at every positive coupling. This comparison does not establish a bound for the full gauge theory.

## What the one-body constants mean

Set G=αW=1.273176487707 at the supplied calibration. Compare a fixed unit external charge with the two independently moving equal masses of the [pair calculation](README.md). For a compact spectrum the coordinate potential is −G/r plus a bounded function because 0≤1−exp(−ur)≤ur and ∫u dμ is finite. Projection by an orthogonal projector preserves boundedness of this correction. The one-center form thresholds are thus pertinent to the singular part. In the table η denotes the direct-control coefficient with G=α/η for unit charges.

| Operator or comparison | Critical G | Ratio | η floor |
|---|---:|---:|---:|
| Two spinless kinetic energies and unit density | 4/π | .99995048 | .00573133 |
| Static one-electron Brown–Ravenhall | 2/(π/2+2/π)=.90603670 | 1.40521514 | .00805415 |
| Equal-mass projected Dirac pair, density only | 4/(π/2+2/π)=1.8120734 | .70260757 | .00402707 |
| Same pair plus transverse exchange | .74780210 | 1.70255804 | .00975840 |
| One-center distinguished Dirac benchmark | 1 | 1.27317649 | .00729735 |
| Twice a one-center Dirac operator with half attraction on each copy, diagnostic only | 2 | .63658824 | .00364868 |

The first four rows ask for a lower form bound. The final two compare to the distinguished point-Coulomb extension regime. They do **not** ask for a lower bound on the entire Dirac spectrum, which has a negative continuum already in the free case. [Tix, p. 2, including Evans, Perry and Siedentop](https://arxiv.org/pdf/hep-ph/9702259#page=2) gives the sharp projected one-electron threshold including equality. The pair coefficient above follows independently from the angular singlet integral in this study. [Esteban, Lewin and Séré, Theorems 1.1 and 1.11](https://arxiv.org/pdf/1702.04976) treat the single-particle distinguished extension and critical endpoint. The unit threshold concerns the point singularity. It does not imply nonexistence of other self-adjoint extensions at stronger charges.

Agent B's 36.34% comparison uses G/2 inside that one-body criterion. It applies to the last surrogate. A physical point nucleus of infinite mass has no such halving. For finite masses neither a projection onto the free positive-energy pair nor including the negative-frequency sector gives two decoupled half-charge one-body problems. In particular, with momenta ±p the free two-body Dirac eigenvalues contain E_p−E_p=0 on mixed branches as well as ±2E_p. The single-body gap argument cannot be applied directly. A distinguished extension and isolated pole for that interacting full pair remain open.

## Charged scalar test

**Analytical argument with certified inequalities.** Use distinguishable oppositely charged fields with equal mass m and scalar Lagrangian |(∂−ieP)φ|²−m²|φ|² in (+−−−) convention, reversing e for the second field. The action contains the seagull e²P²|φ|². The one exchanged photon considered here couples to the linear current. As for the spin test, restrict to two positive frequencies, keep the equal-time transverse projection and evaluate the reduced tree kernel. In the same momentum normalization the matrix element is

    j⁰=(E_p+E_q)/(2√(E_p E_q)),    j=(p⃗+q⃗)/(2√(E_p E_q)).

It obeys the free Ward identity before projection. The second particle has opposite spatial current. With Q=p²+q²−2pq c, c the angular cosine, the contraction is

    F_s=(E_p+E_q)²/(4 E_p E_q) + p²q²(1−c²)/(E_p E_q Q).

The second term is the transverse exchange, including its angular projector. A scalar current on both legs differs from the unit density when energies differ. This difference is decisive for the ultraviolet test even when the two prescriptions agree for equal-energy density measurements.

Take the same radial p⁻² window from K to K exp L. The exact ratio of attraction to 2⟨p⟩ is

    α/(2π L) ∫dp dq ∫₋₁¹ dc D_P(Q) F_s.

The powers of momenta from radial measures cancel the two wavefunction factors. If D_P≥w/(Q+U), then E_p E_q≤(1+m²/K²)pq and Q+U≤(1+U/(4K²))(p+q)². Discarding transverse attraction gives a ratio at least

    α w L / [4π (1+m²/K²) (1+U/(4K²))].

For any positive αw choose fixed L large enough and then send K to infinity. Kinetic energy is bounded above by 2⟨p⟩ with rest masses removed, while ⟨p⟩≥K. There is no lower bound. The photon residue alone gives w=1 and U=0. The argument persists for every fixed taper 1/(1+ζ(E_p−E_q)²/Q), since this costs at most a factor 1+ζ. The sharp trigger is an arbitrarily broad ratio of momenta. It is not a small perturbation of the spinless angular constant.

| Certified comparison, K=100 tower units, m²≤8 | L | Lower bound on ratio |
|---|---:|---:|
| Main spectrum, w=W and U=33 | 12 | 1.21382 |
| Direct η=.01 with fixed normalized X, w=100 and U=33 | 24 | 1.39142 |
| Photon residue alone | 1800 | 1.04443 |

For the direct control use X≤1/(CQ), hence D≥100/(Q+99/C), with 99/C<33. This is a fixed-shape comparison, without a new charged-mass fit. The mass range includes the old charged scalar degeneracies, permitting an opposite-charge pair in distinct flavors. Nothing here establishes an instability with relative momenta bounded by M_P. The [finite-window Dirac result](cut.md) applies only to the spinor model.

## A physical ambiguity exposed by the test

Multiply F_s by b=4E_p E_q/(E_p+E_q)². This preserves every elastic Born amplitude. The scalar density becomes one and the transverse term is now bounded by pq(1−c²)/Q≤(1+c)/2. The [same angular comparison](README.md) then gives a sufficient ultraviolet ratio ≤παW(3/2+2/π²)/4, below one in the direct 1% control. In the main model also use the ζ=16 taper. The bound bF_s≤2 and the integrated taper from the spin analysis give ultraviolet ratio ≤.575159. Replacing the massive energy difference by its limiting value costs a bounded form as in the spin proof.

These changes of the kernel are off-shell prescriptions with no claimed local derivation. They show why the controlling species in the stated instantaneous prescription need not control another reduction. The next discriminator is a matched higher-order on-shell amplitude including the scalar seagull, relative-time propagation, crossed terms and pair creation. The calculation uses prescribed metric, clock evolution and momentum scales. A metric rival remains possible. [Species.lean](Species.lean) proves Scalar.current, annulus and angular. [Z3 and Arb](species.py) certify algebraic signs and constants. None of these substeps formalizes full scalar electrodynamics.
