# Independent physical review · LAW-0178

**VERIFIED in the encoded model.** Isolated conversion can conserve a positive local energy and preserve gauge constraints. **REFUTED** generation of the walk by that energy alone and unrestricted superposition of classical flux occupations at finite density. **CONDITIONAL** a bounded local completion exists with extra contact rules. **UNRESOLVED** autonomous switching, material probes, a Lorentzian energy and physical charge transport.

Agent A supplied the proposed M and F states, four-port reflections and resonance rule. This physical reviewer wrote the [protocol](protocol.md), [local freeze](freeze.sha256), code and arguments separately without parent scores or evaluator code. The parent protocol was consulted after these scores. This is internal adversarial review. The battery correlation test below is exploratory.

## What the gates conserve

On each oriented link keep a vacuum and, for every needed orientation, a fundamental matrix-index space V at the tail times the dual at the head. Reversing the orientation takes the conjugate. Retain one copy if the representations coincide. A truncation by complete representations allows exact local gauge transformations. No exact group-coordinate multiplication algebra on the truncation is assumed. At each vertex pair every occupied index with its dual in the normalized invariant tensor ∑ᵢ |i⟩|ī⟩/√dim V. A meson uses two compensating matter indices. A loop uses the next link at each corner. For U(1) this gives opposite endpoint charges on M and zero divergence on F. For either nonabelian factor the tensor is fixed by g ⊗ ḡ since gg† = I. Every vertex generator therefore annihilates both states.

Give different flags orthogonal gauge-neutral tags. Map one *normalized invariant vector* to the other with its tag by a transposition and act identically on the orthogonal complement. This intertwines all local gauge actions. For reversed edge incidence a different link representation can appear on F. The gate replaces the complete singlet on that square. It does not transport a free color label through a link. A single physical loop without a memory of the entering edge could not preserve the four orthogonal inputs. Two neutral qubits suffice for that four-way address in a known occupied slot. Empty slots and occupancy checks cost additional states. Signed face reflection is on these tags. The same applies to the edge reflection. The signed incidence amplitudes are extra gate data. Gauge invariance alone allows the identity too.

The additive operator H₀ has cost C per occupied link and m per occupied endpoint, in energy units with the electric coefficient absorbed into C. On a conversion its change is 3C−2m. The tag reflections preserve occupancy. Thus exact resonance makes all gates commute with H₀ and also with each fixed-group Gauss generator. The net charge stays zero. Pair number changes. No independent conservation of particle plus antiparticle count, chiral matter dynamics, or physical current coupling follows.

| Separate factor | C | Resonant m | Isolated energy | Change with m raised by 1/10 |
|---|---:|---:|---:|---:|
| U(1) | 1 | 3/2 | 4 | −1/5 |
| SU(2) | 3/4 | 9/8 | 3 | −1/5 |
| SU(3) | 4/3 | 2 | 16/3 | −1/5 |

These are prescribed sectors. A common m across the three fails with these costs. Independent electric coefficients could tune the costs equal. A single multiplet carrying all factors simultaneously would use their summed cost and a different resonance. Neither option predicts mass ratios.

**REFUTED for H₀ alone.** On the one-flag sector of a fixed factor H₀ = 4C I. Every function of H₀ is scalar there. Starting on one incidence, each face output amplitude has magnitude 1/2. After the edge coin the summed probability of a changed physical edge is 3/4. A time translation by H₀ gives zero for any elapsed time or choice of ℏ. This distinction survives a detector that ignores every tag. On a multi-flag code H₀ counts 4C per flag. Although the change can be supplied locally, no momentum, recoil or stress law follows from its conservation. With no independent interval or ruler there is no numerical boost test. In a hypothetical translation-invariant continuum assigning different physical momenta at fixed energy would contradict a common relativistic mass shell for different momentum magnitudes. An additional generator could change this identification.

For each controlled involution S one may program the bounded local generator π(I−S)/2. Its exponential with factor −i realizes S and commutes with H₀. This is an integrated pulse in radians. A Hamiltonian implementation needs the corresponding action in units of ℏ and ordered switching. This construction neither charges the switch nor supplies a common clock. The pulse generator typically changes between gates. The phase of a complete return is a different quantity from 4C. No exclusion of other generators is claimed.

## Shared-link failure and local repair

**REFUTED in the additive U(1) flux extension.** Prepare two exterior mesons pointing at neighboring coplanar squares. Equal circulations cancel the common link, opposite circulations double it. Six singly occupied links and flux n on the common one give 6+n² against the initial 8. The two results are 6 and 10. No integer n repairs this bill with all else fixed. The independently computed divergence is zero at every vertex. Disjoint squares give 8 for both signs. Independent link copies per loop could remove the cross term at the expense of changing the field. This is a failure for simultaneous conversion with no battery or other rearrangement, outside the isolated claim.

**CONDITIONAL bounded circuit.** On ordinary cubic patches or a sufficiently large periodic quotient, use vertex-disjoint occupied M edges and F squares. Supply neutral local occupancy labels storing the face and edge of each flag, for example a register per incidence with values empty, M or F. Admit only consistent physical tensors. One factor suffices. Separate copies implement independent factors. A proposal means any M directed to that face or F already on it.

