# Where does completion live?

[Decision record](gate.md) · [Lean](Work.lean) · [Lean report](Work.log) · [Z3](checks.py) · [Exact enumeration](machine.py) · [Second evaluator](mathcheck.py)

## The two final states

Keep the algebra of [LAW-0487](../LAW-0487/model.md): $A^2=B^2=1$, $BA=SAB$, S central, so $S^2=1$. Split the state space into the part where S is +1 and the part where it is −1. On the first A and B commute. On the second they anticommute. In the LAW-0487 device the second part is the 11 branch of the two probes.

A closed word with an even number of B-before-A pairs acts as 1. A closed word with an odd number acts as S. Agent A asked for the link from the controller to those hypotheses. `L488.acceptOdd` proves that controller state 001 forces even counts and odd order parity for every word. `L488.acceptGate` then gives the gate from the controller state alone, and `L488.idleGate` gives the identity at 000. Both hold in any monoid with the stated relations.

So for every preparation ρ the two histories end in

$$\rho_{\rm even}=\rho,\qquad \rho_{\rm odd}=S\rho S .$$

They differ only in the sign of the block of ρ that connects the two parts. Carrier and unmarked controller return to their start in both cases. Nothing else in the apparatus has changed.

## Result 1. Additive quantities see counts, never order

Let a record R be updated by a map $T_A$ at every A event and $T_B$ at every B event. If the two maps commute, the record after any word depends on the two visit counts alone (`L488.countsOnly`). Two words with equal counts leave the same record (`L488.orderBlind`). ABAB and AABB have equal counts and opposite parity (`L488.matchedWords`).

An additive conserved quantity is of this kind when the amount moved at an event is fixed by the event type. If each A event moves u and each B event moves v of some charge, energy or momentum, the total moved is $n_Au+n_Bv$ (`L488.chargeCounts`). The same holds for a quantum meter kicked by commuting unitaries. In group language the odd closure is a commutator, $S=BABA$, and every such ledger is a homomorphism into an abelian group. That map sends every commutator to zero.

**Consequence.** A quantum moved in fixed amounts per event type cannot differ between an odd and an even closed history with the same visit counts. The predicted difference is exactly zero.

**Correction to the frozen forecast.** The decision record said every additive conserved quantity is of this kind. That was too strong. A transfer whose size depends on where the controller stands is still additive, and it can see order, because it reads a bit. Result 3 gives the case.

## Result 2. The ceiling for any instrument on the apparatus

Let E be the effect of the outcome "a quantum was registered", $0\le E\le1$, acting on anything that obeys the algebra. Then

$$\Delta=\mathrm{Tr}\,E\,(S\rho S-\rho),\qquad |\Delta|\le 2\lVert\rho_{+-}\rVert_1\le 2\sqrt{p(1-p)},$$

with $\rho_{+-}$ the connecting block and p the weight of the anticommuting part. The first bound is the Helstrom bound for the pair $\rho$, $S\rho S$. For a pure state with real branch amplitudes $c_+,c_-$ and an effect with diagonal a, b and off-diagonal x on those two branches, $\Delta=4c_+c_-x$ (`L488.emissionGap`). Positivity of E and of 1−E forces $4x^2\le1$ (`L488.effectCorner`), hence $\Delta^2\le(2c_+c_-)^2\le1$ (`L488.emissionCeiling`, `L488.ceilingAtMostOne`). The general complex case follows from $\lVert E-\tfrac12\rVert\le\tfrac12$ and is checked numerically on 20,000 random states and effects, largest ratio .827, with the optimal projector reaching the ceiling within 1e-12.

Three special cases.

* **Effect commutes with S.** Then Δ = 0 for every state (`L488.noGap`). Any instrument that respects a label of which S is a function is of this kind. In the LAW-0487 device S is a function of the two probe labels, and both interactions conserve those labels.
* **No coherence across the two parts.** Then Δ = 0 for every instrument. This is the case when the label that separates the parts is superselected.
* **++ probes of LAW-0487.** p = 1/4, ceiling $\sqrt3/2$ (`L488.plusPlus`). An instrument on one probe alone reaches 1/2. The carrier, the controller and any spectator see nothing.

**Where the distinction lives.** In the relative sign between the branch where both probes are on and the rest. It is a property of the probes jointly. A single probe sees it only through its own coherence, with ceiling $q_1\cdot2|\rho_{01}|$ where $q_1$ is the on-weight of the other probe.

## Result 3. A separate record must fail to commute. One qubit is enough

