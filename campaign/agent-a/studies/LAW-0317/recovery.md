# When can a join forget the branch?

## A closed update with no duration parameter

A cover is a direct relation of the order with no event in between. In the first design every cover carries at least one independent port. A port is a finite quantum system of dimension d greater than one. A vertex must send all input states, including states entangled with other regions, onto the full outgoing space. It may mix only states with equal total charge and light-cone momenta. Every extra wire is counted. Source and detector are explicit boundaries.

**Proved in [Lean](Ports.lean).** A linear isometric equivalence at dimensions $d^k,d^l$ forces $k=l$. Infinite integer flux does not bypass the constraint if the flux energy is preserved. The configurations of energy one for $\sum_i n_i^2$ are exactly a position and a sign. The spike equivalence and restriction of any energy-preserving bijection therefore force $2k=2l$. Analytically, the corresponding eigenspaces also obstruct unitaries intertwining the energy on the Hilbert spaces. Tensor maps on distinct factors commute in the sense of the commuting square even if dimensions change. Incomparable events cannot share an incident directed cover, so two schedules differ by swaps of such maps. This uses independent factors. LAW-0316 gates could both touch the same predecessor.

## Capacity with no reservoir

**Analytical result.** For a finite order with one source and one sink, let W be the maximum number of covers leaving a past-closed set. W is the minimum number of complete path ports needed to give every edge positive integer multiplicity and conserve port count at every interior vertex. Order the edges by e preceding f when the head of e is at or before the tail of f. A crossing set is an antichain. Conversely the past closure of all tails of an antichain contains none of its heads. Dilworth's chain partition then gives W chains. Extend each chain to a source-to-sink path by filling gaps. Repetition of a cover across paths is allowed. Each path crosses each nontrivial past cut once. This proves both bounds. Equal multiplicities give equal sectors for identical port alphabets. The construction sees the future and can break relabeling symmetry.

**Exact checks.** [Closure network](capacity.py) compared with [matching, ideal and automorphism enumeration](independent.py) on all 720 relative permutations of six interior events plus two tips. Mean W is 4.0125, range 1–9, with 38 orders balanced at one port per edge. Requiring equal weights on symmetry orbits raises the minimum from 3 to 6 on 213654 and 321465. A hub with two equivalent inputs and three equivalent outputs needs a common multiple. A stronger issue appears on 419 orders in [the bare swap test](symmetry.py). An automorphism fixing a vertex moves one side of its incidence set while leaving the other fixed pointwise. With only bare label swaps on links an equivariant injective map would identify distinct states. Internal transforming labels evade the premise. No finite input budget fixed before an unrestricted future split can cover all continuations.

For $N=2m$ points sorted by one null coordinate, the middle cut has expected size
$$
\sum_{i=1}^m\sum_{j=m+1}^{2m}\frac1{j-i+1}
 +2\sum_{j=m+1}^{2m}\frac1j
=(N+3)H_N-(N+4)H_m.
$$
The first probability is adjacency in increasing order among intervening ranks including both endpoints. The second counts source and sink records. Thus $E[W]\ge N\log 2-O(\log N)$. [Exact sums](capacity.log) through N=8 and [80 independent hosts per size](clock.log) check the scaling. At N=512 mean W/N is 1.0884 ± .0052. This is a lower bound on the resource of this architecture. It gives no universal spacetime entropy law.

## From isometric splitting to recovery

**Proved in [Lean](Recovery.lean).** Let V be an isometry preparing an allowed subspace of a larger space. Let U be an intervening isometry. A coherent join uses the adjoint of V. For $y=UVx$,
$$
\|x\|^2-\|V^*y\|^2=\|y-VV^*y\|^2.
$$
Recovery has unit probability precisely when the right side vanishes. It need not restore the original logical state. A unitary rotation inside the allowed subspace can remain. For a general rectangular map with kernel, multiplying by a scalar cannot make it injective ([Ports.scalar_repair](Ports.lean)). A state-specific rescaling would condition on a successful outcome.

There is a further constraint even within **one fixed charge**. Consider one excitation on any finite set of arms. Require a nonzero allowed subspace invariant under all arm swaps and independent local π phase shifts. Then it is the entire one-excitation space. Subtracting a sign-flipped state isolates any one occupied coordinate. Swaps generate every other coordinate. [Recovery.full_space](Recovery.lean) checks this argument over the real or complex scalars. Hence a symmetry-respecting proper subspace cannot be exactly recoverable for all those phases by an adjoint join. The premise is physical control of a relative phase, such as a loop holonomy. A gauge transformation of the state and apparatus together is not a phase experiment. Correlated phases or extra memory can evade this result.

**Exploratory discriminator.** [A three-state split and join](rescue.py) sends vacuum to vacuum and each signed charge to the equal superposition of the two placements. Put a physical phase φ on one arm and allow a marker overlap η. The charged success probability is $(1+\eta\cos\phi)/2$ while vacuum always succeeds. With no marking it is one for common phase, one half at a relative quarter turn and zero at a half turn. No common scalar repairs vacuum and charge simultaneously. Charge missing from the successful branch is carried by an orthogonal output in the complete channel. Its binary entropy for a definite incident charge ranges from zero to one bit at fixed arm count. The nine-dimensional two-arm completion includes the other charge sectors. See [results](rescue.log). The complete map is trace-preserving. The history restricted to one outcome can be exactly normalized on the prepared subspace when the phase is common.

An experimental test would encode a single excitation across two simulator arms and separately count returns, orthogonal outputs and total charge while inserting an independently calibrated loop phase. Another test changes the order of two disjoint gates on an entangled state. Leakage into the second output distinguishes loss from a physical record. Neither test by itself distinguishes a fundamental metric.
