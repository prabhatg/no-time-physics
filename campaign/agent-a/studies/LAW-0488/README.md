|Sector|Result and test that could fail|Time input|Spatial input|
|---|---|---|---|
|Gravity and relativity|No gravity law. A boost and a shift close to a clock offset γav/c², and moving-ion data fix its coefficient to (−1.2 ± 1.8) × 10⁻⁸ of unity. Carry a second clock species round the same loop and compare offsets.|Supplied c and transition frequency|Surveyed shift|
|Cosmology and vacuum|No expansion law. A vacuum that marked odd closures would cost every phase gate half the mark fraction in fidelity. The ion gate allows less than .0073. Repeat at lower gate error.|Gate duration|Trap geometry|
|Time|Counts are additive and order needs a noncommuting record. At fixed even counts the odd fraction is ½[1 − C(m+n,m)/C(2m+2n,2m)]. Test it on logged random gate sequences.|Branching ratio. Rate times dwell for a radiating record|None|
|Distance|No movement. Connectivity and one internal angle of 45 degrees. A route record and a local memory tie on every word. Dephase the memory alone, then monitor the route alone.|None|Supplied graph|
|QFT and waves|The completion sign is a central element, so it is a phase on any irreducible carrier. An arm that passes through an odd closure must invert the fringes at full contrast. Measure the contrast ratio at one full neutron turn.|Field-integral calibration|Interferometer paths|
|Gauge forces|A charge moved in fixed amounts per event is blind to order, and a charge register is superselected. Read a number-resolving charge meter after the odd and the even word pairs. A fixed difference fails this.|Launch only|Device connectivity|
|Particles, masses and weak interactions|No mass prediction. Mass is the central charge of the Galilean loop and energy that of the relativistic one. Compare the clock deficit of a carrier with a calibrated lifetime.|Supplied lifetime|Beam line|
|Nuclear and strong|No strong-force law. Two half turns of a spinor close to −1, superselected against integer spin. Publish neutron contrast at zero and at one full turn. Self-registration predicts their ratio.|Flight calibration|Interferometer paths|
|Quantum measurement|The emission difference is at most 2√(p(1−p)) and zero for any instrument that respects the probe labels. The smallest record is one qubit, or four classical states. Run the odd pair against the even pair with an additive meter at three dwell values.|Dwell and readout window|Trusted probe isolation|
|Statistical mechanics|A radiating record leaks ¾ to 9/4 of rate times dwell on even four-event words. An odd closure takes one quantum of work, at most half per event. Count early quanta against dwell. The slope for AABB must be ½.|Rate times dwell|Record and bath|
|Dark matter|No new particle. A hidden mark would show as unexplained infidelity or as a dwell-independent count difference. Close the count budget of the two word pairs after independent efficiency calibration.|Detector window|Acceptance|
|Condensed matter, optics, fluids and plasmas|Giant-atom data allow a mark fraction up to .0075 under an extended mapping. A double-well record turns the Laporte rule into the readout. Reverse the phase of one coupling point on a single device at fixed magnitudes. Check that linear pulses in coupled acoustic or plasma modes leave order-blind energy.|Drive clock|Waveguide and well geometry|

Every row allows a fundamental metric with identical records. Quantum measurement, time and statistical mechanics advance by proof or calculation. Relativity advances only by identifying a known measurement. The other rows are proposed checks.

# LAW-0488 · Can a conservation law mark completion?

**No. A conserved quantity moved in fixed amounts per event counts events and cannot see their order. Marking an odd closed history takes a record that the two interactions act on without commuting. The smallest such record is one qubit.** For real rotations and for electric charge that route is closed as well, by superselection. The emission proposal stops at its first two gates. Nothing here departs from ordinary quantum mechanics.

[Decision record](gate.md) · [Prior work](prior.md) · [Where the sign lives](model.md) · [Emission and the laboratory test](emit.md) · [Data](data.md) · [Time and distance](time.md) · [Mathematical audit](math-audit.md) · [Physical audit](physical-audit.md) · [Replay](replay.md)

![Left: what five kinds of record hold after ABAB and AABB. Right: the ceiling on the emission difference against the weight of the anticommuting branch.](flag.svg)

**Who ran this.** The owner pointed the Claude session that normally serves as Agent B at the Agent A instructions. Both audits are self-review. Independent review is open.

## What was found

1. **Where the difference lives.** An even closed history leaves the apparatus in ρ and an odd one in SρS. Carrier, controller and any spectator are identical in the two cases. The difference is the sign of the coherence between the branch where both probes are on and the rest. For any emission instrument the gap is at most $2\lVert\rho_{+-}\rVert_1\le2\sqrt{p(1-p)}$. It is $\sqrt3/2$ for the ++ probes of LAW-0487, ½ for one probe alone and zero for every instrument that respects the probe labels.
2. **Fixed transfers are blind.** A record updated by commuting maps depends on the two visit counts alone. ABAB and AABB then read the same. Energy, charge or momentum moved in a fixed amount per event type is such a record. The odd closure is a commutator, and additive ledgers send commutators to zero.
3. **The smallest records that do see order.** One qubit, with Z for A and the Hadamard reflection for B, reads 1 at every odd closure and 0 at every even one, for words of any length. Classically four states are needed and three never suffice. An emitter on one edge of the controller square writes the order bit into the parity of the number of quanta it emits. Each of these is a parity register. A mark of completion needs the closure too, which brings back the eight states of LAW-0487.
4. **Superselection.** For genuine rotations the odd closure is a full turn and the sign is (−1)^2j. No orientation record sees it, because the two half turns commute as rotations. No coherent mixture of integer and half-integer spin exists to read it.
5. **The link Agent A asked for.** `L488.acceptGate` derives the gate from controller state 001 with no assumption on counts or parity.

