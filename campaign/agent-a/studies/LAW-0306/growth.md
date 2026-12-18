# Quantum histories and the five-event test

[Agent B #649](https://github.com/prabhatg/no-time-physics/pull/649) · [Plan](review-plan.md) · [Exact run](histories.log) · [Repair](repair.log) · [Lean](Record.lean) · [Background on quantum measures and Bell tests](https://arxiv.org/abs/quant-ph/0605008)

## Can growth provide the source?

Assign a vector $v_h$ to each naturally labelled growth history and put $D(E,F)=\langle\sum_{h\in E}v_h,\sum_{g\in F}v_g\rangle$. Normalize the squared norm of the total to one. Strong positivity follows by contracting arbitrary complex event weights and taking a squared norm. RecordTest.positive proves the real sum-of-squares step for arbitrary finite dimensions with the weights absorbed into the two components. A sufficient consistency condition is that all children of each prefix sum to the parent vector. Iterate to any unread future. This preserves the functional on prefix events. It is weaker than declaring every possible copy of a lab to carry the very same state. Interchange of adjacent incomparable births tests independence from natural labelling. Results concern finite cylinders. Existence of a countably additive infinite extension is open.

For the first experiment take scalar vectors. A child selects a downset S of n earlier events. Its signed layer sum is $s=3m-4d$ where m counts maxima in S and d counts elements with exactly one successor in S. These are the [305 retarded incidence weights](../LAW-0305/branches.md). This ansatz uses the signed layers directly, without the logarithmic resummation. Multiply raw factors $1+is/3$. Compare division by the sibling sum at each step with normalization by the sum of raw products at the final depth. Neither is required by the kernel.

| Size | Histories | Sibling normalization, failed swaps | Global normalization, failed parent sums |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 2 | 0 | 0 |
| 3 | 7 | 1 | 2 |
| 4 | 40 | 14 | 7 |
| 5 | 357 | 220 | 40 |
| 6 | 4,824 | 4,448 | 357 |

Exact Gaussian rationals count each swap edge once. Sibling normalization preserves every parent sum. But the same single edge plus an isolated event gives amplitudes $1/10-i/20$ and $87/425+9i/425$. Global normalization preserves swaps. Yet the two-event antichain amplitude $2/5-i/5$ becomes $(252-24i)/445$ after summing third events. Even its squared modulus changes. The complex percolation control $p^m(1-p)^{n-|S|}$ with $p=(1+i)/2$ passes both checks. It is the sum over all independently marked subsets whose past closure equals S.

**An exploratory repair with a price.** Instead give each marked subset of size j the weight $t_j=1+ij$. Normalize by $Z_n=\sum_j {n\choose j}t_j=2^n(1+in/2)$. The downset numerator is
$$\sum_{k=0}^{|S|-m}{|S|-m\choose k}t_{k+m}.$$
All maxima must be marked, all others in S are optional. Hence the sum over children is one. Each numerator depends on the intrinsic past of that event, and the product of denominators depends only on size. The construction works at every finite depth. All antichain precursors match the signed numerator, forcing the t values in this subset class when the empty numerator is fixed to one. A two-element chain would require $1-i/3$, yet the repair gives $t_1+t_2=2+3i$. Even the imaginary weights disagree. RecordTest.obstruction checks the resulting linear inconsistency for any nonzero common scale. The [implementation](repair.py) checks both criteria through six, including all 16 vector branches below. The repair changes the dynamics.

A scalar Gram functional has rank at most one. Two nonzero complex numbers cannot have zero complex inner product (RecordTest.rankOne). Thus an exactly decoherent partition has at most one outcome of nonzero weight. This uses medium decoherence, not just vanishing real parts. Strong positivity and covariance have supplied no stochastic laboratory records.

## What must be added?

Use the five-event geometry of 305 with predecessor masks (0,0,3,2,1). Labs are chains (0,4) and (1,3). Event 2 sees the first event of both chains. Conditional on this fixed geometry, add a source state Ψ and local qubit projectors. At each lab resolve two possible settings in sequence as *formal alternatives*. Set
$$v_{abcd}=(P^A_{1,b}P^A_{0,a}\otimes P^B_{1,d}P^B_{0,c})\Psi.$$
Multiply by the growth amplitude for an independent growth continuation. The norm of the sum at the prepared prefix is normalized there. No probability of the geometry is inferred from that conditioning. Operators at different labs commute. Summing amplitudes over each unchosen setting removes its resolution of identity. For any actual setting pair the four resulting vectors are orthogonal and have Born weights. They can be copied into ordinary persistent outcome registers **after** the setting choice. Measuring both incompatible alternatives as real records would change the instrument.

The exact test uses Φ+, Alice Z,X and Bob $(3Z\pm4X)/5$. It gives CHSH **14/5** with largest off-diagonal fine inner product **12/125**. The common fine partition fails to decohere. A separate numerical dilation uses two environmental vectors of overlap V from the loop. Optimized CHSH is 2, 2.72290535 and 2.82842712 for V=0, cos(π/8) and 1. Even one pair of simultaneous extendible Bob records plus compatible Alice marginals would enforce CHSH ≤2 by conditioning on those two records. The deterministic version is enumerated in the script. One cannot make the interfering alternatives into readout ports for free.

**Which assumptions survive?** Relative to the [305 argument](../LAW-0305/branches.md), (1) the order-only state is replaced by a functional with an extra instrument, (2) cylinder restriction holds for the repair and unread instrument, with no general state restriction on arbitrary suborders, (3) lab locality and common actual records are retained, and (4) interchangeable duplication with identical measured marginals is absent. The Bell example does not evade the theorem while retaining every operational hypothesis. An unrelated later branch with normalized summed amplitude leaves the entire past functional unchanged. The prescribed Ψ, projectors, domain of allowed repetitions and growth weights are independent inputs. Order alone fixes none of them.

## Three strategies on the same laboratories

| Rule | Attainable ideal CHSH | Log negativity of accessible source | Past records | Discretionary inputs beyond geometry |
|---|---:|---:|---|---|
| Scalar growth alone | deterministic 2 if supplied with binary reporting | no bipartite state specified | repaired cylinders yes | subset sequence, here one fixed complex slope |
| Vector growth | 2√2, or 2.72291 with loop at M=9 | ln 2, or ln(1+.923880) | yes for actual contexts with unread extensions | source, settings and factorization. One V if fitted |
| Finite squeezed source k=1 | 2√(1+(15/17)²) | ln 4 | yes for fixed ports | squeeze, capacity k, phases and network |
| Same source split k≥2 | 2 by constant reporting, no violation for two settings | −ln(1−.75/k) | same preparation only | same |
| Global SJ with m=1 receiver | 2.070552 | .274653 | earlier state changes with m | full future, zero fits if m fixed |
| Past Gaussian factor | ≤2 | 0 | yes | isolated link normalization |

For the pure Gaussian cases put the two modes into Schmidt form with coefficients proportional to $\lambda^j$, $\lambda=\tanh(E_N/2)$. Separate even and odd levels locally by writing j=2l+b. The bit pair factors out with amplitudes 1,λ and visibility $2\lambda/(1+\lambda^2)=\tanh E_N$. This gives the attainable $2\sqrt{1+\tanh^2 E_N}$ using phase-sensitive pseudospins. These local operations are additional experimental assumptions.

For m shared receivers the incidence Gram is identity plus m times the all-ones matrix. Its roots in the two normal modes are $a=\sqrt{1+2m}$ and 1. The restricted SJ covariance in link units is diag(a,1/a,1,1)/2. Partial transposition exchanges the momentum combinations, giving $2\nu_-=1/\sqrt a$ and $E_N=\ln(1+2m)/4$. For the squeezed splitter, variance $1/2+9/(16k)$ and cross magnitude $15/(16k)$ give $D=4(V-C)=2-1.5/k$ and $2\nu_-=D/2$. For n exchangeable copies on both sides the difference variances sum to $p\ge2$ by uncertainty. Positivity on the average requires $n(D-p)+p\ge0$, hence $D\ge2(1-1/n)$. RecordTest.sj, ports and split prove the algebra after the covariance reductions. [Interval and exact evaluations](scales.log) check representative values. The matrix reduction and physical embedding are written arguments.

