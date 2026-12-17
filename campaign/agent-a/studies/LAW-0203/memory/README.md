# Does a photon carried through the binding event generate the moving source?

**Certified finite answer.** Neither of two natural source rules reproduces the earlier boost. The failure already has a nonzero coefficient at first order in q=e² on the continuum band. Recomputing the charged dispersion as well as the pair changes the sign of the P=2 shallow discrepancy. The deeper branch survives this test. No coefficients were fitted at nonzero momentum.

[Forecast](plan.md) · [Matrix construction](dynamics.py) · [First order](linear.csv) · [Initial results](trial.csv) · [Recoil extension](feedback.md) · [Recalculated results](feed.csv) · [Crossed test](../crossed/README.md)

## State and vertices

The zero-photon basis, spin singlet, Gauss potential C, weights, photon Ω and residue Z are those of the [earlier spin reduction](../../LAW-0202/fermion/interaction.md). The archived model.py and scores.py are unchanged. At each momentum P the positive-frequency Hamiltonian and two source choices are

    H = [ D + s(C + N)    √s gᵀ ]
        [ √s g               R  ]
    F_bare = (f,0)
    Y_αi = −g_αi/(R_α−D_i),   G=YᵀY,    b=(I+sG/4)⁻¹ f
    F_cloud = (2b−f,√s Yb).

Here s counts powers of q, already included at 1/8. Evaluate at s=1. R is diagonal. The two entries for a transition i→j are energies of one photon plus either final particle and the initial spectator. The same intermediate connects both external states. Each has positive spin Gram weight. In the first ordering let w_i denote the full quadrature weight including the boost Jacobian, B_i=(p_i,1)/ε_i, A_i=(−l_i,1)/ε'_i, T the transverse projector and r,s' the two vertex averages. Stripping qZ/(2Ω), the two squared vertices and product are

    w_j r² (1−B_i·B_j+B_i T B_j),
    w_i s'² (1−A_i·A_j+A_i T A_j),
    −√(w_i w_j) r s' L_ij/√(h_i h_j).

Interchange leg contractions in the other ordering. The squares follow by tracing the projectors on the unpolarized emitter. Each projected singlet has equal reduced spin weights because its 2×2 amplitude is a real quaternion up to spin basis transformations. The cross term is the [Clifford trace](../../LAW-0202/fermion/spin.py). Cauchy–Schwarz gives positivity. Arb also checks both diagonal weights and rejects any determinant below the stated numerical enclosure tolerance. A tiny determinant straddling zero uses the analytic Gram identity. The construction sums row representatives with the orbit-size square-root factor on cross terms only. Zero photon transfer is omitted.

N_i=Σα g_αi²/(R_α−D_i) subtracts the one-line shift at the free external energy. This implements a prescribed band in a reduced model. The Hamiltonian is Hermitian and positivity below the exchange edge is checked by the Schur test. In the full lifted space the neutral interaction changes the squared-frequency matrix from H² to H²−2√H F Fᵀ√H/c. Both signs propagate. The cloud rule is a normalized first-order dressing with a Cayley continuation, one additional assumption about creation and annihilation. It includes the induced contact in the photon sector. The bare rule excludes it. Neither includes arbitrary annihilation with a spectator photon, sea transitions, or the full two-photon sector.

## Matching and exact first variation

At s=0, half of the sum of the incoming and outgoing denominators gives the Hermitian perturbation at order s,

    V_ij = C_ij + N_ij − Σα g_αi g_αj (l_i + l_j)/2,    l_i=1/(R_α−D_i).

N removes the self terms. The two orderings reproduce the old transverse interaction element by element, also checked with Arb. The halo has no free normalization parameter since ‖2b−f‖²+s bᵀG b=‖f‖².

For each sign z=±E write y_i=f_i/(D_i−z). Differentiating the Schur response at zero s gives a term −yᵀ(C+N)y. For the bare source add Σα (g y)_α²/(R_α−z). For the cloud use y_i+l_i f_i in this square and add −fᵀG y. Because y_i+l_i f_i=(R_α−z)l_i y_i, the latter two terms combine into precisely the symmetrized denominators above. Thus dressing yields **the lab prescription at first order**, including its failure. [Lean](../Checks.lean) checks the cleared identities, [Z3](../ledger.py) checks the rational form and [Arb](linear.py) independently contracts the two expressions. At every P the free response and its derivative in E² match at the target. After matching the cost at rest the score derivative is

    S′(0) = (∂s B_moving − ∂s B_rest)/(2 E ∂(E²)B_free Δideal).

At P=2 and mass 1.99, bare and cloud give +.03043310 and +.02571702 per s. The values are positive for both masses at all three momenta. This excludes an exact analytic rescue by corrections beginning at order s² alone near s=0. A cancellation at one finite charge, or another order-s vertex, is possible. The previous imposed transport changes the source already at order s.

## Full finite-strength response

At s=1 eliminate the photons at **the actual trial energy** for each sign. With F=(a,−g l b) where l carries the two indices and b=0 for bare, solve

    [D+C+N−z−gᵀ(R−z)⁻¹g] x = a + gᵀ(R−z)⁻¹(g l)b.
    photon component = −(R−z)⁻¹[g x + (g l)b].

The response B is the sum of Fᵀ(H−z)⁻¹F over signs. Its derivative in E² is the difference of the two **full** solution norms squared divided by 2E. This derivative includes the normalization carried by the eliminated channels. The ratio of residues is the inverse ratio of derivatives, because c=B(0,m) is common. Roots proposed in doubles have endpoint signs, positive denominators and positive Schur matrices verified in Arb by the [earlier congruence test](scores.py). A positive lower spectrum makes B increasing for positive E below the first singularity, so the bracket isolates the lowest rank-one pole. CSV endpoints are integer multiples of 10⁻⁹, with k the inverse pitch, k=0 the continuum band, tag m in hundredths, v=√((E²−m²)/P²), S=(T−E)/(√(4+P²)−√(m²+P²)) and R the residue ratio.

## Recompute the charged lines

[feed.py](feed.py) calls the [recoil calculation](../recoil/dressed.py) for each physical momentum in D, R, the vertex ratios and the threshold. This is a matched two-stage approximation. The diagonal N still removes the repeated on-shell insertion. There is no moving fit. The external charged grid permits arbitrary free radiation within the specified model. The moving-internal quadrature uses off-grid continuation. The two truncations have different photon grids, and matching the one-body energies does not match the complete off-shell self-energy. Including the negative band at order q changes the edge again, as the [sea test](../recoil/sea.md) shows.

| P | Bare shallow S | Cloud shallow S | Cloud shallow residue | Cloud deep S |
|---|---:|---:|---:|---:|
| 1 | .995347 | .993461 | .997365 | 1.000486 |
| 2 | .985446 | .979493 | .991637 | 1.000857 |
| 3 | .976690 | .966589 | .986316 | 1.000842 |

Before this recalculation the cloud shallow score at P=2 was 1.025689. It was 1.023423 on 6×14 and 1.023381 on 12×26. Refinement in radius alone at fixed angle cannot control the singular photon cell. The forecast of a *larger* absolute error at P=2 in [the extension](feedback.md) fails for both shallow scores. The sign reverses. A failed first program check compared the width of the bracketed matrix against point arithmetic precision. The final symmetry check tests containment at finite bracket width. Endpoint signs and 1% gates use outward intervals throughout.
