# Can a natural reservoir be identified?

**No natural source is known** that reaches this optimum with localized, genuinely incoming flags. The classical equality theorem is conditional on the abstract process class. Two different experiments below distinguish selected rivals. Neither alone excludes all delayed or ordered devices. The full incoming score still needs its own run.

## Energy and a reversible counterexample

Let K be the number of empty slots. Attach a meter after immutable flags have been recorded. Relative to a blank register at energy $E_0$, an empty result costs $+3\delta$ and a nonempty result $-\delta$. One can choose $E_0\ge\delta>0$. Place a battery on levels 0 to $4N$ with spacing $\delta$, initially at level $3N$. For each retained flag word swap the ready and recorded states in the appropriate energy sector. The battery ends at $4N-4K$. Because the flag word is retained, these are disjoint transpositions and can be completed by identity elsewhere. The unitary preserves energy and is reversible. The inverse resets the meter if the records remain accessible. An independent irreversible log requires its own memory and reset account.

Battery loss in a block is $J=\delta(4K-N)$. Its mean vanishes at e=1/4. With q the pair probability,

$$
 \operatorname{Var}(J)/\delta^2=3N+N(N-1)(16q-1).
$$

At N=3 this is 63/5. This quantity is work transferred into a calibrated memory. Heat, entropy production and irreversible loss do not follow from this formula. A degenerate register can copy the same flags with zero battery noise. Even at fixed gap, a separate fair signed pulse paid into an auxiliary register changes the battery variance by $\delta^2$ without changing its mean or any flags. Monitor every storage channel and its correlations to use the formula. Neither example is a realization of the exceptional incoming junction.

The count itself exhibits a strong effect. At fixed e=1/4, $K/N$ converges in distribution to an equal mixture at 0 and 1/2, so its variance tends to 1/16. Larger jointly prepared blocks do not concentrate at their mean. The block ensemble changes with N. It does not define a stationary time series, spectrum in hertz or irreversible arrow. The ordered control below has the same limiting noise.

## An independently logged selector

Use the previous [one-quantum selector](../LAW-0474/physics.md) with N vertex and N−1 edge modes of equal bare energy. Log the pre-routing tag V or E. Let $r=P(V)=N/(2N-1)$ and let X be the exceptional branch with the same marginal probability. Put $k=P(V,X)$. A permutation of the modes preserves the excitation and bare energy at zero hopping. Apply it **after** recording the tag. Identity gives $k=r$ and interchanging N−1 vertex and edge pairs gives $k=2r-1$. Randomize between them for the full range. The output law is unchanged even under untagged interventions. Treat switches, isolation and the logger as apparatus, and audit any work from enabling couplings. Label permutations say nothing about the energy of a continuously interacting network.

For $N\ge2$,

$$
 p_V=\frac23+\frac{k}{3Nr},\qquad
 p_E=\frac23+\frac{r-k}{3N(1-r)},\qquad
 q_V=\frac{r-k}{4r},\qquad
 q_E=\frac{1-2r+k}{4(1-r)} .
$$

These bounds are sharp even if an exogenous tag is not known to arise from this routing model, provided each conditional process is admissible. To see why, define $w_T=3N(p_T-2/3)$ for each tag T. The central-plane slack is nonnegative for each tag and averages to zero. Each conditional process therefore saturates that plane and $0\le w_T\le1$. Their weighted mean is r, so $k=rw_V$ has precisely the stated range. The [structure theorem](structure.md) gives $q_T=(1-w_T)/4$. This argument fails for a postselected tag that can depend on the settings.

The separate signals are ambiguous but the **joint relation** for a calibrated meter is fixed:

$$
 E[J\mid T]/\delta=N-(2N-1)w_T .
$$

For a score deficit $\varepsilon$ subtract $3N(2N-1)\sigma_T$ on the right, where $\sigma_T=2/3+2(1-2e_T)/[3(2N-1)]-p_T$ and $0\le\sigma_T\le\varepsilon/P(T)$ at the global calibration. This is a relation between a meter mean and a conditional score. It requires no independent identification of the selector with a conserved physical cause.

At the exact optimum the score contrast runs from $-(N-1)/(3N^2)$ to $1/(3N)$. At deficit ε the endpoints widen by $-\varepsilon/r$ and $+\varepsilon/(1-r)$ respectively. These follow by holding one conditional score at its absolute ceiling and using the overall mean. They are attainable up to $\varepsilon=(1-r)/3$: degrade the listener by replacing the fraction $3\varepsilon/(1-r)$ of its blocks with setting-independent draws of the same unconditional flag words. The resulting listener component on those draws scores 1/3. [Exact checks](meter.py) include every integer overlap count through 32.

## Three-node test design

**Primary apparatus.** Retain the [earlier majority run](../LAW-0474/lab.md), independently randomized raw bits, fixed references, a fresh block ID and one prespecified score position per reset. Copy the complete local flag vector to an independent irreversible monitor before releasing any local choice. Audit the time margins, setting independence and channel isolation. Invalid commitments prevent a causal conclusion. Missing flags never count as an explicit empty pattern. Report the attempted, eligible, failed and unresolved denominators. Interleave random route permutations, reversed connections, timing delays, operation on removed positions and extra reset delays. Do not infer the full grouped-intervention assumption from a handful of wiring tests.

**Conditional count test, selected after the proof.** At N=3 and e=1/4 select from a separate series of fair open trials only the input event H that all three slots are uniform. No flag is used for selection. Each slot independently has word 000 or 111 there. The ideal distribution is K=1 with probability 3/5, K=3 with probability 2/5. An ordered control replaces the exceptional position with a listener who raises if its partners differ or a fair coin succeeds. This matches every unconditional flag word. At H it yields K=0,1,3 with probabilities 3/10,3/10,2/5. It can keep the same selector and detector.

Among the first 40 H blocks reject **that matched control** towards the optimum if at most two have K=0. At event rate 0.30 the binomial size is 0.000103. At rate 0.0075, the worst allowed by the row bound at score loss 0.001, power is 0.9966. At rate 0.0175 power is 0.9673. This last number is a sensitivity scenario with one additional percentage point of false events. Count a missing or invalid record conservatively against rejection and suspend inference if settings or selection cannot be verified. The expected cost is $40\times64=2,560$ fresh blocks, since H occurs with probability 1/64. No empirical data support that assumed score loss. It would require independent calibration and uncertainty propagation to certify it. See [witness.log](witness.log).

**Tag test, planned before the sweep.** In a disjoint run record a fixed pair and the tag on every reset. At N=3, identity, independent scrambling and maximal swap give $P(V\mid 00)=0,0.6,1$. A symmetric 1% misclassification changes these to 0.01, 0.598 and 0.99. Among the first 12 explicit double empties at most one V rejects independent routing towards identity with size 0.000336 and power 0.9938. Expect 120 blocks at q=0.1. Validate losses and the tag confusion matrix on independent runs. This conditional sample tests the coupling only. Do not use it to claim a causal violation. The two additional tests have combined false rejection probability at most 0.000439 under their respective nulls with the stated independent resets. Their sample budgets exclude control runs. See [meter.log](meter.log).

**Decisive limitation.** A fixed background controller collecting all settings before it reports flags can reproduce any finite open table using a random seed, including both conditional tests. It fails the timing and intervention premises. This is different from requiring one pass through localized parties with no later readout. A causal model can also pass these two particular tests alone by always recording an empty slot and arranging the tag suitably. A positive result without a trustworthy incoming score cannot establish new physics.