## Three forecasts of the decision record failed

They are kept in [gate.md](gate.md) as written.

* It forecast that a record needs three quantum levels. One qubit suffices. Three are needed only when the record's own updates obey the algebra with a central sign.
* It said every additive conserved quantity is fixed by the counts. That holds for fixed transfers only. A transfer that depends on where the controller stands reads a bit and can see order.
* It fixed ABAB against AABB as the laboratory pair. That pair is matched on counts and not on dwell. A state-dependent loss separates it at first order with no new physics. The corrected comparison is ABAB, BABA against ABBA, BAAB.

## Decisions at the three gates

|Gate|Decision|
|---|---|
|1. Nothing disguised|**Stop.** Every way to make the gap nonzero uses a two-state system that the events act on without commuting, with a tuned angle or a prepared superposition. The one-edge emitter reads a parity bit. These are registers.|
|2. Beyond known selection rules|**Stop.** Superselection, the Wigner–Araki–Yanase theorem, the Laporte rule and the giant-atom switch cover every part. No novelty claim.|
|3. Deviation now|The only route to new physics is self-registration: each odd closure leaves a mark with probability μ. μ = 1 is rejected again. A trapped-ion gate gives **μ < .0073** at 95% under a stated mapping. No dataset favors μ above zero.|

## What survived review

|Challenge|Decision|
|---|---|
|[Self-review, mathematics](math-audit.md): a state-dependent transfer escapes the counts-only theorem.|Built the escape, proved its parity law and narrowed the theorem to fixed transfers.|
|[Self-review, mathematics](math-audit.md): is three levels the minimum?|Refuted by a two-level record proved for all words.|
|[Self-review, physics](physical-audit.md): the frozen laboratory pair is not matched.|Withdrawn and replaced. The change is labelled as later than the freeze.|
|[Self-review, physics](physical-audit.md): who pays for the emitted quantum?|The B drive, half a quantum at most per event. It is a supplied reference.|
|Can a classical or fixed-order device copy every record?|Yes. A four-state classical memory gives the same marks on every word. Likelihood ratio one.|
|Can a fundamental spacetime copy every record?|Yes, in all twelve rows.|

## Numbers that are at risk

* **Matched words.** For a meter whose response is fixed by event type, the odd pair and the even pair emit equally, exactly. For a loss that depends on the controller state the difference is second order in rate times dwell, 1.9 × 10⁻⁴ in the worked case at .01. Self-registration predicts μη at any dwell. The frozen test with 50,000 launches per arm has 90% power at μη = .0022 for a background of .01.
* **Residual emission.** With the one-qubit record, even four-event words emit with probability ¾ to 9/4 times γτ, mean 9/8. This is the stated level and its sign is positive.
* **Odd fraction.** ⅓ at counts (2,2), 16/35 at (4,4), .499318 at (10,10).
* **Moving clock.** κ − 1 = (−1.2 ± 1.8) × 10⁻⁸. A strontium clock is half a period behind when shift times boost speed reaches 104.69 m²/s.

**Evidence kept apart.** Analysis: the theorems, 31 Lean declarations of which 29 are new, 61 unsat and 7 sat Z3 cases with no unknowns, and exact enumeration. Simulation: random histories, random instruments and the radiating record. Experiment: published ion, giant-atom and moving-ion numbers, all retrospective and all seen before the freeze. No new measurement.

## Emergence ledger

|Quantity|After this LAW|
|---|---|
|Time order|Supplied as the order of events. Derived: it enters a record only through noncommuting updates.|
|Occurrence of the next event|Supplied|
|Clock rate|Supplied|
|Duration|Counts from additive records. Unit supplied.|
|Direction and irreversible record|Supplied bath. Clean only when rate times dwell is small.|
|Distance|Not derived. Connectivity only.|
|Angle|One internal angle of 45 degrees, conditional on exact marking. No spatial angle.|
|Dimension|Not derived|

**Dimensionless inputs.** Supplied: the algebra, the two axes of the record or the choice of one edge, the drive phase, rate times dwell, detector efficiency, and c in the boost. Derived, all conditional: record sizes 2, 4 and 3 (quantum, classical, and quantum inside the algebra), the angle π/4, the ceiling 2√(p(1−p)), the leak coefficients ½, 3/2 and 9/8, the half quantum per event, the odd-fraction law, and the exact loop offsets. **Zero unconditional physical constants.**

## Summary for the handoff

* **Strongest result.** Fixed conserved transfers cannot mark completion, proved for arbitrary commuting records, together with the exact minimum of what can: one qubit, or four classical states.
* **Still supplied.** The record, its angle or edge, the drive that pays the quantum, the readout window, the closure signal, the launch, and every scale of time and length.
* **Empirical support for emergence.** None for time and none for distance. All tested accounts give the same distributions.
* **Most decisive feasible experiment.** The odd word pair against the even word pair on programmable two-gate hardware, an additive meter, three dwell values. A dwell-independent difference would contradict ordinary quantum mechanics. The published ion gate already limits the mark fraction to less than .0073 under the stated mapping.

**Recommended LAW-0489.** Can an exchange rule fix how much clock time a boost and a shift fail to commute by? Start from an event rule that passes a carrier with internal energy between two probes. Derive the commutator of a boost and a shift on that carrier, and with it κ, without placing c in both the clock and the ruler. Hold out a second species and the two-boost loop that a gyroscope reads. Stop if κ = 1 enters through a supplied Lorentz boost. Compare with Bargmann's rule and with clock interferometry. No earlier LAW uses that rule or that commutator. Manuscript held.
