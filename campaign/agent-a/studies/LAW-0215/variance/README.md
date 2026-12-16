# Finite intensity does not control the neighborhood of a typical event

[Plan](plan.md) · [Palm inequalities in Lean](Palm.lean) · [Preferred-frame and Gram checks](witness.log) · [Exploratory null premise](null.md) · [Replay](replay.sh)

**Independent challenge.** The broad claim with stationary finite intensity and finite local row variance fails. What matters is occupancy conditional on an event, the Palm distribution. The counterexamples below use either a preferred frame or exact null relations. Neither is a homogeneous Poisson sprinkling. The second permits order-only identification of primitive null edges and the unit timelike shell, at the cost of infinite past access.

## A sufficient replacement hypothesis

Write k=√q for positive imaginary temporal momentum. At a typical retained event let τ be the minimum time depth of its weighted predecessors in a fixed bounded past cone, ∞ if none. Require Pr(τ≤r)≤Cr⁴. The bound need only hold at small r since C can be enlarged. It follows for a Poisson process at a typical point by bounding occupancy by mean count. Let V be total absolute weight in this cone with E V² finite. Assume the exterior sum converges absolutely in mean with damping at some fixed k₀. Its contribution at k≫k₀ is then exponentially small.

**Analytical reduction.** For Y=exp(−kτ/2), E Y³ ≤ 24C/(3k/2)⁴ by integrating Pr(τ≤r) against a exp(−ar), a=3k/2. Write K=128C/27. Both k² times the local absolute response deficit and k² times the change between k and √2k are at most D=k² E[VY²]. The latter follows because the difference of the two exponential kernels is bounded by the first. For any r>0,

    2rD ≤ r² E[V²Y] + K.

**Proved in Lean.** Palm.young integrates the square inequality. Palm.small proves E[V²Y]→0 by dominated convergence. Palm.incompatible excludes a strictly positive lower bound on D along any sequence with this convergence. Thus the deficit is o(1/q). The [positive gravity inequality](../../LAW-0214/layers.md) contradicts exact matching. For a finite pair with total scaled exterior error ≤e, matching requires D≥H(q)²/2−e. A finite lower bound on cost follows by taking r=K/L for any positive L≤H(q)²/2−e, giving E[V²Y]≥L²/K. For a higher occupancy exponent d>4 the same method gives the stronger k^(−d/2) bound on the deficit by Cauchy–Schwarz. No independence of weights and depths enters these bounds.

## Preferred-frame counterexample with no exact nulls

**Analytical with exact algebra.** Stationary Poisson parents of intensity λ each create one tagged child with time lag x>0 of density g(x)=4x/(1+x²)³ and spatial displacement uniform in the ball of radius x. The joint process has intensity 2λ. Half the typical points are children by equal intensity. Put weight 12(1−x²)/(1+x²) on the parent only at a child. Every row has absolute variation ≤12, and E V²=24 for the global row. Occupancy of a weighted past to depth r is [1−(1+r²)⁻²]/2, asymptotic to r². The mean signed lag density is

    a(x)=24x(1−x²)/(1+x²)⁴=Im[6/(1−ix)⁴]
        =∫₀^∞ s³ exp(−s) sin(sx) ds.

With contact 2 and the off-diagonal term subtracted, H(q)=2−∫a(x)exp(−kx)dx. At k>0 absolute integrability permits interchanging integrals. This gives H(q)=2−∫s⁴ exp(−s)/(s²+q) ds, exactly the target E[Tq/(T+q)] for T=s² and s exponentially distributed with mean one.

**Spatial falsifier.** At zero spatial momentum the derivative in |p|² of this response is ∫a(x)x² exp(−kx)dx/10 since the mean squared single spatial component in the ball is x²/5. For a covariant continuation it must instead be ∫a(x)x exp(−kx)dx/(2k). Z3 checks 24x−120x³≤a(x)≤24x. The first derivative minus the second, times k⁴, is at most −9.6+1440/k², strictly negative at k=16 by Arb. Thus exact temporal matching is inadequate. [Checks](witness.py). The process also assumes tags, externally prepared lag and geometry.

## Exploratory Lorentz-invariant control

