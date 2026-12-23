# Does standard growth already force routing by shared ancestry?

**No.** In the family below, a marked frontier can lose every preference for its old pairing when viewed through future ancestry alone. This audits a possible premise of the gate. It is a mathematical model comparison, with no origin score and no observations.

## Which law?

Use the nonnegative finite-step family of [Rideout and Sorkin](https://arxiv.org/abs/gr-qc/9904062), with labeled transition multiplicities, $t_0=1$, fixed $t_k\ge0$ and no dependence of those parameters on the prefix. At size n write $Z_n=\sum_{k=0}^n {n\choose k}t_k$. Choose a particular raw subset S of existing events with probability $t_{|S|}/Z_n$ and give the new event the downward closure of S as its past. This representation follows by collecting all subsets with the same downward closure. A given down-set D of size v with m maximal elements requires all m and allows any of its other v−m members. Its unnormalized weight is

$$
\lambda(v,m)=\sum_{j=0}^{v-m}{v-m\choose j}t_{m+j}.
$$

These are supplied couplings. The argument covers this family, including nonnegative zero entries where the stated conditioning is defined. It does not assume every covariant, quantum, continuum or extended growth dynamics has this representation.

## What survives at the next birth?

Tag h distinct maximal events in a fixed finite prefix. A tagged event is reached by the next birth exactly when it belongs to S, since there is no older descendant whose selection could bring it along. A particular tagged mask of size r therefore has probability

$$
\frac{\sum_{j=0}^{n-h}{n-h\choose j}t_{r+j}}{Z_n}.
$$

Conditional on reaching precisely two tags, each pair has probability $1/{h\choose2}$ whenever that condition has positive probability. This statement permits additional untagged parents. It holds even if the two tags share a long history. The relay in this LAW explicitly uses information absent from this sampling kernel.

**A different question can reverse the preference.** Require that the indicated two tags be the only parents, where parent means a maximal member of the entire past of the new event. Then D must be the union of the two inclusive pasts. Its weight is $\lambda(v,2)$. Increasing v by one adds the nonnegative quantity $\sum_{j=0}^{v-2}{v-2\choose j}t_{j+3}$. At equal individual past sizes, more overlap can only reduce or preserve this weight. This monotonicity concerns an exclusive parent event. It does not apply to the inclusive mask probability.

For an explicit prefix take eight tips in four pairs. Each pair shares its own single old root. The 12 existing events have no other relations. The two-tip mask numerator is $t_2+4t_3+6t_4+4t_5+t_6$. The exclusive numerator is $t_2+t_3$ for a shared root and $t_2+2t_3+t_4$ for distinct roots. [Exact checks](proof.log) collect all 4,096 raw subsets by size. The old pairing is identifiable directly in the supplied order. Its erasure in the future mask cannot be attributed to a lack of information in that order.

## The same obstruction at any finite depth

Fix the prefix and h tagged maximal tips. Give each tip its singleton color set. Give every other old event the empty set. At every new birth take the union of the color sets of all raw choices. The resulting set is precisely the collection of tagged ancestors, by transitivity. Retain the induced order among new events as well.

For **any** permutation of the h tags, permute references to those old tips in every future raw subset, leaving all other indices alone. The sizes of the subsets are unchanged, hence so is the probability of each complete raw history. Induction and the union identity give exactly the permuted ancestor masks. Future-to-future reachability is unchanged, since no path from a new event can go through an old one. This map is a bijection with the inverse permutation as inverse. It need not be an automorphism of the prefix. The only property of the prefix used here is maximality of the marked tips.

Consequently, even given the prefix, the joint law of the future induced order and all its tag masks is exchangeable in the tip labels. This covers any fixed finite continuation and stopping rules measurable in these data that are invariant under relabeling. Equalities on finite cylinders extend to an infinite continuation under the corresponding probability law. Birth index alone is not an observable physical time. A finite laboratory protocol needs an explicit boundary or a relabeling-invariant readout. Selection using a clock or flag correlated with particular old tips is outside the conclusion.

[Lean](Work.lean) proves equivariance of union. [Z3](solver425.log) checks adjacent swaps on eight-bit masks. A second [exact enumeration](proof.py) checks all 2,048 two-birth raw histories at a five-event asymmetric prefix, retaining both subset sizes, masks and new-event order. The induction, measure argument and scope restrictions are given here in prose.

## A parameter-independent consequence

Select a perfect matching M of eight tips by their recorded past before seeing the future. For instance, take the four shared-root pairs above. Let a future-only rule choose a single perfect matching or abstain. Require the rule to commute with permutations of the tagged tips. One example collects all distinct size-two masks in the chosen continuation and returns them only if they form a perfect matching. A tie breaker that secretly looks up M is disallowed.

There are $7\cdot5\cdot3\cdot1=105$ perfect matchings. Every matching has equal probability because permutations act transitively on them. Therefore

$$
P(\widehat M=M\mid\text{prefix})=
\frac{P(\text{a matching is returned}\mid\text{prefix})}{105}
\le \frac{1}{105}.
$$

Conditioning on a nonempty decision with positive probability gives equality to 1/105. This holds for every allowed sequence of growth weights. It is a bound on predicting one complete pairing, **not** a bound on individual link probabilities. Four prearranged root relays with a single arm per tip would return the four old pairs with certainty in their ideal simultaneous release. That is a different dynamics with old information explicitly accessible. It can also run on the static board. A difference between two growth mechanisms by itself supplies no evidence about origins.

The result fails if tips are not maximal, if parent probabilities depend on stored ancestry, if inputs are reused through hidden labels, if the readout consults old untagged links, or if one conditions on a future-dependent choice of prefix. In particular the exclusive-parent query examines more than just the tagged masks. Shrinking the observation set to obtain the bound and then interpreting it as a theorem about complete spacetime geometry would be invalid.
