# Finite exchange budget

**Conjecture for a source.** A block can allocate one parity-sensitive junction among N positions, or operate as a single persistent listener. The same hidden draw governs all ports in the block. The calibration fixes the relative frequencies of the two mechanisms. This is a proposed stochastic law. There is no known dynamics enforcing that budget. The inspiration is the restriction on products of processes with incompatible directions of signalling.

## Construction for every positive N

Write $t_i=(-1)^{U_j+U_k}$ for the sign of the parity of the partners of i. Denote the flag atoms by $e_0,e_A,e_B,e_C$ and set $v_i=e_i-e_0$. The internal draws are independent of the settings. All random draws are renewed on a block reset.

1. With probability $\lambda$, choose one listener i uniformly for the **whole** block. Its partners always see 0. It raises its flag in each slot iff the other two settings in that slot differ. This order is valid even if each site couples all its slots. Empty probability 1/2 on fair inputs. On mixed words two of the three listener choices win.
2. Otherwise select one position uniformly. On that slot return no flag on uniform words and a uniformly chosen majority site on mixed words. Equivalently
   $$W_* = e_0+\sum_i v_i(1-t_i)/4.$$
   This is the average of the cyclic three-party junction and its bit-complement version. To see its consistency directly, contract with any three local stochastic maps. The constant baseline gives one. For each correction, sum over the outgoing bit of i first. Its parity factor is independent of that bit and the two terms in $v_i$ then cancel. This is a normalized process, although the formula is conditional on the outgoing choices.
3. All remaining slots in branch 2 return independent uniformly sampled **nonempty** flags fixed before the settings.

When the exceptional slot is live under feedback, condition on all constant flags and sum over the other outgoing bits. This leaves one stochastic response at each site to the exceptional input. When the exceptional slot is retained, closing any constant slots multiplies its probabilities by one. The listener branch works in a common order in every closed subset. Thus closing any subset, with arbitrary responses confined to that subset, preserves the full retained kernel. The arguments apply for each set of fixed reference bits by local relabeling, and hence also for independent private references. The components individually need not have the target calibration.

The second branch has marginal empty probability $1/(4N)$. Enforcing the target $1/4$ gives

$$
\lambda/2+(1-\lambda)/(4N)=1/4,\qquad
\lambda=(N-1)/(2N-1).
$$

Symmetry sets each flag mean to 1/4. The one-slot responses and majority score are

$$
Q_i=\tfrac14-\frac{2N+1}{12(2N-1)}t_i,\qquad
p_N=\lambda\tfrac23+(1-\lambda)\left[\tfrac1N+(1-\tfrac1N)\tfrac23\right]
=\tfrac23+\frac1{3(2N-1)}.
$$

The gap is positive at **every finite N**. An incoming fixed-order mixture is thereby excluded for this family. An infinite sequence with the same noncausal one-slot law is a different proposition. Rebuilding the source changes the weights and the one-slot law. Discarding one position of an N block preserves $p_N$. Rebuilding with one fewer increases the score by $2/[3(2N-1)(2N-3)]$. In particular 3 to 2 gives $2/45$. The limiting marginal is an equal mixture of the listener and an ordinary random constant flag. This agrees with [LAW-0472](../LAW-0472/many.md).

An independent observable is the probability that **two specified positions are both empty** under fresh, independent open settings. Conditional on the persistent listener it is 1/4. The other branch cannot give two empties. Hence $P_{00}=\lambda/4$ for $N\ge2$. The [second witness](design.log) also has $P_{00}=1/10$ at three. Neither the win rate nor this pair measurement distinguishes those two optima. The directional single-site probabilities in [geometry.md](geometry.md) do.

## An exact upper test by harmonic analysis

Assume every subset can be removed and impose the single-slot conditions of [proof.md](proof.md). There is a smaller optimization for the majority objective.

* Average over slot permutations, all party permutations and a common flip of the three bits **independently in each slot**. A flip relabels settings locally, preserves each closure and leaves the majority objective unchanged. The only surviving characters in each slot are the constant and the three parities $t_i$.
* Close one slot. For character $t_i$ both partners are active and their indicator coefficients and the constant must vanish, including when conditioned on any retained coordinate. This leaves exactly $v_i$ at the closed slot. Two different nonzero parity types in one term would activate all three sites under joint closure and hence are forbidden. These are necessary restrictions even for private references because the surviving frequencies all have even weight.
* Write a pattern word as a. For nonempty support S all active slots therefore share one missing site i. The reduced kernel is

$$
W(a|U)=c(a)+\sum_i\sum_{S\ne\varnothing}
 b_{|S|}(a_{\bar S};i)\prod_{s\in S} v_i(a_s)t_i(U_s).
$$

A constant depends on the zero count and sorted flag counts. A coefficient b depends on support size, remaining zero count, remaining count at i and the sorted other two counts. These are the columns in [hierarchy.py](hierarchy.py).

For a fixed output histogram $(z,f_A,f_B,f_C)$ enumerate negative $t_i$ counts among the $f_i$ flags. Among zero flags enumerate counts of the four sign triples $+++,+--,-+-,--+$. For a group of n signs with j negatives, the sum of products over all k-element subsets is the binary Krawtchouk coefficient

$$K_k(j;n)=[x^k](1+x)^{n-j}(1-x)^j.$$

Use signs $t_i$ at i and $-t_i$ at zeros. Multiply the two coefficients for selecting k flags and l zeros and add the result to column $b_{k+l}$ with those counts removed. This constructs every distinct nonnegativity row of A including one constant. Sorting is without loss because every input assignment on disjoint slots is available.

On the column vector h define $D_0h=\sum_a c(a)=1$, $D_1h=\sum_a z(a)c(a)=N/4$, $D_2h=\sum_{a_{2:N}} b_1(a_{2:N};A)=\beta$. Use ordered pattern sums, implemented by multinomial weights. The marginal flag probability is $1/4+\beta t_i$. Both majority sites have negative sign, so $p=1/2-2\beta$.

For N from 1 through 8, the supplied files give positive integer multipliers y on selected rows and a denominator m satisfying the full vector identity

$$
 y^\top A=m\,[3N(2N-1)D_2+N D_0+(2N-3)D_1].
$$

Since $Ah\ge0$, it follows that $\beta\ge-(2N+1)/[12(2N-1)]$. This matches the construction. At eight there are 4,426 rows, 241 variables and 232 nonzero weights. See the [integer replay](hierarchy.log). HiGHS interior point minimization of $D_2$ with free columns and the two equalities supplied candidate supports. For the larger denominators the equalities on the selected support were solved over the rationals. Verification uses the saved rows and exact integer sums, independently of solver tolerances.

**Open problem.** Supply such a nonnegative identity symbolically for arbitrary N, find a different inequality that improves the decay rate for all sources, or produce a larger attainable value at N above eight. The construction alone gives no general upper bound beyond the certified range.