**Analytical, using an external mean-value theorem.** In the integer Minkowski lattice with signature (+−−−), choose a Haar random orientation in the finite-volume quotient by its integral proper orthochronous Lorentz symmetries. Use an independent uniform shift modulo the oriented lattice. The shift gives stationary intensity one conditional on orientation by tiling. Its Palm orientation thus retains the same law. This is a random lattice with a global hidden orientation class, without a preferred frame in the law. The construction is not a factor of the Poisson process. See [Kelmer and Yu, Theorem 1.1, signature (3,1)](https://arxiv.org/pdf/2212.11035#page=3), using inverse group elements to switch quotient conventions.

Select the primitive past null displacements. For any depth T two distinct primitive null vectors of depths ≤T are in different directions. Their Lorentz product is a positive integer, forcing angular chord distance ≥√2/T. Hence at most one occurs below 1/√2, with O(1+T²) directions by spherical packing in general. All local row moments are finite for bounded weights. The cited first moment formula gives a positive constant times δ(t²−|x|²)dt d³x on the past sheet. Its damped integral, writing t for positive depth, is proportional to 2π∫t exp(−kt)dt=2π/q. Occupancy at small depth is proportional to T² since at most one primitive is then possible. This directly violates the proposed o(1/q) asymptote. The null contribution alone is not the full massive response.

See [the chamber proof and normalization](chamber.md) for the simpler three-point test, the orbit constants and the distinction between an event and a realization.

## Which quantities can the abstract order identify?

**Analytical for this particular lattice.** Use the entire inclusive causal past of a readout point. Exact lightlike comparability is part of the order. No finite-depth decision procedure is claimed.

1. A comparable pair is null iff its interval can be extended into the past through the pair as a chain interval of arbitrarily large cardinality. For a null pair the collinear primitive steps give these chains. To prove the converse reverse time and translate the first endpoint to zero. Suppose the next point q is timelike and [0,yⱼ] are chain intervals of diverging size containing q. By local finiteness, yⱼ⁰→∞ along a subsequence with spatial velocities tending to v, |v|≤1. For |v|<1, yⱼ eventually dominates any fixed future null integer r with r⁰>q⁰, incomparable with q. For |v|=1 choose such r with r⁰−r_space·v < q⁰−q_space·v. Then (yⱼ−r)²≥2yⱼ·(q−r)−q² tends to +∞ by yⱼ≥q, again a contradiction.
2. For the required approximation use a stereographic chart of the unit sphere with rational pole away from v. Rational v permits exact multiples. Otherwise approximate the two coordinates simultaneously by a/Q,b/Q with errors O(Q^(−3/2)) for unbounded Q. Indeed pigeonhole N²+1 fractional multiples in N² equal boxes, giving Q≤N² and errors at most 1/(QN). The denominators cannot stay bounded unless both coordinates are rational. Clearing the stereographic denominator gives integer null time Q²+a²+b²=O(Q²). Multiplying this by half the squared chord error gives O(1/Q). Thus the desired null vector exists.
3. Null covers are precisely primitive steps. Maximal lines of such steps in the accessible past extend infinitely backward. Say line B dominates A when each point on A has a strictly earlier point on B. For distinct lines with common future primitive direction v through p and q respectively, this holds iff v·q<v·p. For different future directions v,w it fails since w·(p−nv−q) becomes negative for large n, unchanged by further motion along B. Lines have the same direction iff some line dominates both, as parallel lines have arbitrarily low parallel translates.
4. For each parallel class, levels are lines with neither strict domination between distinct lines, plus equality. These are the integer values v·p. Every intervening level occurs by primitivity, since integer combinations of the signed coordinates of v generate all integers. To access a level below v·o for the readout o, shift its representative sufficiently far along −v, putting it in the past of o. Thus counting consecutive levels recovers v·(p−q). There is one line of each direction through each event in the accessible past.
5. A primitive step recovers the pairing with every other direction. Select four with nonsingular Gram matrix G. [Symbolic verification](witness.log) gives an example with determinant −4. For any displacement d, its four pairings b give d²=bᵀG⁻¹b. Hence the unit timelike shell is identifiable in lattice units. This argument assumes one pure lattice. Adding untagged extra points invalidates the chain classifier.

Duration and length in the lattice example are recoverable separately from ideal order up to common scale within the imposed lattice model. Momentum, scale, preparation and the comparison to a continuum propagator use background inputs. In the pair process both time and distance are supplied. A fundamental metric yielding identical records remains admissible throughout.
