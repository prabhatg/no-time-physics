# Can a thinned order remember its lattice?

[Forecast](plan.md) · [Lean](Lines.lean) · [Events](panel.py) · [Records](panel.csv) · [Tests](score.py) · [Scores](score.log) · [Replay](replay.sh)

**Analytical, with four Lean lemmas.** In the specific independent thinning model, the entire inclusive causal past of an event almost surely determines lattice intervals in integer units and the retention probability. Converting that probability to a physical unit still requires a supplied rate law and complete visibility. A finite reader using only interval counts has a separate test below. Neither result selects a microscopic law over a fundamental metric.

## Infinite-past inference under the model

Assume the latent set really is one translated Lorentz image of the integer lattice with a common positive spacing r, thinned independently with fixed probability h>0 conditional on r. No other points are mixed in. The order includes null comparisons. We may work in latent lattice coordinates to prove identifiability. The proposed order reconstruction does not get those coordinates. The [parent full-lattice proof](../../LAW-0215/variance/README.md) needs two repairs because sites, including intervening ones, can be absent.

**1. Recovering the null relation despite gaps.** A null pair has a chain interval that can be extended arbitrarily far into the past while remaining a chain, almost surely. On each integer null ray infinitely many sites are retained. These statements hold simultaneously on the countable set of lattice rays. Timelike pairs fail the extension test, even though a short thinned timelike interval may also be a chain.

To see why, reverse time about the later point. The first point is now 0 and the second is timelike q. Suppose chain intervals [0,y] containing q have unbounded sizes. Take a subsequence with y⁰ tending to infinity and spatial velocity tending to v, |v|≤1. A retained null vector w from 0 with w⁰>q⁰ cannot be comparable to q. If |v|<1 any fixed such w eventually belongs to [0,y], a contradiction. For |v|=1 it suffices that w⁰−v·w_space < q⁰−v·q_space. Indeed (y−w)² ≥ 2y·(q−w)−q² then becomes positive, with the dot on four-vectors denoting the Lorentz product. The direction v can be chosen after the thinning, so pointwise probability-one statements would be insufficient.

For every positive integer N cover the unit sphere by a net of mesh N⁻⁶ and cardinality ≤ C N¹⁸ using a three-dimensional grid. For each net direction choose a signed axis so stereographic coordinates u,v have absolute values ≤1. The direction in that chart is (2u,2v,1−u²−v²)/(1+u²+v²). Among the N²+1 fractional multiples of (u,v), two occupy the same box of the N by N grid. Subtract to get integers 1≤m≤N², a,b with |mu−a|, |mv−b|≤1/N. Take

    w = (a²+b²+m², 2am, 2bm, m²−a²−b²).

Lines.exactNull and Lines.defect check the null identity and the angular defect numerator 2[(mu−a)²+(mv−b)²]. Thus the net-direction defect is ≤4/N². Since w⁰≤9N⁴, perturbing the direction adds ≤9/N². Each of the N multiples from N+1 through 2N has time larger than N and defect ≤26/N. The probability any net direction misses all of its candidates is bounded by C N¹⁸(1−h)ᴺ by independence within each ray and the union bound. Lines.uniform proves the Borel–Cantelli conclusion from this cap, with the zero-index failure set taken empty. Hence eventually every direction has a retained witness, and we can choose one for the limit v. This applies simultaneously at all lattice origins by countability and conditionally for any h>0. The whole argument takes place in the future cone after reversal, so no data beyond the original past are needed.

**2. Recovering integer levels and primitive steps.** The maximal subsets whose distinct points are pairwise null-related are precisely the visible portions of null lines. Each has infinitely many points toward the past. For distinct lines A,B say B precedes A if every point on A has some earlier point on B. For parallel lines of primitive future direction v, through p and q respectively, this means v·q<v·p. One direction follows by sending the point on B arbitrarily far back, the other by nonnegativity of v paired with a future displacement, with equality only along v. For nonparallel directions v,w the quantity w·(p−nv−q) eventually becomes negative, unchanged by moving q along w. Thus distinct lines are parallel exactly when a third line precedes both.

Within each parallel class, distinct incomparable lines lie on the same integer level v·p. All consecutive levels below the readout occur. The signed components of primitive v generate all integers. Each line on a strictly lower level enters the past arbitrarily deeply, and has infinitely many retained points there. Counting levels between two lines through events recovers their signed pairing difference. This step counts levels across **all** parallel lines. A single retained ray misses sites.

