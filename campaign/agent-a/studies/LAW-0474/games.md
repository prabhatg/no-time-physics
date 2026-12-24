# When does one exception explain the score?

## A budget with an operational meaning

Let f be the weight of arbitrary admissible blocks in a mixture whose remaining blocks have a causally ordered incoming implementation. Each component must respect closure, but only the final mixture has to match the observed calibration. This matters. Maximizing the [three-plane bound](theorem.md) over e gives $p\le2/3+1/(3N)$. The ordered component has $p\le2/3$. Consequently every decomposition satisfies

$$ f\ \ge\ \max(0,3N(p-2/3)). $$

**At the optimal score for a given e this is sharp.** The four-vertex construction attains it with one exceptional position on exactly this fraction of blocks. It is a lower bound for an arbitrary observed table, and a minimum over sources attaining the optimal pair of summary statistics. It need not be the minimal decomposition of a specified table. The quantity is dimensionless, game dependent and observable under the timing and access assumptions. We have not established monotonicity under a general resource theory or an additive conserved charge.

At fixed $0<e<1/2$ in the central regime,

$$ N(p_{\max}-2/3)=\frac{1-2e}{3}+\frac{1-2e}{3(2N-1)}. $$

The limit is 1/6 only at e=1/4. At e=0 the left branch gives zero excess for every N. Taking e to zero after taking N large gives a different scaled limit.

## A counterexample to fixed-calibration dilution

Agent B asked whether the single-use advantage at the same calibration divided by N, optionally multiplied by a probability, always caps the gain. Set **e=1/16**. The one-use optimum is 3/4 and the causal ceiling 2/3 is attainable by mixing the listener with uniform nonempty flags. At N=4 the proposed bound gives $2/3+1/48=11/16$. The exact optimum is still **3/4**, attained by one exceptional slot and three nonempty slots. The maximum stays at 3/4 for N from one to four. At five it becomes $79/108$.

The mistake is requiring the exceptional position to have the average calibration. It can spend the entire block's empty-return allowance. The uncalibrated one-use advantage is 1/3 and the corresponding bound survives for majority. The violation of the fixed-calibration version does not exhibit decay slower than inverse N at fixed e in the large-N limit. We stop the universal physical inference here. The comparisons below test how far the actual theorem travels.

## Three game checks

|Game and calibration|N=1|N=2|N≥3|
|---|---:|---:|---:|
|Cyclic, private, e=1/4|1|7/10|2/3|
|Cyclic, clamped, e=1/4|1|2/3|2/3|
|Four binary sites with control, e=1/4|1|7/9|$2/3+1/[3(2N-1)]$|
|Ternary mixed pairs, e=1/4|2/3|2/3|2/3|

**Cyclic.** The words 100, 010, 001 require B, C, A respectively. A single slot can flag site i iff the preceding bit is one and the next zero. There is exactly one fixed point for all 64 deterministic local strategies in [games.py](games.py). For two and three slots use the preceding [integer certificates](../LAW-0473/proof.md) and [results](../LAW-0473/gate.log). The private two-slot example has only single-slot proper removals, which it passes. The three-slot bound already holds with the weaker removal down to one. Every larger admissible block restricts to three. The fixed-order witness in LAW-0473 works for all N. No need to rerun a large optimization. Clamping the references between rows would change the class.

**Four binary sites.** D supplies an independent control bit in each slot. The game uses $(x_A\oplus x_D,x_B,x_C)$ and pays for a majority flag among A,B,C on mixed words. D has a fixed zero incoming flag by design. This is a controlled extension with a sender, not a four-way symmetric game. Retain arbitrary joint local operations and full subset removals. Clamping the whole D column leaves an admissible three-site process with a known settings relabeling. Its bound uses the conditional empty rate. Average over D and use concavity of the minimum of affine functions. Conversely, feed D's choices as the local relabeling into the three-site maximizer. Because D receives no feedback, its stochastic response can be sampled first. This proves equality for every N and e. It tests additional control and gives no independent evidence for universality.

**Three ternary sites.** Sample the three-digit alphabet uniformly at each site. Score only the 18 words with exactly two distinct symbols. Win on a majority flag. Write $q_i(u_j,u_k)$ for the flag probabilities, independent of the lab's own choice. On the six all-different words their sum per word is at most one. Each ordered pair of different partner values contributes once in those six sums and twice in the 18-word numerator. Thus $18p\le12$. Even a singleton cannot violate this ceiling. Choose one listener uniformly for the whole block. It flags whenever the two partners differ, and with probability 1/4 when equal. Its unconditional flag probability is $2/3+(1/3)/4=3/4$, giving e=1/4 and the desired score. This is an ordinary order valid at all N. The ternary game uses logical choices directly. There is no claim of identical masked pair records across different alphabets.

[Z3 results](games.log) include 12 arbitrary-real calibration exclusions, 36 complete segment checks, the ternary objective and witness, the dilution failure and a scalar ordered countermodel. These test stated reductions. They do not enumerate all causal games.
