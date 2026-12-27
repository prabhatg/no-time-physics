# Independent tests of emergent time and emergent distance

[Decision record, section 6](gate.md) · [Counts and loops](machine.log) · [Clock data](data.md) · [Lean](Work.lean)

The emission proposal stopped at gates 1 and 2. This note pursues what the same theorem says about time and about distance, separately. Neither test relies on the other.

## Time

**Order and duration are recorded by different things.** A record with commuting updates holds the visit counts. Counts are durations in units of events. Such a record holds nothing about which event came first. Order enters a record only through updates that fail to commute ([Result 1 and Result 3](model.md)). So the six notions separate as follows in this model.

|Notion|Status after this LAW|
|---|---|
|Causal precedence of two event types|Recordable only by a noncommuting record. Otherwise not a fact in any record.|
|Occurrence of the next event|Supplied. The launch and the two competing transitions of LAW-0487 are inputs.|
|Clock rate|Supplied. No rate in physical units follows.|
|Duration|Counts from additive records. A physical unit is supplied.|
|Direction|Supplied by the bath that takes the emitted quantum.|
|Irreversible recording|Needs the emitter and its bath. The mark is clean only if rate times dwell is small during the history.|

**A count law with no clock in it.** An observer who sees only additive records of a closed history knows the two counts 2m and 2n. Every arrangement with those counts is equally likely whenever the two event types compete with a fixed branching ratio, whatever the waiting times, provided no stopping rule has read the parity. The fraction of arrangements with odd order parity is

$$P(\text{odd}\mid 2m,2n)=\frac12\left[1-\binom{m+n}{m}\Big/\binom{2m+2n}{2m}\right].$$

Brute force confirms it for all 45 count pairs through length 16, and an independent recurrence for all 496 pairs through length 60. It gives 1/3 at (2,2), 2/5 at (2,4), 16/35 at (4,4) and .499318 at (10,10). The best guess of completion from additive records beats a coin by $\tfrac12\binom{m+n}{m}/\binom{2m+2n}{2m}$, which is 6.7 × 10⁻⁷ at (20,20). Changing the launch spacing or the common hazard changes none of these numbers. Only the branching ratio and the allowed words matter. This is combinatorics of ordinary records. A fundamental time gives the same counts, so the likelihood ratio is one and no test has power above its size.

**Time still present.** The coherent version uses a Hamiltonian. The radiating record uses the product of a rate and a dwell. The readout uses a window opened after the last event. Each is a supplied time.

### Which kinematic operations leave an order record?

Apply the theorem to a boost by v and a shift by a, there and back. In special relativity the loop is an exact translation in time and space (`L488.boostLoopTime`, `L488.boostLoopSpace`, with $g=\gamma$ and $w=v/c^2$):

$$\delta t=-\gamma\,\frac{av}{c^2},\qquad \delta x=-(\gamma-1)\,a .$$

The commutator of a boost and a shift is therefore energy over c². It is not central. A system in a superposition of two energies picks up a relative phase $\Delta E\,\gamma av/(\hbar c^2)$. That system is a clock, and the phase is its reading. In the Galilean limit the loop returns every event exactly (`L488.galileiLoop`) and leaves only the central phase $mav/\hbar$ (`L488.massPhase`). By Result 2 a central phase is visible only across sectors, and Bargmann's rule superselects mass. So in Galilean kinematics no record of the order of a boost and a shift exists, and time is absolute. In special relativity the record exists and it is clock time. Bargmann's superselection rule and the relativity of simultaneity are the two sides of one commutator. [Greenberger](https://doi.org/10.1103/PhysRevLett.87.100405) and [Giulini](https://arxiv.org/abs/quant-ph/9508002) made this point. It is known physics.

One number separates the two cases. Define κ as the observed fraction of the relativistic clock deficit, so κ = 0 is Galilean and κ = 1 is special relativity. The moving-ion measurement in [data.md](data.md) gives

$$\kappa-1=(-1.2\pm1.8)\times10^{-8}.$$

A strontium optical clock reaches half a period of offset when $av=c^2/2\nu=104.69$ m²/s. Ten metres at ten metres per second gives 1.11 fs against the half period of 1.16 fs.

**What this does and does not show.** Nature has a readable order record for boosts and shifts, and independently built clocks agree on it because what they read is a commutator of the operations done to them. Each clock contributes only its own gap. The data fix κ to 2 parts in 10⁸. An emergent account and a fundamental spacetime both set κ = 1 by supplying c in the boost. Their likelihood ratio is one. The account would earn evidence only by deriving κ from an exchange rule that does not already contain c in both the clock and the ruler. That is the recommended next LAW.

The same table for the other kinematic pairs, stated without new evidence:

|Pair|Loop closes to|Record|Readable?|
|---|---|---|---|
|Boost and shift|Energy / c²|Clock|Yes. Galilean limit: mass, superselected|
|Two boosts|Rotation / c²|Gyroscope|Yes. Galilean limit: nothing|
|Two half turns|Full turn, $(-1)^{2j}$|Integer with half-integer spin|No. Superselected|
|Two shifts in a field|Charge times flux|Charge superposition|No. Only between two paths of one charge|

## Distance

The mechanism supplies connectivity and one internal angle. It supplies nothing else.

|Quantity|What this LAW has|
|---|---|
|Graph connectivity|The controller is the eight-cycle of LAW-0487. The smallest record that holds order parity moves on a path of four states, from start to mark in three events (B, A, B). A fourth event closes the word.|
|Propagation speed|None|
|Angle|One internal angle, 45 degrees between the record's two axes, fixed by exact marking. A mistuning ε in the plane angle gives a false reading $\sin^2(4\varepsilon j)$ on even words of index j. No spatial angle.|
|Spatial dimension|None|
|Length scale|None|

**Route against local memory.** The order bit can be held in a route, as the sheet of the lifted cycle in LAW-0487, or in a local memory, as the one-qubit record. The two give identical marks for every word of every length (`L488.registerAccept`, `L488.registerIdle`, and the complete search in [machine.log](machine.log)). A classical four-state record agrees with both. All closure records coincide. The likelihood ratio between a route account and a memory account is one. Only an intervention on one of them separately can tell them apart: dephase the memory qubit and the mark is lost while the route is untouched, or monitor the route and the gate keeps its sign while the memory still reads correctly. That intervention identifies where the bit is stored. It does not define an interval, because nothing here assigns the route a length.

**Second probe.** The classical four-state record came from a separate complete search. It marks the same closures as the qubit record on every word. Agreement is forced by the event group. It is not evidence for a shared metric.

**Verdict.** Ordinary spacetime, fundamental time with emergent distance, relational clocks on a supplied geometry and joint emergence give the same distributions for every record in this study. Likelihood ratio one throughout. Neither emergence hypothesis gained empirical support.
