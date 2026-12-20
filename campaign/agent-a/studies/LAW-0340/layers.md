# Which layered histories survive at large size?

Analytical follow-up to [Agent B #721](https://github.com/prabhatg/no-time-physics/pull/721). The distinction between **two rank permutations** and **unrestricted partial orders** changes the entropy by an exponential in n². A further distinction is whether histories leave distinguishable records. The results below use the [shared design](plan.md), $ε=n^{-3/4}$, $μ=m²/(2n^{1/4})$ with fixed nonnegative m², and the same phase convention as [LAW-0339](../LAW-0339/sjorders.md). Write $w_k$ for the smeared interval weight, $A=4ε(n-2\sum w_k)$, $D=I-C$ with $C_{ij}=w_k/(1/2+μ)$ in the strict past, and $G=D^{-1}$. The matter choices include the unit inclusive multiplier, one complex scalar determinant $\det F$ with $F=\operatorname{sym}G+i|G-G^T|/2$, and the pinned and damped controls. Conclusions concern these amplitudes and specified counting priors.

|Ensemble|Result for bounded height|
|---|---|
|Uniform two-rank prior, complete records|Suppressed for all four multipliers. Entropy already does this without gravity.|
|Two ranks, coherent bare sum|Suppressed. The total bare phase converges to a common value.|
|Two ranks, coherent SJ sum|The bounded-height contribution tends to zero even in absolute value with the earlier amplitude normalization. A lower bound on the total coherent amplitude is missing.|
|Independent labelled bilayer links|Running smearing gives asymptotically complete coherence within the class for bare and SJ sums. No exponential cancellation of class entropy occurs.|
|Dense, fixed number of marked layers|The same conclusion holds for the bare phase. For full records the determinant keeps the leading entropy. General coherent multilayer matter remains open.|

## Uniform amplitude bounds

The [Hadamard argument](../LAW-0339/sjorders.md) gives $|\det F|\ge1$. An upper bound that does not depend on height follows by putting $H=\operatorname{sym}G$, $X=(G-G^T)/2$. Cauchy–Schwarz on $Fx=Hx+i|X|x$ gives

$$
F^*F\preceq 2(H^2+X^*X)=G^*G+GG^* .
$$

For positive semidefinite P,Q, $\det(P+Q)\le\det(I+P)\det(I+Q)$. Enlarge P by I, factor out $I+P$ and use $Q^{1/2}(I+P)^{-1}Q^{1/2}\preceq Q$. The two Gram factors here have identical determinants and $\det D=1$. Consequently

$$
1\le |\det F|\le\det(I+G^*G)=\det(I+D^*D)
\le 2^n\exp(\|C\|_F^2/2).
$$

The last step is arithmetic–geometric mean on eigenvalues. The [interval envelope](../LAW-0339/remote.md) gives $\sup_k |w_k|=O(ε)$ and $\|C\|_F^2=O(n² ε²)=O(\sqrt n)$. A very large entry of G therefore need not imply a correspondingly large determinant. For the damped control put $M=-(1/2+μ)\operatorname{sym}D$, $δ=1/2$ and $m_d=(-1/2-μ+iδ)^n/\det(M+iδI)$. Each denominator singular value is at least δ, and their quadratic mean is bounded by the diagonal and $\|C\|_F^2/n$. Hence both $|m_d|$ and its reciprocal are at most $\exp(O(n))$. The pinned product of inverse spanning tree counts lies between $\exp(-O(n\log n))$ and one on arbitrary n-site orders, by bounding the number of parent choices. Fixed species multiplicities preserve these orders of growth.

## The actual two-rank experiment

With the first rank fixed, every second permutation with longest increasing subsequence at most h can be partitioned into h decreasing subsequences by coloring each entry by the longest chain ending there. Colors of positions and colors of values determine the permutation because within each color the matching must be decreasing. Thus at most $h^{2n}$ of the $n!$ permutations have height at most h. Exact ordinal sums of j nonempty antichains form an even smaller set of $\binom{n-1}{j-1}$ permutations, one per ordered composition. This explains the small L class of LAW-0339.

For perfect records and a uniform prior, probabilities use $|m_p|²/n!$ before normalization. The preceding bounds give total bounded-height probability at most

$$
\exp[-n\log n+2n\log h+O(n)]
$$

for unit, SJ and damped multipliers. For the pinned control, typical graphs give a better denominator than the worst-case bound. Two ranks separated by j positions form a cover with probability $1/(j+1)$, by counting increasing consecutive values in their relative ordering on the segment. Hence the expected number of links is $O(n\log n)$. At least half the permutations have at most twice that mean. For each such graph, orient each spanning tree toward a fixed root in its component. The product of tree counts is at most the product of one plus the vertex degrees, bounded by $(1+O(\log n))^n$. This adds at most $O(n\log\log n)$ to the exponent above. Thus heights up to $n^{1/2-η}$ are negligible for every fixed $0<η<1/2$ under all four perfect-record laws.

For the earlier coherent convention $a_p=m_p e^{iA_p}/\sqrt{n!}$ the absolute sum over **bounded** height is at most $h^{2n}\exp(O(n))/\sqrt{n!}\to0$. With fixed partial overlap $0\le s<1$, the total normalization is at least $(1-s)\sum|a_p|²$ and bounded-height diagonal measure vanishes as well. At s=1 the total signed amplitude needs its own lower bound. The bare case admits one.

### Passing the bare action to fixed n

The [Poisson proof](geometry.md) gives $A\to4$ in mean absolute error on the unit square. Couple a Poisson count of mean n and exactly n by prefixes of one iid sequence, keeping the same ε at all intermediate sizes. For any intermediate j between n/2 and 2n the expected absolute change after one insertion is $O(ε(1+\log n))$. To see this, each new incident pair has interval occupancy binomial with parameter xy for separations x,y in the null coordinates. The exponential weight envelope gives expected total absolute incident weight at most a constant times

$$
n ε\int_0^1\int_0^1 e^{-c n ε xy}\,dx\,dy=O(1+\log n).
$$

Each old affected pair requires the new point inside its rectangle, probability xy. The corresponding finite difference bound gives $O(n² ε²\int xy\,e^{-c n ε xy}dx\,dy)=O(1+\log n)$. Here c is a positive constant independent of n, the difference-coordinate density is bounded, and the action supplies an additional factor of ε. The same bounds hold for the two bounded smooth profiles by replacing xy in the exponential by its density-floor multiple. The expected number of insertions or removals is at most $\sqrt n$. The count tails beyond [n/2,2n] are exponentially small against the polynomial bound on A. Since $\sqrt n ε\log n\to0$, the fixed-count action also converges to 4 in mean absolute error. In particular the uniform permutation mean of $e^{iA}$ tends to $e^{4i}$. This argument gives no factorization of that mean with the SJ determinant.

## A different prior with exponentially many layered orders

Fix labelled disjoint bottom and top sets of sizes a and b of order n. Choose any subset of $M=ab$ possible links and retain class labels even for isolated sites. If L links are present there are $\binom ML$ assignments and $A=4ε n-8ε² L$. Thus the exact bare sum is

$$
e^{4iε n}(1+e^{-8iε²})^M,
\qquad \frac{|\sum e^{iA}|}{2^M}=|\cos(4ε²)|^M.
$$

At the running ε the logarithm of this fraction is $-8M ε^4+O(Mε^8)=O(1/n)$ and tends to zero. The amplitude retains the entire leading entropy. At **fixed** ε the fraction can instead be exponentially small. Absolute suppression of the unnormalized class sum requires $2|\cos(4ε²)|<1$ in precisely this marked-link model. Even ε=1/2 gives $2\cos(1)>1$. This clarifies why a suppression claim at other couplings or measures cannot be transferred without its phase coefficient.

### SJ phases on the full bilayer sum

Let B be the b by a binary link matrix, $c=ε/(1/2+μ)$ and $t_j=c\,s_j(B)$ for singular values $s_j$. Since $C²=0$, the inverse is $I+C$. Singular-vector rotations split the history determinant into two-dimensional factors,

$$
\det F=\prod_j (1-t_j²/2+i t_j),\qquad |\det F|²=\prod_j(1+t_j^4/4).
$$

Each factor is one at zero and nonzero throughout. The damped control similarly gives factors $(1-α t_j²)^{-1}$ with $α=(1/2+μ)^2/[4(-1/2-μ+iδ)^2]$. For the normalized circuit the inclusive factor is one. The [isolated-reference overlap](../LAW-0339/conformal.md) for a single real species has inverse square factors $1+5t_j²/16+i t_j²/4$ with the isolated state as bra. Its conjugate swaps the bra. These alternatives have different moduli.

Here is a concentration argument for the **complex** SJ sum. Choose a continuous logarithm of each factor from t=0. Let U be the summed real log modulus, and let V be the summed continuous argument plus A. Under uniform independent binary links,

$$
\mathbb E e^{U+iV}=e^{\mathbb E U+i\mathbb E V}(1+o(1)).
$$

The point is to control fluctuations of the multiplier even when its mean phase is large.

1. For a smooth real function q on the positive axis with $q'(0)=0$ and bounded first and second derivatives, $Q(B)=\sum_j q(c s_j(B))$ has gradient Frobenius norm $O(c\sqrt n)$ and gradient Lipschitz constant $O(c²)$. Indeed Q is half the trace of the even extension applied to the symmetric off-diagonal dilation of cB, up to a constant from extra zeros. For symmetric matrices the derivative function is Lipschitz in Frobenius norm by expanding both matrices in their eigenbases and using the scalar Lipschitz inequality with squared eigenvector overlaps. Taylor expansion under a single-bit flip therefore gives a uniform bound $\sum_e(Q(B)-Q(B^{e}))²=O(n c²+M c^4)=o(1)$.
2. Apply this to $q(t)=\tfrac12\log(1+t^4/4)$ and to the continuous phase minus t. The phase derivative is $(1+t²/2)/(1+t^4/4)$, so the hypotheses hold. The missing linear term $c\|B\|_*$ is convex with a supporting gradient of norm at most $c\sqrt n$ from the singular vectors. Sum the squared **positive** flip differences using this support. Symmetry of each random flip gives at most twice that bound in expectation for both signs. Variance tensorization over independent bits then gives vanishing phase variance. The action adds only $O(Mε^4)$ to the variance bound up to constant factors.
3. For the real U, denote the uniform squared-flip bound by $b_n=o(1)$. Tensorizing the two-point entropy inequality yields $\operatorname{Ent}(e^{sU})\le s² b_n\mathbb E e^{sU}$ for $s\ge0$. For one bit this follows by bounding entropy by covariance with the logarithm and using $(e^x-e^y)(x-y)\le e^{\max(x,y)}(x-y)^2$. The product inequality follows by the conditional entropy chain rule and convexity. Integrating the derivative of $s^{-1}\log\mathbb E e^{sU}$ gives $\mathbb E e^{s(U-\mathbb E U)}\le e^{s² b_n}$. Hence $e^{U-\mathbb E U}\to1$ in mean square. Vanishing phase variance and $|e^{ix}-1|\le|x|$ prove the stated formula.

Since $0\le U\le O(\sum t_j²)=O(n² ε²)$, the SJ class amplitude has magnitude $2^M\exp(\mathbb E U)(1+o(1))$ with no leading entropy suppression. The same smooth-function argument applies to the damped and isolated-overlap products because their log derivatives vanish at zero and have bounded first and second derivatives. Their real logarithms may be negative but remain $O(\sqrt n)$ in magnitude. The general pinned tree phase sum is not covered by this smooth argument.

### Several layers

Fix a constant number of labelled layers, each of size proportional to n. Allow only adjacent-layer links, chosen independently with probability 1/2, and take the transitive closure. The adjacent links remain covers and determine the order uniquely for the fixed partition. There are $2^M$ assignments where $M=\sum_i n_i n_{i+1}\le n²/4$ by grouping odd and even layers. The balanced three-layer proportions 1/4,1/2,1/4 attain the bound.

With probability $1-O(n²e^{-c' n})$, every pair separated by at least two layers has at least a constant times n intermediate events. For each endpoint pair construct linearly many paths with distinct intermediate sites in every intervening layer. Their link sets are disjoint and each has fixed positive success probability. A binomial tail and union bound suffice. The total action contribution of all nonadjacent pairs on this event is $O(n² ε² e^{-c'' n ε})=o(1)$ by the interval envelope. Thus the normalized **bare** sum differs by o(1) from the same independent-link expression above. Its relative coherence tends to one. Under complete path records the uniform determinant bounds retain log weight $M\log 2+o(n²)$ before normalization for each of the four models.

These results leave the coherent multilayer SJ sum, competition with all other partial orders, and physical choice of the history space unresolved. The marked large-entropy class and the two-rank experiment do not share a counting prior. Neither a fundamental duration nor a physical length follows from these combinatorial estimates.