For distinct primitive directions v,w, take the minimum positive w-level change over ordered pairs on a v-line. This recovers w·v because some adjacent lattice pair survives almost surely by independent disjoint pair trials. The diagonal pairings vanish. Choose four directions with nonsingular recovered Gram matrix G. Such a quadruple exists by taking the two opposite x directions and positive y,z directions. For any event displacement the vector b of four level differences determines the square bᵀG⁻¹b in lattice units. Lines.metric checks the explicit axis version. These statements use order invariants of an infinite structure and do not assert a finite stopping algorithm.

Finally w-level differences divided by w·v recover the integer separations along a retained v-line. The ratio of retained sites to integer span tends to h by the strong law on each line, simultaneously on all countably many lines. Under the supplied h=r²/(1+r²), this determines r in the units implicit in that formula. The marked sign and color correlations of the propagation experiment remain unavailable. If independent visibility is unknown, r=1 and r=2 with respective visibility 1 and 5/8 both produce net retention 1/2. Couple the two net masks identically and double every physical separation. Even the infinite unmarked orders agree. [Z3](score.log) checks this rival and the injectivity with complete visibility. Comparing conditional configurations does not assert equality of the full prior on spacings.

## Finite clock and arm controls

**Analytical mean and numerical checks.** Condition on r=1 and two fixed orientations of the latent lattice relative to the apparatus. The second orientation uses a boost of speed 3/5 along the arm. These fixed orientations are controlled settings, with no Haar sampling claim. At any fixed orientation and spacing, integration over a uniform translation modulo the lattice tiles the spacetime integral once. Independent retention therefore gives expected interior count hπτ⁴/(24r⁴) between external tags with chord τ. A tag is a detector endpoint, distinct from a retained event selected using Palm sampling. This calculation averages over the random phase of the lattice relative to the tags.

Use separate acquisitions for the five tag types, assuming identical spacings, geometry, phase distribution and detection. The reader gets only the causal counts labeled by tag type. Write C,A,B,U,V for the fourth roots of their sample means. The time estimator C/A compares a moving chord with station A. For the length infer

    k=(A+B)/2,   d=(U²−V²)/(4k),   arm/k=√(k²+d²−(U²+V²)/2)/k.

Here d is the difference of the station midpoint times. It need not be supplied to the reader. The arm estimator never uses C. The two ratios share A, so their sampling errors can be correlated. The underlying geometry is two static parallel stations with unsynchronized tags, common visibility, dimension four and light speed one. The algebra is checked by Z3 with both cross chords and with AB only. Removing BA permits an alternative positive arm. Interpolating motion between tags is not constrained.

| Phase and T | Boost speed | C/A | Arm/k |
|---|---:|---:|---:|
| Continuum target | either | .707107 | .636364 |
| Random, 4 | 0 | .706404 | .636604 |
| Random, 4 | 3/5 | .710081 | .639305 |
| Random, 32 | 0 | .707131 | .636364 |
| Random, 32 | 3/5 | .707020 | .636445 |
| Aligned, 4 | 0 | .738767 | .653500 |
| Aligned, 4 | 3/5 | .789690 | .653227 |

The phase-aligned cases fix the lower endpoint at a lattice site in each acquisition and use exact mean retained counts there. At T=4 the boosted clock fails by 11.68%. Randomized T=32 passes both 5% tests. At that boosted setting the standard errors estimated from 16 blocks are .000070 and .000099. The [log](score.log) includes T=8,16 and all phase-mean discrepancies. At T=4 the randomized boosted trials retain all 121 zero observations among 1280 counts. The conditional score uses synthetic repeats. One global lattice does not give independent phases for free.

The generator uses an 18-bit phase grid and exact integer cone comparisons. A pre-score capacity check rejected the initial 24-bit choice for 64-bit arithmetic. The revised bound guards signed squares and direct enumeration checks the first T=4 cases. The phase discretization and sampling errors are not interval-certified. Coordinate geometry, boosts, tag preparation, repeated access to comparably distributed samples and any physical units belong to the apparatus. A fundamental metric reproducing the records remains possible.

Use bash replay.sh with the parent Lean, Mathlib and Python environment.
