# Independent spectral challenge

**VERIFIED on the specified walk.** Exactly two dispersing polarizations per sign survive in a transverse edge measurement for each nonzero momentum. **REFUTED** if extended to exactly two states in the whole flag space or a positive-frequency vacuum inferred from stability. Even the order of the reflections is undecidable from same-type transfer matrices. The first mixed-port probability distinguishes the two orders.

A supplied the walk and the predicted dispersion. I wrote a separate evaluator with no shared implementation or scores. The [local freeze](freeze.sha256) covers the [test plan](protocol.md), with no external timestamp. I first read A's fuller protocol after scoring the tori. Results about the dressed creator and the extension to arbitrary finite support below are exploratory. This review concerns the one-excitation model only.

## Spectrum and port visibility

Let C=B†A, mapping edges to faces, with E=2AA†−I and F=I−2BB†. Each flag belongs to one edge and one face. Thus A and B separately have orthonormal columns and U=EF is unitary. On a Bloch wave exp(ik·x) the oriented face sum gives

    4(Ca)ᵢⱼ = dᵢ aⱼ − dⱼ aᵢ,    dᵢ = exp(ikᵢ)−1,
    16 C†C = |d|² I − d d†.

Here |d|² is the stipulated q². The true longitudinal direction in this convention is d, including its component phases. At nonzero k there are two equal singular values s=|d|/4 and one zero. Because s²≤3/4, the ranges of A and B have zero intersection. Given a positive singular pair Cx=sy and C†y=sx, use the orthonormal basis Ax, (By−sAx)/√(1−s²). The return in this plane has rows

    (1−2s², −2s√(1−s²))
    (2s√(1−s²), 1−2s²).

The phases are ±2 asin(s), distinct, with no extra zero or π crossing. Near zero the slope is 1/2 in cell labels per return. At the cubic corner ω=2π/3. Neither number sets a physical speed. Each sign has half the Ax weight. Every other direction in span(A,B) is fixed, one edge gradient plus one face null at nonzero k and all six at zero. The six directions orthogonal to both ranges acquire −1 and are invisible to both ports. Individual flags need not be blind. A retarded series ∑ zⁿ Uⁿ converges in norm for |z|<1. Even degeneracies add no growing Jordan solutions.

**VERIFIED numerical check.** [walk.py](walk.py) formed full real-space reflections and Fourier-reduced the result. It checked the eigenvalues and computed spectral weights from null spaces. In [walk.log](walk.log), m gives the three reciprocal indices in order. The two weight columns are traces over edge components. All 151 blocks, including three origins, passed with errors below 10⁻¹² against 10⁻⁹. No random exclusions or lost cases. These checks use the same law on different finite quotients. They establish no experimental accuracy.

## Attacks on identification

**VERIFIED rival.** EUE=U† and EA=A, so A†UⁿA agrees for either order at every count. F gives the face proof since FB=−B. The mixed map differs. A†UB=−C†, whereas A†U†B=3C†−4C†CC†. At the selected incidence C†CC† contributes 7/64 from four diagonal and three neighboring terms in units of 1/64. The three neighbors share just this face with the measured edge. Preparing B and reading A requires relative signs and a common return convention.

| One-return probability on 3³ | Original | Reversed | One wrong sign in Q |
|---|---:|---:|---:|
| Origin xy face to first x edge | 1/16 | 25/256 | 1/4 |
| Origin oriented star to itself | 1 | 1 | 121/144 |

**VERIFIED scope limit.** Reorienting a whole face leaves Q fixed. One incidence flip keeps every one-return probability between individual edges, since each off-diagonal matrix element has at most one shared face. It makes the normalized star overlap the faulty face by magnitude 2/(4√6). Thus the survival amplitude is 1−2/24. The wrong-sign alternative supplies one defect and abandons exact boundary orientation. The mixed test fixes the prepared face to its original signs. This discriminator separates these three candidates only. For example, moving the fault to a disjoint face leaves the local one-return tests unchanged. A scan of further star preparations costs further coherent contacts. All probabilities are ideal snapshots with complement recorded, conditional on the specified settings per launch.

## Spectral sign

**REFUTED for bare edge probes.** With the vacuum fixed, a Hermitian linear probe creating Ax has transverse autocorrelation cos(nω). Both frequency weights are positive, yet their difference in the commutator vanishes. A negative frequency here is no negative norm. For the exploratory dressing (I+iD)A with D=(U−U†)/2, the exp(∓iω) weights become (1±sin ω)²/2. Their difference is positive at nonzero momentum, but the unwanted branch survives except at q²=8. E conjugates D to −D and carries this dressed preparation to the reversed dressing. Consistently reversing the preparation and the walk thus also preserves dressed edge correlators.

**CONDITIONAL analytical obstruction.** On the infinite translation-invariant array, let any finite-support flag creator have Laurent polynomial symbol v(k). Remove static and alternating components by w=(U²−I)v. Along each ray k=t h through zero with h nonzero, w and c=cos ω are real analytic functions of t, while sin ω=|t|g(t) with g analytic and positive near zero. If only exp(−iω) survives throughout a punctured neighborhood, then (U−cI)w=−i|t|g(t)w. Continue the t>0 identity analytically to t<0. Subtracting the two equations there forces w=0. Every ray obeys this result, so analyticity forces w to vanish everywhere. The opposite choice gives the same obstruction. This excludes a nontrivial exact one-sign creator of fixed finite range, even beyond polynomial dressing. A finite torus with size-dependent support, a correlated many-body vacuum or an extended frequency measurement lies outside the proof.

## Replay and boundary

Run `bash replay.sh` with CPython 3.12.16, NumPy 2.3.5, z3-solver 4.15.4 and Lean 4.19.0 Std on Linux x86-64. Set LEAN to the executable if needed. The script compares three logs exactly. [Challenge.lean](Challenge.lean) proves reversal intertwining, its iteration and invariant readout, scaled integer phase bounds and a scalar opposite-sign implication. [Axioms](lean.log) list all five results. [exact.py](exact.py) checks the reduced real phase, rotation, edge weights and exploratory dressing, plus one sign defect. [Four exclusions and two witnesses](exact.log) concern only these scalar equations. The matrix reduction and analytic continuation are paper arguments.

**UNRESOLVED.** Test a separately justified physical vacuum with local detectors at both signs, including the long-wavelength limit. A strictly one-sign nonzero response there would rule out this class of finite-support one-excitation creators. Ordered contacts, coherent control and idealized return sampling are inputs. Nothing here derives a duration, distance, physical photon energy or backreaction.
