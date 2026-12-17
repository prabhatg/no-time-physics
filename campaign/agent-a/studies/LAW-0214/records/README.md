# A clock reference, an unsynchronized arm and a detector with memory

[Plan](plan.md) · [Refinement](follow.md) · [Order control](controls.log) · [Arb envelopes](cover.log) · [Three probes](triple.log) · [Z3](test.log) · [Replay](replay.sh)

The [review of LAW-0212](https://github.com/prabhatg/no-time-physics/pull/462) asks how to detect a common shift of standards and how to distinguish pairwise independent detectors. **One external atomic transition and stationary visible order density suffice here for clock and arm ratios.** Separately, three probes distinguish the specified affine memory from independent outcomes with random erasure. A hidden veto can make the distinction practically disappear even with the same singles and pairs.

## One calibration, two independent tests

[Earlier phase records](../../LAW-0212/records/README.md) allow the physical target to shrink by .8 while both local splittings increase by 1.25. Scale the arm packet bandwidth likewise. This preserves every conditional phase probability. To expose that change, tag a reference causal diamond C between two events separated by a fixed number of cycles of a protected atomic transition held at rest. Treat the reference as duration one. Use the same c=1 light cone for the spatial unit. Count all strict events inside each interval. The generator uses a homogeneous 3+1 flat Poisson order with mean count πnS⁴/24 at proper chord S. The reader receives count totals and endpoint labels only, with no n, coordinates, velocities, gate widths or other clocks. The reference and timing tests can use independent fresh samples.

**Clock.** For a separate clock interval with count T the estimate is (T/C)^(1/4). This assumes inertial motion between the tags.

**Arm.** Use stationary endpoints on parallel worldlines. Give each two tags, A₀,A₁ and B₀,B₁. Their time widths t,u may differ and their centers differ by unknown offset d. Require each early tag timelike before the two late tags. Read A and B as the within-station counts and AB and BA as the two opposite cross counts. At mean counts,

    t=(A/C)^(1/4),   u=(B/C)^(1/4),   k=(t+u)/2,
    v=√(AB/C)=(k+d)²−L²,    w=√(BA/C)=(k−d)²−L².
    d=(v−w)/(4k),    L=√[k²+d²−(v+w)/2].

There is no station synchronization input. One cross interval would leave a continuous ambiguity. [Z3](test.py) checks uniqueness for both and a one-cross rival. The clock reading T is unused in L. Their errors share C.

**Numerical control.** [Sampling](controls.py) draws reference and clock counts directly from the Poisson marginal. For both arm alternatives it generates a coupled common sprinkling in an enclosing diamond of half-span 1.05 centered at t=0 and spatial coordinate .35. Half-slice radius r has density proportional to r³ by volume. The time sign is fair and the spatial point is uniform inside that ball. Endpoint cone tests give all four counts on that same sample. A has tags at ±.5, B at −.5 and .7. The shared early coordinate is hidden, and the formulas allow unequal early times. Targets and verdicts use the frozen setup.

| Reading | Baseline truth | Inferred | Shifted truth | Inferred |
|---|---:|---:|---:|---:|
| Duration | .707107 | .706776 | .565685 | .566230 |
| Arm | .700000 | .700208 | .560000 | .560424 |

**Certified bound with analytical reduction.** A Poisson mean μ has two-sided relative tail at ε=.04 bounded by 2 exp(−με²/(2+ε)), by applying the exponential Markov bound and the Poisson generating function. Union over the nine counts, with no independence needed, gives failure below 5.321×10⁻¹⁰. [Arb](cover.py) propagates this 4% envelope. Treating C as a different unknown in every ratio failed at the short arm (.849 to 1.133 multiplicative range). Factoring out C^(−1/4) once gives .9179 to 1.0792 there. In the shared case the printed offset extrema precede division by the common reference factor. Both clock and both arm estimates then lie within 10% of truth. The .8-shift and unshifted success bands are disjoint. This certificate concerns Poisson variation only.

**Rivals and cost.** Shrinking all target chords in one trial by .8 and raising its visible intensity by (5/4)⁴ preserves the full joint order law there. Thinning probabilities .4 and 125/128 suffice at the same true density. Global shifts also remain hidden if the reference itself drifts. Even with constant density, a clock moving out and back at speed .6 gives identical endpoints and .8 of the inertial duration. A station moving .14 inward then back between its tags at speed 7/30 reaches .56 mid-gate while preserving .7 endpoints and every observed diamond. The excursion uses the given coordinate width and changes that station's proper duration. Neither trajectory is visible to these endpoint-only readers. Velocity reversals idealize a drive and recoil. The four-diamond construction requires reliable external event tags, correlations of common events across detectors or access to the order, stable support and unchanging detection efficiency. The atomic phase law, geometry and stationarity remain supplied. A fundamental metric with these same records is allowed for both channels.

## Does three-shot agreement establish independent record formation?

Use the [long rest A cosine](../../LAW-0212/records/README.md) with m=641308975, prime P=2147483647, p=m/P. Fresh independent uniform residues generate three threshold tests per block. The affine detector instead reports plus when A+jB mod P is below m for j=0,1,2, using a fresh independent A,B each block. Each pair is uniform. Given two plus endpoints the middle passes just for endpoints of equal parity, because m<P/2. Thus the triple-plus probability is q=⌈m²/2⌉/P² against p³ independently. A quadratic detector using A+jB+j²C gives three independent residues by invertibility of the Vandermonde matrix modulo P.

**Numerical trials and certified tails.** Offer 10,569 reset blocks per model, each costing three probes, and erase the whole block independently with probability .2. Count triple plus over all offers, including every blank as zero. Select affine at 302 or more. [Counts](triple.log) are synthetic. At independent delivery the two exact binomial parameters are .8p³ and .8q. Arb sums consecutive PMF terms through 301. The false affine decision probability is 4.768×10⁻⁷, and the missed affine probability is 2.140×10⁻⁵ rounded. This experiment increases the number of fresh preparations relative to LAW-0212. It cannot be implemented by overlapping three-shot windows on its prior data.

| Model | Blank | Triple plus | Decision |
|---|---:|---:|---|
| Independent | 2,040 | 221 | Independent-compatible |
| Affine | 2,125 | 356 | Affine |
| Quadratic | 2,100 | 216 | Independent-compatible |

The affine model can be rejected even though all one- and two-shot statistics agree. The quadratic control shows that three shots still do not determine independence or longer-record entropy. These are conditional output laws under an imposed phase and analyzer. There is no new measurement postulate.

## A sharp efficiency threshold for hidden vetoes

**Exploratory, analytical with exact rational, Z3 and Arb certificates.** Allow each detector to see the completed triple before releasing any bits and to blank it according to its pattern. This costs buffering and access to the word. A causally prior herald would remove that resource. Assume blocks reset independently, equal known survival s and no visible intermediate record. In a common delivered distribution the surviving mass of each word cannot exceed either model's original probability. Summing these minima gives maximum common survival 1−4(q−p³)=.92816705. At .8 either can therefore imitate a single delivered law by scaling all minima down uniformly.

Demand additionally that each delivered single and pair keep the original conditional p and p². The surviving +++ and ++− masses must sum to s p². Their separate ceilings p³ and p²−q imply

    s ≤ R = 1−(q−p³)/p² = .7986327630…

At equality choose conditional triple probability p³/R. The per-word conditional probabilities in order of increasing number of plus bits are

    1−3p+3p²−t,    p−2p²+t,    p²−t,    t.

[Exact fractions](triple.py) check every constraint for t=p³/R, and further uniform erasure reaches smaller s. Z3 checks the full eight-cell feasibility test without assuming symmetric vetoes. The preliminary erroneous scratch expression for R failed the two-cell equality and was discarded before the refined test.

At s=.8 a common law requires absolute calibration drift at least (s−R)p²/s≈.0001524154 on the conditional pair probabilities. This is sharp even at unchanged singles. With exact controls the largest independent surviving triple probability is x=p³ and the smallest affine one is y=s p²−(p²−q). Both are attainable. The gap per attempt is only .0001219323.

For these two adverse distributions, the smaller directional relative entropy K over all eight words and the blank is below 9.869×10⁻⁷ nats per offer. By product additivity and Pinsker, worst-case decision error is at least (1−√(NK/2))/2. At 10,569 offers that exceeds **46.38%**. Even an optimal test needs at least 1,641,612 attempts for a 5% worst-case guarantee by this bound. Conversely a fresh midpoint test on triple counts at (x+y)/2 with independent blocks needs at most 41,942,383 attempts by the Bernoulli Chernoff bound exp(−N D(midpoint‖endpoint)) on each side. Both are bounds, not optimal sample sizes. A new control measurement of visibility or loss is essential before interpreting a small synthetic error as detector evidence.

Run bash replay.sh with the parent pinned environment. The scripts test Z3 feasibility, exact fractions, Arb tails and pseudorandom controls separately.
