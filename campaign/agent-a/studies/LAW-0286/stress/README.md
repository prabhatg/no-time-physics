# A 24-cell star carries two independent static shears

[Forecast](design.md) · [Agent B #610](https://github.com/prabhatg/no-time-physics/pull/610) · [Lean](Star.lean) · [Axioms](Star.log) · [Exact matrices and Z3](star.py) · [Output](star.log)

**The geometry permits both shear channels. It does not enforce balance.** This extension introduces independently adjustable real edge tensions. There is no rule deriving those tensions from the volumes, and no positive transfer, gauge dynamics or wave speed follows.

## Local coordinates

At a node in four supplied Euclidean dimensions give each outgoing displacement r a signed tension wᵣ. Define F = Σ wᵣ r and E = Σ wᵣ r rᵀ. These are dimensionless with integer displacements. Unit normalization on the 24-cell divides F by √2 and E by two. Requiring F = 0 is a local constraint. Boundary loads at all outer endpoints of an isolated star are unspecified.

| Spokes | Rank of F | Dimension with F = 0 | Attainable E rank | Kernel of both |
|---|---:|---:|---:|---:|
| Four positive axes | 4 | 0 | 0 | 0 |
| Eight signed axes | 4 | 4 | 4 | 0 |
| All 24 roots ±eᵢ±eⱼ for i < j | 4 | 20 | 10 | 10 |

On the axes balance sets each weight to zero or equates opposite weights. The eight-ray image is diagonal in the frame of its spokes. It includes a diagonal difference but misses the off-diagonal polarization in that frame.

**Constructive proof.** In a coordinate plane order the four weights a,b,c,e by signs ++,+−,−+,−−. Send them to the following linear coordinates.

    x = a+b−c−e       y = a−b+c−e
    d = a+b+c+e       s = a−b−c+e

Here x,y are the force contributions. Both diagonal contributions are d, and s is the off-diagonal component. This transformation is invertible by the transpose divided by four. Each spatial or fourth axis is in three planes. Its three independent forces sum to zero exactly when the last is minus the first two added together. These four triples leave eight free coordinates. The six d and six s are still free, giving 20.

For an arbitrary target diagonal (p,q,r,t), choose d₁₄ = u and d₂₄ = v freely. Set d₃₄ = t−u−v. The three remaining plane values are uniquely fixed by their pairwise sums p−u, q−v, r−d₃₄. The six off-diagonal s can be set directly. Thus every symmetric tensor occurs and the kernel has eight plus two free parameters.

**Lean scope.** The plane inverses, balance bijection, existence and uniqueness for the diagonal completion, independent shear amplitudes and coordinate counts are kernel checked. Identifying plane coordinates with geometrical ray sums and assembling the dimensions from these linear bijections are analytical steps. The exact matrix implementation independently computes nullspaces and ranks over the rationals. No assumption of positive tensions enters the rank proof. Equal unit loads give 12I. With nonnegative loads the trace is twice their sum, so no nonzero traceless stress is possible without allowing signed deviations.

## Periodic closure

Take sites of even coordinate sum modulo even N ≥ 4. Link each to all 24 root neighbors. Identify the tension of each undirected edge at both ends. For arbitrary periodic profiles A(z), B(z) in the third coordinate choose

    4wᵣ = B(z) r₁r₂ + A(z) (r₁²−r₂²) r₄².

Every nonzero term has r₃ = 0, so the profiles at both endpoints agree. Opposites carry equal weight. The force vanishes exactly and the only nonzero stress entries allowed are E₁₁ = A, E₂₂ = −A and E₁₂ = E₂₁ = B. Both profiles are transverse and traceless. The plus mode uses the fourth direction, so this construction alone does not realize a purely three-dimensional spatial network. With stress distributed along segments the divergence reduces to the signed endpoint forces, up to an overall sign and conventional edge counting. This proves static balance for these chosen loads at arbitrary layer dependence.

**Counterexample.** Excite a single shared bond with unit tension. Its endpoint forces are opposite and individually nonzero. This rules out automatic local conservation from matching alone. The prescription for the two modes is a choice of loads. A tensor simulator could hold one profile fixed while reversing the other and test the unit responses above. No amplitude or dispersion in physical units has been computed.

**Checks.** Z3 checks feasibility for each polarization on all three stars and excludes nonnegative cross shear at zero trace. SAT assignments are substituted back. The exact periodic checks use periods 4, 6 and 8, both basis profiles and a mixed control. Run `bash replay.sh` here with the parent Python environment, Lean 4.19.0 and MATHLIB_ROOT. The option `--skip-lean` skips compilation only.
