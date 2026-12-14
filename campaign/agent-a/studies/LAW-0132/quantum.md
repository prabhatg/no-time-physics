# Monitored returns, energy branches and missing records

The classical model only constrains what an observed branch costs. A quantum completion must specify what counts as a return, what is measured and which alternatives can interfere. For context see [Grünbaum et al. on recurrence for discrete time unitary evolution](https://arxiv.org/abs/1202.3903). Our ideal return channel and the explicit trap below are model choices. No equivalence between repeated measurement and unmonitored unitary recurrence is assumed.

## A stronger result than mean balance

Let S have levels 0 through 15 in token units. A completed-return instrument has branches $K_{h\alpha}$ with binary h and optional ancillary index α. Assume

$$\sum K_{h\alpha}^\dagger K_{h\alpha}=I,\qquad [S,K_{h\alpha}]=(5-8h)K_{h\alpha}.$$

This enforces a distinct energy shift on each realized record. With $\Phi^*(X)=\sum K^\dagger X K$ and $F=\sum_\alpha K_{1\alpha}^\dagger K_{1\alpha}$,

$$\Phi^*(S)=S+5I-8F,\qquad
\frac1N\sum_{j=0}^{N-1}(\Phi^*)^j F=\frac58 I+\frac{S-(\Phi^*)^N S}{8N}.$$

The remainder has operator norm at most $15/(8N)$ by positivity and unitality. No contraction of the ordinary Hilbert–Schmidt norm was assumed. The phase $Z=\exp(2\pi iS/8)$ obeys $\Phi^*Z=e^{2\pi i5/8}Z$. Long-run averaging coexists with an undamped periodic operator.

For a word containing k highs, the product of Kraus operators shifts S by $5N-8k$, by the product rule for commutators. It vanishes if the displacement exceeds 15 in magnitude. Thus **for every coherent input**, no 64-record word outside 39–41 has nonzero probability. This statement requires the branch condition, stronger than the equation for the expected stock alone.

## An exact instrument

Use $K_0|s\rangle=a_s|s+5\rangle$ and $K_1|s\rangle=b_s|s-3\rangle$. Drop terms with zero amplitude. The pairs $(a_s,b_s)$ are (1,0) for s<3, (3/5,4/5) for s from 3 to 10, and (0,1) above. The two outcomes can be stored in orthogonal outgoing work bins and a fresh memory. With the common feed this is an energy-preserving isometry into a larger space. An implementation requires prepared inputs, output storage and a suitable completion on each total-energy sector.

[Exact branch counts](quantum.csv) propagate integer probability numerators over a common denominator $25^N$ for every initial level, with a separate Heisenberg recurrence for the first moment. At 64 complete records the selected cases are

| Initial stock | 39 | 40 | 41 |
|---|---:|---:|---:|
| 0 | .68873593 | .31126407 | 0 |
| 15 | 0 | .18672651 | .81327349 |

Words act by weighted shifts, so coherences between distinct initial stock levels cannot change these word probabilities. The endpoint-bit test respects those probabilities in this instrument. A more general memory could be disturbed. Reversing the sign of the interior high amplitude preserves all classical histories. On an interior input, coherently recombining the two *joint stock and work states* in their symmetric direction would instead give 49/50 or 1/50. This requires indistinguishable paths after erasure of which-branch records, joint control and a phase standard. Neither sign can be inferred from the return mean.

**Hidden apparatus cost.** A bare 16-state unitary with only those transitions and no fresh output channel would map each two-level residue fiber to the next by a triangular unitary matrix. Its diagonal phases cannot mix the two layers. The unique [permutation structure](unitary.csv) then gives one eight-event pattern per residue origin. Nontrivial switching requires additional degrees of freedom. The 144-cycle source contains such a hidden phase. A reversible logical ring is not a self-recharging power system.

## Failures of the weaker forecast

A channel with $K_0=\sqrt{3/8}\,I$ and $K_1=\sqrt{5/8}\,I$ keeps S fixed. It obeys exactly the expected-stock equation yet independently tosses a biased coin. The 64-count coverage of 39–41 is only **.3011033592** by the exact binomial sum. Paying for all these outputs would require an extra reservoir able to supply 192 or absorb 320 tokens in the extreme words. That model violates the original closed branch ledger.

If each high label disappears with probability one half but the apparatus still returns, only 5/11 of surviving reports are high in the limiting ratio under independent erasure. If instead one half of the high branches terminate in an orthogonal trapped state, returning Kraus operators are $K_0,K_1/\sqrt2$. A second high branch transfers the remaining norm and energy to the trap. The probability of completing 64 consecutive steps is $\mathbb E[2^{-K_{64}}]$ under the intact law, between $2^{-41}$ and $2^{-39}$. It is $1.53590\times10^{-12}$ from stock 0 and $5.39661\times10^{-13}$ from stock 15. All successful runs still satisfy the count interval. A claim conditioned only on success would conceal near-total experimental failure. Without a physical terminal marker the observer cannot diagnose a permanent trap merely from a lack of activity.