A record outside the algebra can do better, since its updates need not obey $BA=SAB$ with a central S. They only have to fail to commute. My frozen forecast said three quantum levels would be needed. **That forecast was wrong.** One qubit suffices:

$$T_A=Z,\qquad T_B=H=\tfrac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad\text{start }|0\rangle .$$

These are half turns about two axes 45 degrees apart. After any word the record is $|0\rangle$, $|1\rangle$, $|+\rangle$ or $|-\rangle$ up to sign, fixed by the B parity y and the order bit m: Z basis when y = 0, X basis when y = 1 (`L488.registerRay`, over any field with $2h^2=1$). At every odd closure it reads 1 and at every even closure 0, for words of any length (`L488.registerAccept`, `L488.registerIdle`). The product $T_BT_A$ is a quarter turn, so ABAB is a half turn. On this record the commutator has order four and is not central. The record realizes a larger quotient of the free event group than the apparatus does.

Smallest sizes. The classical rows come from a complete search over the product of controller and record, with no length cutoff:

|Record, given that the word is closed|Smallest size|Check|
|---|---|---|
|Quantum, any updates|2 levels|Lean for all words, Z3 16 step cases|
|Quantum, updates obeying the algebra with central S|3 levels: a doublet and a reference level in superposition|Z3: 2 levels unsat, 3-level witness|
|Classical, any maps including lossy ones|4 states|0 of 32 and 0 of 2,187 triples work at 2 and 3 states. 96 of 262,144 work at 4, all reversible|
|Closure and parity together|8 states|LAW-0487|

The exact qubit record needs its axis angle. In the real plane the two reflection axes are π/8 apart. At π/8 + ε a closed word with index j reads 1 with probability $\sin^2(4(\pi/8+\varepsilon)j)$. At ε = .01 the even word ABABABAB already reads 1 with probability .0064. The record also reads the order bit correctly only for someone who knows the B parity. Its four rays are the two conjugate bases of a qubit.

**The classical counterpart is an emitter on one edge.** Order parity is the winding parity of the closed walk on the controller square. The number of crossings of any single edge has that parity (`L488.edgeParity`, `L488.edgeMark`, Z3 through length 10 for an A edge against a B edge, and all 10,923 closed words through length 14). An emitter that releases one quantum at each A event that happens while the B parity is odd therefore writes the order bit into the parity of the emitted number: ABAB and BABA give 1, AABB, ABBA and BBAA give 0, BAAB gives 2. The quanta are additive. The coupling is not fixed by the event type. It tells two parallel edges apart, which means it reads the B parity. Emitter and parity bit together are the four classical states of the table.

**Gate 1.** Every way to make Δ nonzero uses a two-state system that the two events act on without commuting, and either a tuned angle or a prepared superposition across the two parts. That is a parity register in another form. A mark of completion rather than of parity also needs the closure itself, which is the third bit of LAW-0487. The hypothesis of registerless completion is closed.

## Result 4. When the two parts are superselected, nothing marks completion

For half turns that are real rotations about perpendicular axes, ABAB is a full turn and $S=(-1)^{2j}$. Reading it inside the algebra needs integer and half-integer angular momentum in superposition. That is forbidden by the univalence rule of Wick, Wightman and Wigner. As rotations of any body the two half turns commute, so every orientation record is blind. Only spinors see the difference, and they see it as a phase. A record outside the algebra would have to turn through half the angle of the carrier, which no representation of the rotation group does. So for genuine rotations angular momentum conservation cannot mark completion either. The same holds when the on and off states of a probe differ by an electric charge.

The sign is still measurable as a relative phase between a branch that went through the closure and a branch that did not. The second branch is the supplied reference arm.

## What is and is not proved by machine

|Layer|Content|Count|
|---|---|---|
|Lean 4.19.0 with Mathlib|Controller link and gate, counts-only records, additive charges, single-edge count, two-branch ceiling, record for all words, boost and shift loop|31 declarations, 29 new, `move` and `order` restated from L487|
|Z3|Record step cases, small-size exclusions, commuting affine maps and matrices, ceilings, loop algebra, mark formulas, six count pairs, edge parity through length 10|61 unsat, 7 sat with pinned witnesses, 0 unknown|
|Exact enumeration|32,767 words through length 14, 10,923 closed words on the device, complete searches, dwell and edge counts|[machine.log](machine.log)|
|Numerical|Complex effects, mixed states, Bloch-vector record on 3,996 accepted random histories|[mathcheck.log](mathcheck.log)|
|Analytical only|Helstrom bound for general complex effects, the Schur argument, the superselection statements, the mapping to laboratories||