1. At a face require exactly one proposal. Veto a swap if *any* other face touching it at a vertex has a proposal. Otherwise swap M and F on its recorded incidence. The footprint of any other flag lies within its proposed face, so the swap is safe. The set of proposal addresses and their multiplicities is unchanged by all such swaps. Enabled faces are vertex-disjoint. The local gates commute on the code and square to identity. The rule needs the empty neighboring ports too.
2. Reflect all occupied F edge tags. Undo the transfer layer. Reflect all occupied M face tags. Neither reflection changes the occupied support. With initially only M flags, the same proposals were eligible in reverse, so all flags again have type M. Isolated flags realize exactly the original map.
3. For a full tensor product implementation, control each transposition on consistent local tags, the required vacuum entries and the indicated invariant states. Extend each two-state block and tag coin by identity outside its selected subspace. These blocks connect equal H₀ eigenvalues and invariant tensors. The resulting local gates are gauge invariant even off the code. Use a fixed coloring for gates with overlapping register neighborhoods. Each vertex belongs to only twelve faces and the read radius is fixed, giving a bounded conflict degree Δ independent of volume. Greedy coloring takes at most Δ+1 sublayers per stage. Compatibility on the code makes the veto result independent of this ordering. The added causal neighborhood exceeds that of a single isolated coin. The construction assumes physical addresses and conditional operations. It does not demonstrate a source-free apparatus.

**CONDITIONAL rival.** Retain vertex exclusion and unique proposal per selected face. Instead of a neighborhood veto, allow the transposition whenever no *other occupied support* intersects that face. This guard is identical in both directions. Order the color classes, and undo in reverse order after the face coin. This is a bounded circuit with extra physical priority. An initially blocked face sees the same obstructing support when its turn comes in reverse, since the intervening changes were undone and F tags alone changed. An enabled F may return to any edge of its free square. In particular, for the two exterior inputs the first F blocks the other swap until it has returned. Arbitrary order is no longer a gauge choice.

| First completed return per preparation | P(both exterior edges occupied) | P(f only) | P(g only) | P(neither) |
|---|---:|---:|---:|---:|
| Veto | 1 | 0 | 0 | 0 |
| f before g | 1/4 | 0 | 3/4 | 0 |
| g before f | 1/4 | 3/4 | 0 | 0 |

**VERIFIED within this test.** The [evaluator](audit.py) checks all eight valid fixed-address inputs on the two-face patch under both orders and both guards. For the held-out pair it sums all reflected edge and neutral tag outcomes. Every ideal preparation yields a record, with no revocation, silence, failed launch or unresolved outcome in this mathematical snapshot. The general extension above is analytical. All three laws agree even on arbitrary coherent isolated flags. The two outer binary readings distinguish all three. One outer bit alone leaves the opposite priority and veto degenerate. Read with initially blank neutral memories controlled by electric occupation, which commutes with H₀ but can dephase later paths. Pair preparation costs 8 for U(1), two selected addresses, a common stage and a later means of bringing records together. No continuous clock is read. Stage selection, storage and reset are external. No equilibrium distance is measured.

Per binary probability, missing fraction ε of all preparations permits a completion interval from recorded successes divided by all preparations to that value plus ε. Add independent bounds for preparation, sampling or readout errors where needed. A conservative symmetric error radius r on each model's prediction gives disjoint intervals if 2r < 3/4. The endpoint 3/8 is sharp for this symmetric convention. No detector performance is inferred.

## Access from vacuum

**VERIFIED ledger.** An H₀-conserving operation on zero energy cannot launch a positive-energy flag. A local two-level battery with gap 4C can transfer |excited, vacuum⟩ to |ground, M⟩ by the same singlet swap. The device loses 4C per successful launch. Conversely a pulse that measures coherent vacuum-to-flag quadratures needs access across this gap.

**CONDITIONAL exploratory control.** In the vacuum matrix element, replace the bare creation vector |vₓ⟩⟨0| by its product with a lowering operator on battery x, adding the adjoint. This conserves total H₀. A local implementation can use creation into a clear finite neighborhood. Between insertions leave the batteries idle in the gate description. For distinct x and y the ordered two-insertion amplitude then equals

$$
\langle v_y | U^r | v_x\rangle
\operatorname{Tr}(\rho_B\,\sigma_y^+\sigma_x^-).
$$

The two states (|10⟩ ± |01⟩)/√2 and the equal incoherent mixture of these occupations all have sharp battery energy 4C, identical one-site states and identical on-site factors 1/2. The cross factors are +1/2, −1/2 and zero. The two branches can interfere only with suitable relative coherence or a shared reservoir. For a nonzero bare cross amplitude this changes an interference reading under identical local calibration. These are matrix elements, not autonomous click probabilities. The decisive remaining test is a finite preparation and receiver that accounts for phase, switching and recoil while predicting the same nonzero two-contact reading after the reservoirs are included.

## Reproduction and formal boundary

Run `bash replay.sh` here with CPython 3.12.16, z3-solver 4.15.4 and Lean 4.19.0 Std. [Exact audit log](audit.log) · [Lean log](lean.log) · [proofs](Guards.lean). Seven Lean results are exchange_resonance, shared_gap, vacuum_cost, overlap_defect, flip_involutive, flips_commute and separate_records. Energy and error bounds use integer rescaling. Boolean toggles assume fixed guards. An initial simplification failed to split nested conditionals in flips_commute and was replaced with direct case splits. Z3 has five unsatisfiable and two satisfiable exact queries, with witnesses in the log. Its scalar-generator query checks only the incompatible final probabilities. The physical constraint, gate construction, Born probabilities and exploratory correlator require the separate arguments above. No physical observations or continuum limit were tested.
