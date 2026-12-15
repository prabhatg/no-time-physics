# What happens when the current creates charged pairs?

**Certified obstruction and finite comparison.** There are three distinct questions. Can the original current be kept exactly? Does the linear Hamiltonian have a stable vacuum when arbitrarily many charged pairs are allowed? Does a specified two-body backward contribution remove the excess? Under the stated assumptions all three answers are negative. A stable nonlinear action with unrestricted charged matter has yet to be solved.

[Design](plan.md) · [Stability](stability.py) · [Lean](Stability.lean) · [Interval kernels](model.cpp) · [Independent pole checker](check.py) · [Energy bounds](cert.csv) · [Scores](scores.csv)

## Unrestricted charged occupation

**Proved algebra and certified coefficients, conditional on the following variational reduction.** The [crossed face vertex](../vertex/crossing.md) has pair matrix elements J⁻ and ρ⁻. In a complex boson extension the current contains the usual scattering matrices on particles and their charge conjugates plus J⁻ b†d† and its adjoint. The charge density includes the corresponding ρ⁻ terms. Couple to the same transverse modes by g_q times creation and annihilation, keep instantaneous Gauss energy and linear mass counterterms. Here the one-dimensional matter line samples the field at a transverse point. The vertex is continued off the axis with this wire prescription. The full face action need not reduce to this interaction.

For each N put N particles at p=1 and N antiparticles at −1. This is a neutral zero axial momentum state. For the axial zero component the density has zero mean, the resonant pair density vanishes and the current is 2Nv, v=w′(1)>.71. For any fixed finite cube the expectation of the Coulomb energy is at most affine in N. Indeed the only density action on two occupied modes is the diagonal total charge or the vanishing opposite-momentum pair term. All remaining density terms acting on this vector involve at most one occupied mode and have squared norm O(N+1). A finite linear combination keeps that bound by Cauchy. Normal ordering changes only lower-degree contractions. This argument also works with the original number density.

Displace just the transverse oscillator q=(0,1,0) in index units by the real amplitude −2Nvg_q/Ω_q. The energy change is −4N²v²g_q²/Ω_q. The coefficient exceeds .000002 in every tested massless cube and strength. Opposite transverse momenta may equivalently be combined into the bright oscillator. The vacuum-sector infimum is therefore **minus infinity**. Adding a fixed spectator does not remove the negative quadratic term. Lean verifies the square identity and the arbitrary-target bound after choosing common directed energy ticks. The finite linear operator with its original photon space has no vacuum-subtracted gap after this unrestricted bosonic extension. No finite readjustment of the one-charge constant suffices. Quadratic gauge contacts, compact transport, matter repulsion or finite local occupancy change the argument. This is no exclusion of the full gauged action.

For a same-species pair, [Arb](stability.log) also checks nonzero bare radiative matrix elements at relative momentum one at P=0,2,4 with a lower free photon channel. This concerns an odd relative channel. It neither proves a decay width nor excludes a finite interacting eigenvalue. In the calculation below two conserved species tags instead protect against annihilation of the entire observed pair.

## A controlled two-body comparison

**Certified for the specified quadratic projection.** To isolate the backward process keep the transverse mode sum, lattice spacing, coupling and static kernel. Use opposite charged species A and B. Retain the vacuum-to-two-pair matrix element connecting an AB pair to its conjugate with momentum reversed. This is the anomalous block of a bosonic pair Hamiltonian. It includes creation and annihilation of both species with both time orderings. The forward block uses symmetrized second-order exchange and independent charged dressing in a one-photon compression. This is a separate truncation from the unrestricted photon bounds. There is no claim that discarding higher connected kernels, seagulls, vacuum loops or the composite commutator correction is a controlled approximation to the full theory.

For a transfer i−l=j let s=P−i, t=P−l. Write

    F_j(d)=Σ_{q axial j} g_q²/(Ω_q+d),     A_j=e²/V Σ' 1/D_q .

Use e²=1/8 times the reported strength g. Use the shortest signed j and opposite transfer on the second leg. Average products for both Nyquist choices. Denote the real axial current and density by J,R as in [the face derivation](../vertex/crossing.md). Superscripts + and − indicate scattering and crossing. The two normal prescriptions are

- **append** keeps R⁺=1 and the LAW-0196 difference current. The signed half-link phase reverses with the transfer at Nyquist. Attach the crossed face vertex as a diagnostic. This violates exact common-source matching.
- **face** uses the coarse face vertex on both sheets. Unit forward charge, bare electric strength, source kernel and mass calibration stay fixed. Finite-transfer form factors change. The earlier static work is the external unit-source calibration.

