# What is lost when the final order is the entire quantum record?

[Forecast after B #651](review-plan.md) · [Support attack](support.md) · [Rival](escape.md) · [Growth calculation](closing.py) · [Exact results](closing.log) · [Lean](Closing.lean) · [Triplet test](triples.md)

## The question and its scope

The [306 rank-one failure](../LAW-0306/growth.md) applies to one scalar sum over all histories. Agent B proposed giving histories ending at different final unlabelled orders orthogonal vectors. Here we ask which geometries such growth can actually produce. The restrictions are substantive.

* Each birth adds one maximal event with an arbitrary downset as past. Isomorphism classes of n-event orders form an orthonormal basis. No hidden memory distinguishes ways of reaching the same order.
* For a representative P and downset S use a complex amplitude $w(P,S)$ invariant under isomorphisms of marked parents. Sum all choices giving the same child class Q to obtain $U_{QP}$. A single such matrix acts at each size. We use the counting inner product on the classes.
* Demand column orthonormality on reachable parents. For the full constructions we require it on all parents. A matrix may be rectangular.
* First require products along natural histories of the same final order to agree, including zeros. We then weaken this to equality of **support** alone. Requiring only final probabilities to be invariant under renaming is weaker still.

These assumptions are stronger than no signalling, normalization along one initial trajectory, or symmetry of a final unlabeled observable.

## Closing and cylinder consistency

For an event E (a collection of natural histories at a fixed depth) let $v_E(Q)=\sum_{h\in E,\,[h]=Q} A_h$ where $A_h$ is its product of step amplitudes. Define $D(E,F)=\sum_Q v_E(Q)\overline{v_F(Q)}$. Every finite matrix of such values is positive semidefinite since its quadratic form is a squared norm. The rank on fine histories equals the number of classes with at least one nonzero individual product. Distinct classes have orthogonal support and every supported class contributes one rank, even if its total amplitude cancels.

Extend a past event by summing over every next birth. The vector becomes $Uv_E$. Thus $U^\dagger U=I$ suffices for restriction of D, including its off-diagonal terms, and is necessary on the span of accessible vectors if every such cylinder is tested. It preserves normalization from the empty order. Dividing the final state by a different number at every depth does not generally preserve these inner products. Sibling amplitudes summing to one is a separate scalar constraint.

Closing.positive proves the absorbed-weight quadratic-form step. Closing.cylinders proves the full finite matrix summation over a characteristic-zero field, with B and y specialized to conjugate entries. The arguments concern finite depths and consistent cylinders, without assuming countable additivity on infinite histories.

## Why the simplest growth laws fail

For a precursor S of size s with m maxima in an n-event parent, complex transitive percolation uses $p^m(1-p)^{n-s}$. For the signed rule use $1+\alpha(3m-4d)$ divided by the sibling sum, where d counts members with exactly one successor inside S. The repaired subset rule of 306 weights each marked j-subset by $1+ij$ before taking its past closure and normalizes by $2^n(1+in/2)$.

At size two, the antichain and the chain have precisely one common three-event child, an edge and an isolated point. The percolation column entries there are $2p(1-p)$ and $(1-p)^2$. Orthogonality forces p=0 or 1. For those endpoints all parents append an isolated point or a greatest point respectively, both injective maps. If p is fixed and nontrivial, both size-two parents are reachable. For the normalized signed rule the two numerators are $2(1+3\alpha)$ and 1. Setting the first to zero also kills the antichain sibling denominator $1+2(1+3\alpha)+(1+6\alpha)$. Hence no complex α gives a well-defined full isometry in this family. The subset rule already has squared norm 3/5 after the second birth. The algebraic implications are in Closing.uniqueOverlap, percolation and signed. Conjugation cannot change whether a factor vanishes.

**Exact checks.** We generated all predecessor masks including transitive closure. Adjacent swaps of incomparable births generate the natural labellings of each class. Indeed any chosen first minimal element can move to the front, and the argument repeats on the remainder. No floating graph comparison is used. For $p=(1+i)/2$ the first three nontrivial rows independently reproduce [B's values](https://github.com/prabhatg/no-time-physics/pull/651).

| Size | Natural histories | Percolation rank | Percolation D(Ω,Ω) | Nonorthogonal column pairs | Layer rank | Classes with two spacelike chains | Among layers |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 1 | 0 | 2 | 0 | 0 |
| 3 | 7 | 5 | 7/4 | 1 | 4 | 0 | 0 |
| 4 | 40 | 16 | 3 | 6 | 8 | 1 | 0 |
| 5 | 357 | 63 | 769/128 | 39 | 16 | 10 | 0 |
| 6 | 4,824 | 318 | 206219/16384 | 284 | 32 | 101 | 0 |

The signed run at α=i/3 also changes some history products by size three. The subset repair preserves them but has 284 nonorthogonal column pairs in the last step. The layered construction below has zero failures of column norm, orthogonality or relabelling on the same grid.

## Rigidity theorem

**Under the four conditions above every reachable order is an ordinal sum of antichains.** All events in one layer precede every event in each later layer. This is a result about the specified class of models. [Gudder's shell-sequence geometry](https://arxiv.org/abs/1311.3912) and [binary isometric dynamics](https://arxiv.org/abs/1409.3770) are prior work. Our question runs in the reverse direction, starting from all finite orders and asking when this restriction follows. We make no priority claim.

### Proof for invariant complex products

On reachable parents fix the common history phase as the phase of each class basis vector. Every individual nonzero transition then has nonnegative real matrix element in the rephased bases. For a reachable parent all paths are nonzero by hypothesis, and following a nonzero transition makes its child reachable. Hence the rephased columns are nonnegative and orthogonal. They have disjoint support (Closing.phaseAligned). Each reachable order has a unique preceding class. Every downset can be taken first by a linear extension. All those extensions are supported. Recursing backwards, all ideals of the same size inside a reachable order must be isomorphic.

Write d(x) for the number of strict predecessors. Given incomparable x,y, take the union D of their two strict pasts. Both $D\cup\{x\}$ and $D\cup\{y\}$ are ideals with the same number of events. Counting their internal strict relations gives $d(x)=d(y)$. Conversely a strict precedence increases d. Therefore

$$x\prec y\quad\Longleftrightarrow\quad d(x)<d(y).$$

**Lean** Closing.idealLayers proves this implication for a finite strict transitive relation from the weaker premise that same-size ideals have equal counts of internal relations. Counting by later endpoint is legitimate because ideals contain the full past. The reduction from the growth assumptions to the premise is the written argument above.

### Stronger proof using only invariant support

Suppose Q is a first reachable nonlayered order. Every maximal deletion must be reachable by invariance of allowed histories, hence layered. A nonlayered order contains an induced three-point pattern $x<y$ with z incomparable to both. Otherwise incomparability, including equality, is transitive and its classes are totally ordered with a consistent orientation. Any maximal element outside the triple could be deleted leaving the obstruction. A unique maximal element would be greatest in a finite order, and adjoining it to its layered deletion preserves layering. The maxima must therefore be precisely y and z.

Remove both to obtain the nonempty layered D. Each parent is obtained from D by one of just two layered additions, enlarging its top layer or starting a new singleton above D. Equal choices would give a layered Q. Thus the two parents differ. **They have only one common child class**, even if other classes are allowed. In any common child the two distinct last births must be incomparable maxima. Deleting both again recovers D since deleting any maximum of either parent gives D. Their precursor sets in D are forced, one all of D, the other all except its top layer. Gluing them gives Q uniquely.

One transition has a unique precursor. The other has j+1 equivalent choices of the singled-out top twin if D has top size j. These amplitudes are equal by parent automorphism covariance. They cannot cancel. Thus the inner product of the two parent columns has one nonzero term, contradicting orthogonality. No assumption on relative phases of inequivalent paths enters. The finite enumeration finds 1,2,4,8 first possible defects at sizes 3 through 6 and verifies uniqueness of the common child and the precursor orbits. The combinatorial induction is written mathematics with these exhaustive small checks. Lean proves the unique-overlap and equal-term implications.

The caveat is essential. Opposite amplitudes on two indistinguishable twins could cancel an aggregated class transition. A hidden register, a different closing inner product or loss of support covariance also falls outside this proof.

### Robustness and a failure of approximate reasoning

At the first exceptional size n let all distinct column overlaps be bounded by ε. At an exceptional child the two magnitudes a,b obey $ab\le\epsilon$. Assume **equal labelled probabilities**, so that incoming parent magnitudes x,y give $by=kax$ for $k=j+1$, with k in [2,n−1]. Each layered parent has one natural history up to its identical twins. The child magnitude is at most $r=ax+by$. Thus
$$kr^2=(k+1)^2abxy,\qquad r^2\le\frac{(k+1)^2}{2k}\epsilon(x^2+y^2).$$
Distinct lower orders D use disjoint parent pairs. A normalized incoming vector gives total squared amplitude on first defects at most $n^2\epsilon/[2(n-1)]$ before any renormalization (Closing.factor and robust). This is a first-failure bound, without cumulative control over many defective steps.

Support equality alone admits a discontinuity. Send the chain entirely to the forbidden triple, the antichain there with amplitude $t=(1-iN)/(1+N^2)$ split equally over its two twin precursors, and its remainder $1-t$ to the three-antichain. Both columns have unit norm and unit scalar sum. Start with p and its conjugate on the two parents. At N=10,000 the column overlap is below .0001 but the raw exceptional mass is 50010001/100000001. This rival is only approximately isometric and violates equal labelled probabilities. The nonunit total is logged explicitly.

## A survivor and an escape

The two allowed additions from every nonempty layered parent have disjoint children across parents. Give them amplitudes $(1+i)/2,(1-i)/2$. Both their sum and squared norm are one. Equal real $1/\sqrt2$ amplitudes work for isometry alone. Extend unreachable nonlayered parents by adding a greatest point deterministically, an injection preserving the forbidden triple. This constructs an isometry on the full basis. Fair choices are an input. Generally a complex pair z,1−z has unit norm iff $|z|^2=\Re z$. Even this combined scalar and closing constraint leaves a free angle per independent choice. Layer lengths form compositions of n with $2^{n-1}$ possibilities. When the only observables are final orders the layered histories are mutually orthogonal, so their phases are invisible.

**Canonical-parent escape.** Assign each unlabelled child the lexicographically least of its maximal-deletion classes using the minimal predecessor-mask tuple over topological labellings. Every parent keeps at least its greatest-point extension. Give each of its retained children equal probability, positive square-root amplitude, divided across the equivalent labelled choices so the aggregate equals that square root. The columns have disjoint supports and norm one. Every order occurs. Exact probability recursion gives all 318 classes at six, while only 1,199 of 4,824 labelled paths are supported. The five-event lab has probability 1/120 even though its particular mask-86 chronology is suppressed. This is a nonlocal choice of preferred past. Final relabelling symmetry alone cannot exclude it. It has no derivation of lab locality.

## Settings as growth alternatives

Mask 86 has past masks (0,0,3,2,1). Two chains are mutually spacelike. A chain and any event of the other lab already contain the forbidden triple. The fully covariant isometry has **zero** amplitude on this geometry. A CHSH statistic conditional on it is undefined. No value was imputed. As a separate setting test, use the first four binary growth alternatives after the first event as x,y,a,b. The exact marginal over six-event extensions has 16 cells of probability 1/16, hence S=0. Constant reporting gives 2. These are sequential growth choices and cannot serve as spacelike measurements.

For any local reports with free settings and joint pre-existing alternatives, conditioning on the hidden record gives $a_0(b_0+b_1)+a_1(b_0-b_1)=\pm2$. A growth tree alone does not imply setting independence or forbid signalling. A simulator should distinguish an absent lab geometry, a classical joint-record test and the [306 supplied quantum instrument](../LAW-0306/growth.md) at 14/5. The latter two are different preparations. No order-only Bell violation has been derived.
