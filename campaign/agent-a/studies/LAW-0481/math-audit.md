# Independent mathematical challenge

The reviewer received the kernel axioms, proposed Thoma argument and claimed conclusion. No data, evaluator or fitted values were supplied. The following proof bypasses infinite character classification for the exact exclusion step. It does not establish the separate formula for unrestricted rank.

## A finite obstruction

Let the exchange coefficient on a transposition be $-p$ with $0<p<1$. Require only that two disjoint transpositions have coefficient of magnitude less than one. Factorization gives $p^2$ and suffices. Fix $n\ge5$. Normalized positive definiteness gives unit vectors indexed by permutations with overlaps $\chi(g^{-1}h)$. The set $H$ of elements with $|\chi(g)|=1$ is a subgroup, since it stabilizes the identity ray under left translation. Centrality makes it normal.

Every nontrivial such subgroup contains a double transposition. Indeed, for a nonidentity member $g$, choose a transposition $s$ whose pair is moved as a set. Then $gsg^{-1}s$ is in the subgroup and is a double transposition or a three-cycle. In the latter case normality gives all three-cycles, including $(123),(124)$ whose product is a double transposition. Thus $H$ must be trivial.

Take a positive definite central pointwise root of order $m$. Its Gram vectors $u_i$ can be taken real because permutations are conjugate to their inverses. They remain distinct rays. Let $C$ contain all distinct squared off-diagonal overlaps in this root. There are at most $P(n)-1$ such numbers, where $P(n)$ counts integer partitions of n. For $m\ge 2|C|$ form the homogeneous polynomial

$$
 F_i(x)=(u_i\cdot x)^{m-2|C|}
 \prod_{c\in C}\frac{(u_i\cdot x)^2-c\|x\|^2}{1-c}.
$$

It evaluates to $\delta_{ij}$ on $u_j$. Each polynomial is a linear functional on the m-fold tensor powers. Those powers are therefore independent. Their Gram matrix is exactly the original one and has rank $n!$. Choose n large enough that $n!>D^n$. A **single** sufficiently high odd root already contradicts the budget. For example, $D=2,n=5,m=13$ suffices. At $p=1$ each adjacent exchange takes the identity vector to its negative and their products yield the sign character. This proof requires exact rank. Tiny unresolved eigenvalues cannot be discarded.

## Matched counterexamples

* Remove separation of disjoint swaps. Set every even coefficient to 1 and every odd one to $-p$. This is a mixture of sign and trivial sectors with sign probability $(1+p)/2$. It has rank at most two and every odd root via $p^{1/m}$. A common latent parity choice is detected by comparing disjoint swaps with their product prediction.
* Allow only a finite odd depth $r$. Draw independent binary tags per particle, with probabilities q and $1-q$ satisfying $q(1-q)=9/50$. Multiply the sign by the probability that the permutation preserves all tags. This is a positive kernel from the expectation of the permutation operator in an independent product state, twisted by sign. The Gram rank is at most $4^n$ by representing operators on n two-level systems as vectors. Raise pointwise to r for rank at most $4^{rn}$. This gives transposition $-(16/25)^r$ and three-cycle $(23/50)^r$, whereas the unrestricted-rank divisible prediction at that transposition is $(64/125)^r$. The finite version describes hidden ordinary labels. It can mimic incomplete exclusion with no fundamental change.

[Exact arithmetic](audit.py) checks the separator on every five-particle class for a sample root and prints [matched examples](audit.log). It tests algebra, without assigning either hidden record dimension or an experimentally achievable subdivision depth.