The charge root λ_i solves w_i−λ_i=Σ_l (J⁺_il)² F_j(w_l−λ_i). Shift each λ by 1−λ₀. T is the minimum sum at fixed P. The verifier checks that escaping photons cannot lower it and that the exact zero partition minimizes at rest. For Δ=w_i−w_l, Δ′=w_s−w_t write

    H_il=δ_il(λ_i+λ_s)−A_j R⁺_il R⁺_st
          + J⁺_il J⁺_st [F_j(Δ)+F_j(−Δ)+F_j(Δ′)+F_j(−Δ′)]/2
    V_il=−A_j R⁻_il R⁻_st
          + J⁻_il J⁻_st [F_j(w_i+w_l)+F_j(w_s+w_t)] .

The normal term averages emission-first denominators referred to incoming and outgoing energy. The two positive sums in V correspond to which species is created first from vacuum with the photon. The electric sign is negative from opposite charges. Transverse exchange acquires a second minus from eliminating the photon. Both terms are symmetric after reversing the intermediate transfer. Define the quadratic theory by these blocks. With V off, use the lowest H eigenvalue. With V on use the first positive zero of

    K(E) = [[H−EI, V], [V,H+EI]] .

Positive K(0) gives a stable finite quadratic problem. The orthogonal sum and difference basis yields the squared-frequency problem with H±V. The zero-point shift in this approximation is a common vacuum constant and cancels from excitation energies. No gravitational vacuum subtraction is derived.

## Results

All displayed scores are rounded within .000005. [Exact directed records](scores.csv) include both charge prescriptions at every point.

| L | e² | append forward | append crossed | face forward | face crossed |
|---:|---:|---:|---:|---:|---:|
|384|1/16|1.131460|1.131459|1.133790|1.133789|
|384|1/8|1.134597|1.134590|1.138841|1.138834|
|384|1/4|1.134646|1.134619|1.141925|1.141898|
|512|1/8|1.131345|1.131338|1.135546|1.135539|
|768|1/8|1.128125|1.128119|1.132283|1.132277|

Every pole moves down, but both gaps change. At standard strength S moves slightly toward one in every cube. The weakest-coupling score intervals overlap across the switch, so its direction remains open. The lowest strength has κℓ near 7.44 and is only a kinematic diagnostic. The other two already have κℓ>13 and reject both one-constant scaling rules even allowing .01 absolute error in S. In the face crossed calculation κ spans .02468 to .08033. A collective translation fitted at two **increases** the score at four, e.g. 7.664 to 8.103 at L=384, standard strength. Four is the Brillouin edge, so this tests a finite rival and cannot measure continuum covariance.

## Certification

The [floating solver](ladder.py) proposes line values and compares two mesh resolutions. The first exploratory implementation used the same Nyquist sign twice for the appended current. The independent verifier found a discrepancy near 5×10⁻⁷ at the edge. The corrected projection averages the two opposite-sign assignments and agrees with the independent computation. Only the latter certifies results.

[Arb](mesh.py) encloses all trigonometric and shell inputs in directed 10⁻¹⁴ ticks. The independent C++ verifier uses outward adjacent binary64 endpoints. For each j group frequencies below bucket ceilings u. The checker verifies 0≤u−Ω<.16(u−cap), cap greater than every needed −d. Expand 1/(u+d−(u−Ω)) in 14 positive terms. The relative omitted tail is at most .16¹⁴<10⁻¹¹. At most 100 bins and 14 Horner steps with round-to-nearest, no contraction, are covered by 10⁻¹¹ relative rounding slack and a total upper allowance 3×10⁻¹¹. The strictly decreasing line residual has slope magnitude ≥1. Its magnitude at a trial bounds the root error.

[Python checker](check.py) constructs symmetric midpoints with outward row error, tolerating overlap only for transposed entries. At E=0 diagonal dominance certifies positivity. At the low endpoint subtract 2.5×10⁻¹⁰ I and find a Cholesky proposal L. Bound its residual in maximum absolute row sum including interval radii, 10⁻¹² absolute slack and 10⁻¹² times the row norm of |L||Lᵀ|. This exceeds the ordinary IEEE dot-product bound at dimensions ≤1536. At the high endpoint check a negative Rayleigh quotient with 3×10⁻¹¹ rounding allowance, using row norm below 20 and a unit trial within 1%. Convexity of positivity on an affine pencil locates its first loss. The energy ticks in cert.csv are 10⁻¹⁰ with one extra tick of widening. Score ticks are 10⁻⁸. Analytic reductions and floating point error assumptions are explicit. Only algebraic subclaims are Lean theorems.
