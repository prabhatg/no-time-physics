# Can an unseen route and line price an extra metric parameter?

[Decision before tests](protocol.md) · [Exact cube calculation](cube.py) · [Results](cube.log)

## Mechanism before coordinates

The primitive is a local linear relation among incoming and outgoing complex amplitudes at a contact. Supply an undirected graph with identical ports. At vertex degree d require the output to preserve the uniform component and reverse every difference. The two orthogonal projectors are $P=\mathbf{1}\mathbf{1}^T/d$ and $I-P$, so the only such mixer is $2P-I$. This rule conserves squared norm. **Unitarity alone does not imply it.** An independent phase on differences would also conserve norm. The incidence relation and the reflection rule are assumptions. The same local map is the Kirchhoff law by continuity and current conservation.

Label every oriented traversal by a formal z. Multiply along a path, add amplitudes at a common output. No event has a coordinate, velocity, clock frequency or duration in this calculation. Degree n in a series counts traversals. Physically superposing histories with the same n, time-resolving different n or measuring phase as a function of frequency requires *extra* preparation and a readout prescription. A formal power series cannot distinguish earlier and later arrivals by itself. There is no premise of a synchronized universal update. Reordering evaluation of the path sum preserves it, without guaranteeing invariance to arbitrary changes in an actual launch schedule.

Partition the unitary junction and routing matrix into internal and external blocks $T,B,C,D$. Matching the internal fields gives

$$
H(z)=D+zC(I-zT)^{-1}B,\qquad H_n=CT^{n-1}B\quad (n\ge1).
$$

Because T is contractive, the series is well-defined inside the unit disc, or formally order by order. Do not treat a canceled pole as an externally visible line. The [mathematical review](math422.md) gives the inaccessible-mode argument.

## A local physical rival, constructed before the output

Take stationary lossless one-dimensional transmission lines routed in flat spacetime with signature −+++. Each has the same impedance, speed v ≤ c and arclength $L=v\tau$. Use passive Kirchhoff junctions. The incoming fields at any vertex satisfy exactly the same local equations. Propagation has Laplace factor $\exp(-s\tau)$ so the path coefficient at order n is exactly the delayed response at $n\tau$ for an isolated impulse. An arbitrary input waveform gives the convolution, including overlaps. On the real-frequency axis use the causal limiting prescription with $z=e^{i\omega\tau}$. This construction uses no readout lookup table. Each edge and each gate are counted on both sides. It applies to ideal stationary networks whose specified routes can be realized in the available region. Equal delay is at least as strong an assumption as a common marker read as a physical delay.

In operator language use J to identify corresponding directed modes. Locality gives $VJ=JU$, hence $V^nJ=JU^n$. Common input and output couplings then make the series coefficients identical. [Lean](Work.lean) checks the induction, the observed consequence and the three-port reduction. The metric implementation also fixes the coupling of its internal modes to a newly connected probe, provided the complete topology and that probe interaction are both specified. The data alone may fail to fix them.

This is a constructive ideal rival in the named class. It does not grant equal tube volume, bending loss, bandwidth, controller energy or stress cost to every abstract graph. The [physical audit](phys422.md) gives a finite-size counterexample. Both a clock and a ruler in a physical event apparatus must pay for actual hardware. Adding their cost to only the metric side would bias the comparison.

## A nontrivial regression witness

Use the binary cube, with vertices three-bit words and links flipping one bit. A bit label is a combinatorial choice. No coordinates are used to generate the path sum. One source at 000 prepares equal normalized outgoing amplitudes and each terminal probes the same normalized local pattern. Supply the graph, unit launch, degree-three junction law and one common delay from a one-edge specimen. Reserve 111 and the second nonexceptional positive phase from the calibration examples 001 and 011. These are exact internal consistency checks. No experimental outcomes were read.

If endpoints differ in k bits there are exactly k! shortest histories. At a shortest path one never immediately reverses. The two endpoint factors supply 1/3 and the intermediate contacts contribute 2/3. The exact leading amplitudes are

