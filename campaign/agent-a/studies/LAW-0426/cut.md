# Can an event be the first bridge?

## State the intervention before drawing the network

Choose a uniform classical bit X locally at A, after every preparation and independently of any state at B, including memories and controllers. Require a guess at B using only its accessible record by a specified deadline. Count all trials, treating silence by a fixed guess or an independent fair draw. The operational question is whether
$D=\tfrac12\|\rho_B^0-\rho_B^1\|_1>0$.
The best binary success is $(1+D)/2$. A nonzero value concerns this preparation, direction and observation. An absence of signal in one test is insufficient to establish a physical cut.

Three different meanings of an absent route must be separated.

1. **No occupied edge at launch.** The graph state contains no edge. Its evolution can still couple it to a connected graph.
2. **No chosen pair at launch.** The law can make contact with any of several candidates. A particular route need never be specified individually.
3. **No physical influence allowed across the separation.** The full dynamics, including changes to the graph, preserves separation. No fresh bit can then cross.

The first two are compatible with a genuine change of the graph state. Only the third excludes a latent joint interaction. A path in the graph of possible interactions differs from a working channel on a particular trial.

## The cut argument

For a classical event graph start with a disjoint union. Suppose every update reads a neighborhood inside one existing component, creates children with parents only there, and assigns new identifiers that do not silently merge distinct components. The receiver's local schedule and its observed stopping rule may use its own history and exogenous randomness independent of X. They cannot read a shared global queue changed by A. Couple two runs on identical randomness, including all prior common causes. Inductively the receiver sees identical histories. The proof allows arbitrary growth within each component. It also allows correlations from a shared past. A global rule that fuses nodes with coinciding names, or a race for a single global update slot whose timing B can read, has added joint dynamics.

For a trace-preserving local operation with Kraus operators $K_{xi}$ and receiver effect F, commutation yields

$$
\sum_i K_{xi}^\dagger F K_{xi}
=\left(\sum_i K_{xi}^\dagger K_{xi}\right)F=F.
$$

This is the [Lean cut identity](Work.lean). No product-state assumption appears. A pre-shared entangled state can change correlations measured later in a common lab. It cannot change this marginal. Iterating the argument in the Heisenberg picture works whenever the receiver's backward algebra stays local at each step. Equivalently a semicausal channel has a receiver marginal factoring through the earlier receiver state. Enlarge the receiver to include all local memory and condition the available operations appropriately. Testing only marginal channels with memory thrown away is insufficient.

* A postselected coincidence is a joint observation. If both parties hold the same fair random pad, keeping the trials where A's bit matches the pad gives B a perfect conditional guess. Its unconditional success is still one half. B needs the acceptance label to use the selected list.
* In relativistic local quantum field theory, compact spacelike-separated commuting operations give the cut identity. Timelike exchange through a field is a physical route even if net transported energy is zero. Check detector smearing, nonlocal measurement rules and regulator-induced commutator tails.
* In a short-range lattice theory, a finite Lieb–Robinson velocity generally gives a small tail beyond an effective cone, not exact zero at arbitrary finite distance. A genuinely disconnected interaction graph with only local terms has no cross path at any order. Include every mediator and the union of allowed interactions over time. Successive contacts can carry a bit without any simultaneous end-to-end route.
* Coherent control of the order of channels, teleportation and a wormhole protocol using a coupling of the two boundaries all require a resource across the relevant separation. A nonfactorizing constraint algebra needs a definition of the local interventions first. The proof does not assume a tensor factorization of quantum gravity.

## Constructive attempt without a preassigned recipient

Consider one sender and N candidate receivers. Initially no active link exists. Let $|x,\emptyset\rangle$ denote the empty configuration, and $|x,j\rangle$ the orthogonal configuration with one newly created sender–j edge, a sender-side tag j and a local record x at receiver j. The other receivers have blank records. For a classical input define the partial isometry

$$
W=\sum_{x=0,1}\frac{1}{\sqrt N}\sum_{j=1}^N |x,j\rangle\langle x,\emptyset|,
\qquad H=\hbar g(W+W^\dagger).
$$

The same law applies to either bit. It is invariant under renaming the receivers. There is no address code, occupied wire or additional controller specifying which j will be read. A single application of W is also an order-only isometric update, extendable to a unitary on the direct sum by exchanging its initial and image subspaces and leaving the rest fixed. That version supplies an update rule and no physical duration. In the Hamiltonian version the state after dimensionless action $S=gt$ is

$$
\cos S\,|x,\emptyset\rangle-i\sin S\,W|x,\emptyset\rangle.
$$

For a specified receiver, tracing out the orthogonal sender tags leaves an erasure with signal probability $\sin^2 S/N$. Its optimal success is $1/2+\sin^2 S/(2N)$. At the first complete transition, N=1 gives certainty and N=8 gives 9/16. At S=π the whole state has returned up to phase and the receiver has lost the signal. This example does not retain a record through closure. The [second construction](bounds.md) does. [Matrix replay](join.py) · [Results](join.log).

This Hamiltonian is Hermitian and time independent. Its total energy distribution is conserved. Degenerate bare records are allowed. A constant energy offset changes no statistics. Extending the operation linearly entangles superpositions of the two letters with the record. It does not copy an unknown quantum state.

**Where the first contact entered.** On the history before the jump, no sender–receiver adjacency was required. But W acts on a disconnected set of inputs. It defines which components are eligible to join, how records are written, and the total mixing norm g. The normalization $1/\sqrt N$ fixes one total strength rather than a fixed strength per pair. An infinite interchangeable set does not admit a normalized uniform single-recipient law. In a physical realization, the candidate list, fixed sector space and joint matrix element are substantive assumptions. A process may generate the first edge as an event while giving up locality relative to the old graph. It cannot claim the old graph both exhausts locality and allows this move.

Acyclic ordering of input and output does not establish compatibility with an independent relativistic metric. A first contact across externally certified spacelike supports would contradict the specified microcausal comparison. No such supports, spacelike signal or Lorentz-covariant joining law are derived here. A fixed laboratory can realize the same finite matrices with permitted contacts, at one site or within causal reach. It cannot use them to send a signal across a genuinely forbidden cut.
