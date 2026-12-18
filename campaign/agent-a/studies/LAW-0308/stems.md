# When is an order a record?

[Review protocol](review-plan.md) · [All histories](orders.py) · [Roots](certificate.log) · [Readouts](challenge.log) · [Full assay](assay.log) · [Lean](Overlap.lean)

## The experiment

At step n an event is born above any past-closed set. The tuple entry for each event is its strict past as a bit mask. Adjacent swaps of incomparable events generate all natural labellings by moving each desired next minimal element left. This gives 1, 1, 2, 7, 40, 357 and 4,824 distinct labelled histories at sizes 0 through 6, grouped into 1, 1, 2, 5, 16, 63 and 318 orders. Two laboratories means two induced two-chains with no cross comparisons, regardless of other events. Mask 86 is the inherited five-event apparatus geometry, represented here by (0,0,3,2,1), canonical (0,0,1,2,3). One extra event is a common future receiver of the two earlier events, incomparable with both later partners.

Let $\chi_P$ indicate every distinct nonempty ideal type through size k, with one coordinate for each unlabelled type. Put $s_P=\|\chi_P\|^2$, $v_P=\chi_P/\sqrt{s_P}$ and $G_{PR}=v_P^\dagger v_R$. The empty history has its own unit vector. This borrows the idea of covariant stem data from [covtree](https://arxiv.org/abs/1910.07292). The metric, normalization, equal weights, finite cut and dynamics here are separate assumptions. Multiplicities of embeddings are discarded in the metric and retained in the dynamics.

Use a common amplitude $a_P$ per natural history of P. In a supported column, every allowed precursor reaching Q contributes $a_Q/a_P$. The aggregated matrix is $U_{QP}=M_{PQ}a_Q/a_P$, M counting those choices from one representative. For vectors of past events use $D(x,y)=x^\dagger G y$. The requirement $U^\dagger G' U=G$ preserves every prefix inner product by linearity, including null directions, and defines an isometry on the quotient. It does not require either Euclidean unitarity or a scalar sibling sum of one. [Lean](Overlap.lean) proves Gram positivity for contracted real and imaginary components and this finite bilinear descent after contraction. The existence of the columns is checked separately.

## Why the old dynamics cannot simply be transferred

**Analytic exclusion, with Lean and Z3 checking the scalar reduction.** Set $p=(1+i)/2$, $q=1-p$. Take any unit real Gram, realized by real vectors. Denote the three-point antichain, edge plus isolate, two minima below one maximum, one minimum below two maxima and chain by B,E,V,F,K. The antichain and chain at two points map to

$$E+i(V-B)/2,\qquad (F+K)/2+i(K-E)/2.$$

The first norm forces V=B. The imaginary cross term then forces E·K=1, so E=K. The second norm forces F=K. Both columns coincide. Hence the parents have overlap one. For k=2 the direct chain column has norm squared 1.09175171. For k=3,4 the antichain gives 7/6. These failures precede any fit.

Even arbitrary fixed nonnegative **type-specific** weights in the normalized indicator Gram, with a positive singleton, cannot help this p. Equality at two kills both unique two-point coordinates. V=B and E=K=F kill all the three-point coordinates. At the first later depth n with a positive new coordinate Q, all parent vectors must still be identical. Hence their outputs must be identical. At least one parent reaches Q with nonzero aggregate coefficient since all products for Q are equal. Yet the chain and antichain of size n−1 cannot both be maximal deletions of Q. Their common remainder would be both a chain and an antichain of size at least two. One parent has zero Q coordinate. Contradiction. The singleton alone works with the scalar sibling sum. This argument needs neither independence of final classes nor a bound on n.

There is a related extension to all constant complex $p\ne0,1$ for weights depending only on stem **size**. A positive size-two weight makes the first norm force $\mathrm{Re}(p\bar q)=0$. Put $s=|p|^2,t=|q|^2$, so $s+t=1$. The antichain column has norm squared $1+2st(1-B\cdot V)$ by orthogonality of the middle coefficient to the other two. Thus the size-three weight vanishes. F=K then gives the chain norm squared $1+2st(1-E\cdot K)>1$. If size two had zero weight, the first higher positive size already violates identical outputs by the unique chain coordinate. This last statement concerns nondegenerate constant p. The results do not cover arbitrary complex Grams.

## Solving for new growth

**Certified existence, without a uniqueness claim across parameter choices.** At $d=\max(k,3)$ start from signed real $y_Q$ multiplying the unnormalized indicators. Work backwards by

$$Z_P=\sum_Q M_{PQ} y_Q\chi_Q,\qquad y_P=\|Z_P\|/\sqrt{s_P},\qquad
Z_P\cdot Z_R=y_P y_R(\chi_P\cdot\chi_R).$$

Set $a_P=y_P\sqrt{s_P}/y_\varnothing$. Then the successor column in feature space is $Z_P/(y_P\sqrt{s_P})$, proving the stated identity. Nonzero intervals guarantee every order through d. These solutions have positive earlier amplitudes and signed terminal ones. No energy, rate, light cone or action was supplied by the equations.

At k=4 the [initial search](search.log) encountered near-singular Jacobians. One constraint is redundant. In the size-three row order B,E,V,F,K the rectangle rows B,V against F,K has parent overlaps one using **raw** indicators. For every pair of children a,b from opposite sides the raw dot product is $(1+e_a)(1+e_b)$ where e flags an E precursor. This is an integer check of all coefficient pairs in [certificate.py](certificate.py). Consequently the aggregated rectangle has zero determinant. Its first three entries are fixed by the other equations with nonzero pivot. Lean's rectangle identity gives the fourth. Dropping just the V,K entry leaves ten equations including the preceding step.

[Search](stems.py) uses seeded least squares and pivoted QR. For k=2,3 one of five coordinates varies on the certified slice, for k=4 ten of sixteen. The others are fixed to the decimal values in [the certificate log](certificate.log). One overall positive scale cancels. All are choices of construction. After two numerical refinements take the decimal inverse-Jacobian approximation R, and enclose the map $x-RF(x)$ with 180-bit Arb automatic differentiation. On the closed infinity cube of radius $10^{-10}$ about each printed center, the displacement at center is below $10^{-12}$ and the derivative has row norm below .1. The map sends the cube into itself and contracts. Since $RDF$ is invertible and square, R is invertible, hence the fixed point is a true zero. This proof uses exact combinatorics and validated intervals, not a residual tolerance as an existence criterion.

Append a greatest event thereafter. At k=2,3 change just E at size three to two disjoint chains by extending the isolate. All such children preserve the capped signature. This works for every basis column, including unsupported parents. All labelled histories of the reached classes pass the support test. The deterministic continuation can be repeated indefinitely.

| k | Reached classes at sizes 3,4,5,6 | Labs at 4,5,6 | 2+2 diagonal | Cross with complement |
|---|---|---|---:|---:|
| 2 | 5,5,5,5 | 1,1,1 | 1.592349 | −.535315 |
| 3 | 5,5,5,5 | 1,1,1 | .064441 | .144697 |
| 4 | 5,16,16,16 | 1,1,1 | .004514 | .042551 |

The reached lab at five is (0,0,1,2,15), distinct from mask 86. No row gives a decoherent binary 2+2 event. All reached classes are specified by the prefix list in [challenge.log](challenge.log) and the continuation just given.

## A failed objection and a stronger counterexample

**Exploratory, after scoring.** An independent reviewer proposed adding mask 86 using only identical mixed vectors at k=2. That construction fails. One of its size-three prefixes V lacks the two-chain stem. The following repair works for every column.

Write $v=(1,1,1)/\sqrt3$ for the mixed vector. Replace the entire three-to-four step by the reflection $2vv^T-I$. Each nonmixed parent X has exactly one mixed child type, with multiplicity m. These types are distinct across the four nonmixed parents. Give that child per-history amplitude $2\sqrt{2/3}\,a_X/m$ and the greatest extension $-a_X$. The output is exactly the reflected vector. E is mixed. Give 2+2 amplitude .01 and adjust E's greatest extension to make the sum over its children $a_E$, counting all shared children. The two four-point precursors of mask 86 are now present and mixed. All other amplitudes at four vanish. At five assign every mask history the same amplitude α and subtract the corresponding total from each parent's greatest extension. Unsupported columns use the greatest extension. Every column acts as identity on features here. Repeat greatest extensions at six and beyond.

Let T be the total unit feature state after reflection and $z=v\cdot T$. Reflection preserves z. There are eight histories of the mask, so the cross term is $8\alpha(z-8\alpha)$. The two choices 0 and z/8 are both exactly decoherent for this initial state. Their event weights are **0 and $z^2=0.701681149\pm2.39\times10^{-10}$**. [Executable construction](challenge.py) checks nonzero compensation, every natural history's support and the interval for z². Both give exactly the same total T, the same earlier columns and the same future feature predictions. The second choice uses a global state and a specially chosen event. It demonstrates non-identifiability. A measurement along v would return z² under **both** choices.

## Readout, clocks and local information

Every two nonempty orders share a singleton. A sharp self-adjoint observable assigning values x,y to their record states must satisfy $(x-y)\langle v_P,v_R\rangle=0$. A nondisturbing copy needs equal pointer states for the same reason. Thus no such observable can tag distinct orders perfectly. Superpositions, probabilistic filters and extra apparatus remain possible.

A stronger quantitative test uses the two four-event orders (0,0,1,2) and (0,0,1,7). Only the first contains the two labs. All proper stem types agree. Place the same m-chain strictly below each, $n=m+4$. No added point can supply a second lab. At every k<n the vectors agree. Even for k=n they share n proper types and each adds one private type. The overlap is $n/(n+1)$. For equal priors diagonalizing the difference of the two rank-one projectors gives eigenvalues $\pm\sqrt{1-c^2}$ at overlap c. Minimum single-copy error is $(1-\sqrt{1-c^2})/2$, tending to 1/2. For independently prepared copies replace c by its corresponding power. For the nearest **reachable** nonlab at four the errors for k=2,3,4 are .211325, .091752 and .2. For externally supplied mask 86 versus its closest nonlab at five, squared overlaps are 1,1,6/7. Only k=4 can reach 1% error, needing 21 ideal copies for that pair.

With nonnegative squared weights $w_j$ per size, the common weight is $W_n=\sum_{j<n}w_j+w_{n-2}$. Resolving that pair to error δ below 1/2 requires $W_n/(W_n+w_n)\le r=2\sqrt{\delta(1-\delta)}$. Thus the cumulative weight must grow by at least $1/r$ at every depth where required. Uniform 1% resolution costs a factor above 5.025 **per birth**. Necessity only. Arbitrary local detector degrees of freedom or a different kernel can evade this restriction.

At fixed k every growing path has a monotone set of occupied coordinates drawn from a finite list. It eventually freezes. After any reached four-point prefix, even an infinite arbitrary tail entirely above that prefix leaves every feature unchanged. Use either a chain, an antichain, or ordinary percolation within the tail, whose child weights sum to one. The cut is invariant since every tail element is above all four. A nonreached parent can always append a greatest event. At total size nine the tail can contain mask 86. [Assay](assay.log) checks the extension and ranges. The two deterministic tails have limiting comparable fractions 1 and 0 and heights differing by the tail size minus one. The same record supports radically different durations by chain counting and spatial widths by antichain counting. Even an observer given n cannot infer which occurred.