|Route|Degree|Amplitude|Squared projection|
|---|---:|---:|---:|
|000 → 001|1|1/3|1/9|
|000 → 011|2|4/9|16/81|
|000 → 111|3|8/9|64/81|

The code checks all 64 ordered vertex pairs by the 24-arc matrix and independent path counting. A cube of equal ideal lines predicts the last row without a third length adjustment. The guided path is $3L$ while the straight spatial chord in a regular embedding is $\sqrt{3}L$. The experiment has supplied no direct chord. The [folded-path control](phys422.md) even changes a two-link chord by a factor of two with every routed response unchanged. A free-space survey is a distinct instrument.

**Spectral check.** A Walsh function of weight k is an eigenvector of the vertex averaging operator with eigenvalue $1-2k/3$. On the metric graph, interpolate an edge of length L by the solution of the wave equation with its endpoint values. At phase θ each outgoing derivative is proportional to $(f_j-f_i\cos\theta)/\sin\theta$. Kirchhoff summation sets the neighbor average equal to $f_i\cos\theta$. For $0<\theta<\pi$ the two distinct lines thus have cosines ±1/3. Independently the event arc matrix has characteristic polynomial

$$
(u^2-1)^6 (3u^2-2u+3)^3(3u^2+2u+3)^3/729 .
$$

The visible positive phases in that band are $.3918265520\pi$ and $.6081734480\pi$. Their beat is $.2163468959\pi/\tau$ in angular units. The roots at ±1 require separate endpoint treatment and are excluded on both sides. A local vertex field can overlap both Walsh sectors. A spatially uniform drive need not. Measuring a beat requires coherence, a phase reference and bandwidth. These are network modes. **No new atomic transition was predicted**. A matter Hamiltonian, its energy scale and its selection rules are missing. Interpreting n as elapsed time would silently add a periodic reference.

**Checking the readout.** A snapshot projects a coherent state at a chosen order. A receiver that removes every arrival changes later states. At order five the snapshot probability at 111 is 1600/6561, the first-absorption probability is 256/6561 and the cumulative probability is 5440/6561. Remaining probability is 1121/6561. The script checks conservation at each order. An initial implementation used an outgoing index as the arrival index and placed first absorption at four. The three-edge control caught it. The corrected incoming-edge test asserts the degree-three value and parity at all checked even orders. A separate Python integer conversion was needed for symbolic matrix indices. No target was changed.

## Model comparison at the gate

The candidate advantage was that an independent third delay and second line should cost the rival a fit. The rival above computes both using the same rule. An unconstrained per-edge model is a sensitivity comparison, never the required opponent. In an ideal delay measurement only τ is identifiable. The Jacobian for (L,v) has rank one, with null variation $(\delta L,\delta v)\propto(L,v)$. In normalized phases and path ratios the common scale drops out. A continuous mixture weight interpolating identical origin kernels has zero score and Fisher rank zero.

Let both descriptions draw the same unknown device parameters from a common prior, including any unknown wiring. Give them identical initial state, transducers, imperfections and a common family of permissible interventions. At each step conditioned on the accessible history the local mode dynamics and readout kernel coincide. Multiplying those probabilities proves equality of full transcript laws for any adaptive protocol, including losses, settings and failed preparations. Integrating over the common prior and then conditioning on calibration preserves equality. Thus the matched **Bayes factor is exactly 1**, on support, without observing any target. Any test has power equal to its actual size. A prior assigning extra mass to unrelated, independently tuned line lengths can change a composite Bayes factor. It cannot demonstrate an unavoidable extra parameter of fundamental spacetime.

This result is conditional on the concrete copy and matched interventions. It says nothing about an event law that forces a response outside that physically accessible class. Identical means with different noise or different actuator responses would not suffice. The independent reviews and the [five-site challenge](fivecheck.md) delimit that claim.
