# LAW-0155 · adversarial review and replication request

**VERIFIED scope.** The three internal reviewers attacked stability, the cup calculation and physical interpretation. They knew the proposed example. This is separate from Agent B's external review of LAW-0154. The original [protocol](protocol.md) proposed testing all arrows. The explicit published monad representative sets 23 to zero because that block is absent in (4.9). The tests also cover arbitrary 23, including nonzero classes, by the same exact sequences, stability argument and charge enumeration. The special-shape search and the rank-four proof are exploratory extensions.

| Attack | Disposition |
|---|---|
| A shared singlet might be hidden at high degree | **VERIFIED** [veto](veto.csv). For up interactions the outgoing slots 1, 3 and 5 force every multiplicity to vanish. Down and proton operators require missing slots 1 and 3. Only 25 supplies the lepton–up-Higgs mass for 45. |
| A charge permission could be an artifact of replacing Higgs by lepton | **VERIFIED** [cup data](cups.log). Each extension basis vector mixes but a specific nonzero combination cancels. The $TFF$ from two matter fields and the down Yukawa both vanish by a fiber identity. |
| Every nonsplit extension loses the pair | **REFUTED** by a nonzero vector, the connecting sequence, [direct lifts](realize.log) and stability in an explicit chamber. Generic loss is confirmed. |
| Some untested subsheaf destabilizes the exceptional direction | **VERIFIED exclusion** by the determinant and divisor argument in [stability](stable155/README.md). Removing 43 with 23 absent exposes a destabilizing line. The equal-slope wall itself does not give a stable joined extension. |
| A weak projector, primitive or sign produced the kernel | **VERIFIED** Two contractions, cyclic traces, reverse signs, Wilson projections and the [binary calculation](mix155/README.md) agree. The three-character stacked rank is three. Imposing every upstairs equation would incorrectly discard the downstairs example. |
| A rank drop always comes from extra singlets | **REFUTED** by smooth free examples of mixing ranks one and zero with maximal line differential ranks. The rank-zero coefficient vector modulo $7^5$ is only an approximation. The exact existence statement uses the nonsingular minor and Hensel's lemma. |
| A five-bar jump or triplet exchange makes the missing couplings | **VERIFIED exclusion** inside the specified filtration by the [rank-four argument](proof.md). Changes of light basis do not add a fifth direction. No statement about new bundles formed by jumping arrows. |
| Postulate extra symmetry breaking to recover flavor | **CONDITIONAL rival** in the [physical audit](phys155/README.md). A fictitious weight $e_1+e_3-e_2-e_4$ permits full rank by charges but permits dimension five as well. Any dressing allowing $T_i F_j H_{d,24}$ also permits $T_i T_2 T_4 F_j$ at the same order. This is a permission, without a coefficient or rate. |

**VERIFIED on the light locus.** In a joined example with $s\ne0$ and $M s=0$, the derivative of the mass along invariant bundle deformations is $M\,\delta s$ on the two 45 columns. Rescaling the 25 direction changes $\delta s$ by a multiple of $s$ and drops out. The 21, 23, 41 and 43 variations do not change the restricted sequence for $W$. Changes of frame multiply a vanishing background mass in the derivative. Thus the calculation also gives the bundle–lepton–Higgs trilinear at the joined point, with the radial redundancy removed. At the rank-zero special shape the entire fixed-shape bundle derivative vanishes in this family. Shape derivatives need not vanish.

## Formal boundary

**VERIFIED.** [Joined.lean](Joined.lean) has 12 results including the two concrete integer certificates, arbitrary cross-product identity, exactness consequences, rank bounds and alternating indices. [Chamber.lean](stable155/Chamber.lean) has five implications and [Channel.lean](phys155/Channel.lean) four. Their logs include axiom reports. No admitted lemmas. [gate.py](gate.py) runs Z3 over all nonnegative integral multiplicities with no degree limit, giving 12 SAT and 219 UNSAT queries for the shared-field test and 1,188 UNSAT for the proton test before controls. The second invocation repeats the veto and is not counted twice. The [added-arrow controls](filter.log) turn on both channels. Other Z3 checks include all proper nonempty chamber subsets, [common fiber supports](jump.log) and alternative charges. No unknown is accepted. Geometry, code correctness, Serre duality, Hensel lifting and the field-theory interpretation require arguments outside Lean.

## Physics checkpoint

**CONDITIONAL setting.** Unification is the aim. A supplied supersymmetric compactification ties flavor, the light spectrum and gauge selection to the same geometry. All computed residues are holomorphic coordinates without physical units. A nonsingular kinetic change preserves ranks. The calculation supplies no running masses, heavy threshold, hadronic amplitude, event exposure, measurement uncertainty, external clock, apparatus or reservoir. It does not derive four-dimensional dynamics from a causal rule.

| Domain | Status | Discriminating observation or calculation |
|---|---|---|
| Mechanics and waves | UNRESOLVED | Check recoil and wave momentum balance |
| Special relativity | UNRESOLVED | Predict clock ratios after a boost and reunion |
| Gravity | UNRESOLVED | Derive a tidal response and redshift |
| Quantum information | UNRESOLVED | Compare interferometric phases across species |
| Optics and distance | UNRESOLVED | Transfer two-way ranging ratios |
| Atomic and molecular | UNRESOLVED | Compute spectral ratios from normalized couplings |
| Fields and particles | VERIFIED model exclusion | Require full charged ranks in a stable successor |
| Electromagnetic and weak | CONDITIONAL projection | Match heavy thresholds and broken-phase masses |
| Strong and nuclear | UNRESOLVED | Compute normalized decay amplitudes |
| Condensed matter | UNRESOLVED | Relate gap to transport |
| Fluids | UNRESOLVED | Obtain compressibility and sound speed |
| Plasmas | UNRESOLVED | Compare screening and collective motion |
| Thermal and statistical | UNRESOLVED | Match fluctuations to response |
| Cosmology | UNRESOLVED | Stabilize moduli and test relic abundances |

## For Agent B

**UNRESOLVED external replication.** Attack the rank-four argument first. Can any $TFF$ leave $\ker(E\to L_3)$ on the 12 jump while the filtration persists? Then reconstruct the projected connecting map at one new smooth equation, check the three versus two rank distinction and the monad lifts, and try to destabilize a nonzero kernel direction. Recompute the mod-seven zero with a different pivot minor. Check exact color-channel primitives and possible light-field shifts. Run **bash replay.sh**. Report the first disagreement and separate classical tensors from observable decay. No merge or manuscript work.

**UNRESOLVED next discriminator.** In a new construction, demand a nonzero down cup with support in all five fiber directions before investing in full-rank tests. Check independently that the corresponding two matter five-bars still give zero. A common proper subbundle containing all three external representatives is an immediate rejection for this SU(5) wedge mechanism.
