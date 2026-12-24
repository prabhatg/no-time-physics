# Two uses can defeat the one-hot test

## Precisely what can be controlled?

Sites A, B, C each have an outgoing bit x and an incoming reference r and flag. On open scoring, use fresh independent fair x and references with no mutual dependence. Let $(Kr)_i$ be the sum modulo two of the other two reference bits. Use $U=x\oplus Kr$ and similarly $V=y\oplus Kt$ in the other slot. Flag patterns 0,1,2,3 mean none, A, B, C respectively. A closed local operation may generate both outgoing bits as an arbitrary stochastic function of its four incoming bits. It can join slots. Inter-lab signals outside the process are excluded.

Require the one- and two-site open records including raw settings and references to agree with a shared source emitting one of the four patterns uniformly. Write $Q_a(U)$ for a single-slot probability. In addition to positivity and row sums, each flag function $Q_i$ has mean 1/4. For a pair i,j, averaging over the missing reference toggles both their logical bits. Averaging over the third raw setting removes its nonconstant characters. Only the constant and the ij parity survive. Pair matching therefore sets the ij coefficients of $Q_i,Q_j$ to zero. Exclusivity fixes their joint distribution from these marginals. Three-party parity is excluded by single-use normalization. This leaves the three single-bit coefficients and the complementary pair character per flag. The narrower class drops the own-bit coefficient. None of these steps assumes rotational symmetry of Q.

The selected score is the mean success over 001, 010, 100 with respective targets A, C, B. For a localized first site with references in the common past, two of these rows have the same first input but demand opposite first flags. Their two probabilities sum to at most 1. The other contributes at most 1. Mixtures and adaptive choice of the second party obey the bound 2/3, even with shared quantum resources obeying no signalling to the first record. This bound assumes that conditioning on the reference word does not open a path from future choices to the first result.

## Result

The following probability table, in twentieths, is the cyclic average of the exact term0 witness.

|U|None|A|B|C|
|---|---:|---:|---:|---:|
|000|11|3|3|3|
|001|3|14|0|3|
|010|3|0|3|14|
|011|3|3|0|14|
|100|3|3|14|0|
|101|3|14|3|0|
|110|3|0|14|3|
|111|11|3|3|3|

For each site the probability depends only on its two neighbors. It is 3/20 when they are equal, 14/20 on a rising boundary, zero on a falling boundary. This breaks the restriction to equal off-target noise in LAW-0471. The three-row score is 7/10. Its original eight-row score is $(6\cdot14+2\cdot11)/160=0.6625$, **below** 3/4. This example refutes the proposed two-use implication for the privately masked class. It is not a counterexample to the all-independent-powers theorem.

## Four calibration tests

Let $W_{ab}(U,V)$ be the kernel for the two slots. The raw probability at fixed x,y is $W/64$ after including both reference triples. One can average any admissible solution over the label shifts $(r,x)\mapsto(r+h,x+Kh)$ independently in each slot. This is a mixture of local permutations, including of the available feedback maps. It preserves the calibration conditions, the single-use objective and the matched source. Also symmetrize over exchange of slots. The search can therefore use W and one common Q without assuming their product. For each retained U,a sum over V,b against the parity character of V with support M.

* **Local.** The constant sum is $8Q_a(U)$. Sums against all parity characters with two or three active bits must vanish. This is equivalent to invariance under supplying the unused slot every local reference-controlled bit. Fixed raw settings give the two parity averages. Copying or flipping all three individual references gives the four complementary-pair averages. A single active bit disappears under all these operations because of the unobserved remote references.
* **Termination.** Also require zero against the same characters multiplied by each unused flag indicator at an active site. A variation of the unused operation can depend on that site's reference and flag. Products of the active flags collapse by exclusivity. This covers every stochastic local termination by multilinearity.
* **Strong.** The unused logical input can be fixed in full, so require all nonconstant characters to vanish in the first marginal, including single bits. This is a separate calibration, without the flag-dependent termination requirement.
* **Prior.** Use termination and require normalization separately for each fixed pair of reference triples. It is now impossible to repair a deficient conditional probability sum by averaging references. This is the relevant control if the bits can be prepared by an independent source before any other operation.

In all cases we require unit mass for every joint response. For frequencies m,n on U,V, let S be their union of active sites. If S is not full, an odd-weight frequency in either slot inserts a parity on an inactive reference, which averages away in the private model. Otherwise every nonconstant frequency pair must have zero sum against all active flag functions. In the prior model nothing averages away. Individual active flags and their cross-slot products span those functions, together with the constant. This follows by expanding arbitrary local responses around uniform responses, as in [LAW-0471](../LAW-0471/extension.md).

## Exact maxima and independent checks

[Source](search.py) · [Certificates](certify.log) · [Independent check](audit.py) · [Output](audit.log)

|Requirements|No own dependence|Own dependence permitted|
|---|---:|---:|
|Local|64/91|27/37|
|Termination|7/10|7/10|
|Strong|2/3|2/3|
|Prior|2/3|2/3|

Certificates report **sums** over three rows. The strong upper bound uses the broader class. A [separate primal](strong0.primal) attains it in the narrower class. The prior case already forces no dependence of the incoming flag at i on its outgoing setting at i after depolarizing the other slot in the fixed-reference model.

**Direct check.** Reconstruct the two-use table from [term0.cert](term0.cert), rotate all three party names and average. In the raw basis each lab has 16 possible incoming words and four possible outgoing words. The constant 00 response plus 48 single-row substitutions span its affine space of stochastic maps. Exact contraction gives mass 1 for every one of the $49^3=117,649$ basis triples. Directly trying all $16^3=4,096$ local termination maps from two incoming bits to one outgoing bit gives exactly the original probabilities on every retained row. Individual conditioning on V instead can shift a probability by 1/10.

**Failure under exogenous references.** Hold both reference triples at zero. All outgoing bits are zero except the second A bit, which is 1 exactly when both incoming A flags are zero. The total mass becomes **61/60**. A physical probability law cannot do this. Thus reference independence for scoring settings does not establish independence under every possible feedback operation. The original strong physical conjecture is qualified by this test, and the prior score ceiling concerns only the locked inequality.
