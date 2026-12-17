# Three-point calibration fails even with every lag and every local derivative

[Protocol](plan.md) · [Cyclic search](search.py) · [Checks](check.log) · [Algebra](Deck.lean) · [Finite scores](score.log) · [Samples](samples.log) · [Quadrature](integral.log)

**Two translated ensembles on a periodic line match all ordered triple measurements on their initial jets. They give different future mean pressure.** This is an adversarial extension of the pair test. The exact nonuniqueness argument uses smooth solutions at small amplitude. A separate larger effect is numerical.

## Construction

Let the pitch be D and the period 24D. At z=0 put y=0 and p=y′ equal to a sum of disjoint bumps centered at occupied sites. Each is A exp(1−1/(1−u²)) for |u|<1 and zero otherwise, with u the displacement in units of D/8. Supply the common spatial metric, clock and signal speed. Translate the entire preparation uniformly. The occupancy words in cyclic order are

- a = 000001000010111110111101
- b = 000000010100111111101011

In either word Xᵢ, the sign 2Xᵢ−1 flips under i→i+12. Every odd sign product averages to zero. The counts of ordered occupied pairs at shifts 0 through 12 in either word are (12,7,8,7,6,7,6,5,6,5,4,5,0). The reverse shifts follow by symmetry. Expand a triple indicator in signs. Only constant and pair terms survive. [Enumeration](check.py) also directly compares all eight binary patterns at each of 576 lag pairs. Consecutive 1111 has three placements in a and four in b. This rules out both translation and reflection. A fourth-site coincidence is a discriminator.

Condition on the fractional cell offset of the translation. Each local jet depends on at most one occupancy bit and known offsets. This remains true for time derivatives from the local PDE. Thus any initial joint law at up to three arbitrary points coincides, including repeat points, conditional Laplacian data and local stress. A multi-point measurement resolving a larger neighborhood at each point would enlarge the information budget. The full ordered field would distinguish the words.

Use the scalar y″=yₓₓ+(y³−y⁷)/4 without drag. The line can be extended constantly in two other directions. For any smooth evolution, the initial domain of dependence of an event at z intersects bumps centered within z+D/8. For z<1.375D at most three centers enter. Even the complete single-site history up to that time has the same law. This equality is for the continuum. A dispersive stencil can leak earlier.

## Strict fourth-order separation

Take D=1, T=1.85 and A=10⁻⁶. Write K for the retarded one-dimensional operator integrating half the source over the past cone. Its sup norm is at most T²/2<2. Let v be the free wave for unit amplitude, half the integral of the initial velocity over the past interval. Since at most four centers contribute, 0≤v≤1/2. The Duhamel equation is y=Av+K(y³−y⁷)/4. A first-contact argument at |y|=A gives |y|≤A throughout, since A/2+A³<A. Set w₃=K(v³)/4. By the same bound and factoring the cubic,

    |y−Av| ≤ A³,
    |y−Av−A³w₃| ≤ (3+A²)A⁵/2 ≤ 2A⁵,
    |y²−A²v²−2A⁴vw₃| ≤ 3A⁶.

For the last step use the squared first residual plus 2Av times the second. The smooth local solution has bounded amplitude on this finite interval. The argument needs no long-time existence assumption.

Let δ denote b minus a for spatial averages. At T the A² coefficient cancels. Expand 2vw₃ into ordered products of four single-center free responses, one at (x,T), the other three inside K. All terms with repeated labels cancel by triple matching. By cone nesting every access lies inside the same four consecutive cells at most. For a given oriented consecutive block the integral coefficient is independent of position. There is one extra occupied block in b, and every coefficient is nonnegative. In particular take centers 0,1,2,3 and restrict x and the inner coordinate x′ to [1.45,1.55] and inner time s to [1.70,1.75]. Then |x−x′|≤T−s and all four full supports contribute at either point. Each single-center response is at least 1/32 using only |u|≤1/2 on which the bump exceeds 1/2. The 24 permutations give a lower bound on the extra coefficient of

    c = 2 × 24 × (1/4) × (1/2) × .10² × .05 × (1/32)⁴ / 24
      = 1/8388608000.

Thus δQ(T)≥c A⁴−6A⁶ for Q=mean y². In plateau units E=mean[16(p²+yₓ²)+(1−y⁴)²] is conserved and identical. By the [parent virial identity](../../LAW-0256/pressure.md), 3 mean P=E−4+4N+16Q″ where N=mean y⁸. Integrate against T−z and use Q(0)=Q′(0)=0. Since each N lies in [0,A⁸],

    δ∫₀ᵀ (T−z) mean P dz ≥ [16(cA⁴−6A⁶)−8A⁸]/3 > 6×10⁻³⁴.

This establishes nonuniqueness in exact arithmetic. The tiny bound gives no hardware claim. Neither the sign nor the magnitude must persist at finite amplitude.

## Finite stress test

The periodic [solver](wave.cpp) uses fourth-order space and a fourth-order composition of leapfrog updates. Step size D/(L sub) with L cells per pitch. Measure P=mean[16p²−(16/3)yₓ²−(1−y⁴)²] using the periodic integrated stencil for gradients, and report P/E. At L=192 and sub=5, four of six cases have a maximum sampled gap above .01, stable within .005 against L=96 at that sampled time. Both D=1 cases fail the size gate. For D=4,A=.25 at z=14.8 the two ratios are −.267051 and −.584776. The gap changes by .000057 or less on doubling L from 96 and by <10⁻⁸ on halving the last time step. They straddle −1/3. This is a momentary criterion in an anisotropic flat test, without an inflationary preparation.

[Scores](score.log) give relative energy drift, maximum pre-cone absolute ratio difference through 1.35D, unnormalized weighted pressure difference to 1.85D evaluated directly and via Q,N, maximum absolute ratio gap's time and values, gap there and at the fine peak time, and first sample straddling −1/3 (−1 absent). Samples are every .05D. Shift rows compare a translation by seven pitches at L=96. Pre-cone leakage reaches ~10⁻⁷ on the coarsest mesh. Drift at L=192,sub=5 stays below 1.5×10⁻⁸. The two integrated readings differed by >.003 at D=8. [After inspection](refine.md), quadrature every .0125D reduces the largest difference below 3×10⁻⁶. The D=8,A=.25 weighted result is negative, outside the small-amplitude proof.

Run bash replay.sh or bash replay.sh --skip-lean with parent dependencies. Eleven Lean results verify the sign algebra, cone nesting, residual decomposition and pressure implications. Five UNSAT and two SAT Z3 checks cover reduced finite claims. Arb at 128 and 192 bits checks the coefficient and positive lower bound, and numerical gates with ±10⁻⁹ stresses. The continuum arguments are analytical. The numerical trajectories have no interval enclosure. No empirical likelihood, fitted decay or abundance. Time and lengths retain background inputs, and a fundamental metric giving the same records remains allowed.
