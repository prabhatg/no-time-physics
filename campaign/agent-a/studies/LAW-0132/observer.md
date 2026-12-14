# A physical forecast about the next block

## Inventory before statistics

Reuse the [three-pulse source](../LAW-0131/observer.md). In its normalized energy units a low attempt spends $129/64$ including the separate bypass. A high attempt spends $177/64$. The difference is eight tokens, each of energy 3/32. Add a finite stock with integer levels 0 through 15. Supply base work plus p tokens at each release. Internal transfer can use the incoming feed directly, so only endpoint stock must fit. A separately paid transfer stage is needed if input and output cannot overlap. The main choice p=5 requires 159/64, and the exact ledger reads

$$159+6s=129+48H+6s'.$$

The feed is a new physical hypothesis. In the finite apparatus each accepted cycle consumes a prepared supply cell, triggered by a local release interlock, with the other end depositing energy into storage or matched absorbers. A preloaded set of 128 cells supplies 318 energy units plus initial stock. A second device must collect heat, restore blank states or supply new ones. No indefinitely operating closed source is derived. The reversible cycles below describe hidden control and stock, without erasing a growing record tape for free.

A short-route or high-setting signal is unnecessary at the forecast contact. Each certified completion advances a local counter and, if H is readable, a high counter. At 64 returns the gate inhibits the next launch until a separate protected record commits the forecast. A missing label has an explicit erasure flag on its independent acknowledgment. The base rule abstains if any past label is missing. A lost acknowledgment can instead leave the system pending. A report is emitted after the next 64 completions. The physical model must exclude overlaps between successive source resets. No chosen sampling instant, dwell, rate, stock, hidden rotor phase or future selector enters the [base rule](observer.py). The counter provides an event index. It is an internal clock in that limited sense.

## Finite-sample theorem

Assume the same unknown integer p in 1 through 7 throughout training and testing, and $s'=s+p-8H$ on **each** completed attempt. Any $8k$ consecutive attempts have count

$$K_{8k}=kp+\lfloor s_\mathrm{start}/8\rfloor-\lfloor s_\mathrm{end}/8\rfloor.$$

Both stocks have the same residue. Thus $K_{8k}$ differs from kp by at most one. For $k\ge3$ rounding $K_{8k}/k$ identifies p. In fact the same 16-bit record 0101010101011011 can occur with p=4 starting at 8 or p=5 starting at 0. Duration cannot resolve it without an extra physical model.

After 64 valid records compute $\widehat p=\operatorname{round}(K_{64}/8)$. For p=5 forecast **39–41 high events**, point estimate 40. The [exact reachability test](reach.csv) uses recursion and powers of the Boolean transition relation. It checks every starting stock and all seven supplies, including selected horizons through one trillion returns. This is finite graph arithmetic. No device was run for a trillion physical cycles.

The strongest conditional claim is

$$\Pr(39\le K_\mathrm{next\,64}\le41\mid\text{valid calibration, unchanged p=5, legal completed branches})=1.$$

There is no assumed distribution over legal branches in this statement. The point 40 minimizes the worst-case absolute loss with error one. If a nondestructive detector also reads the upper-half bit at commitment, low stock gives 39–40 and high stock 40–41. A real-valued midpoint estimate then has error at most 1/2. A required integer guess still has worst-case error one. Reading that bit again at the final boundary gives the exact count from two endpoint bits and the learned supply. This verifies inventory consistency. It cannot independently verify that the expected pulses reached a detector. A hidden battery, feed change, double acknowledgments or leakage can spoil the inference.

**Arbitrary history.** For p=5 write $b_i=5i-8K_i$ for each prefix including zero. Feasible current stocks are precisely $[L,U]=[b_n-\min b_i,15+b_n-\max b_i]$ in integers. The next high is forced if $L\ge11$ and the next low if $U\le2$. Otherwise both are possible. For m more legal steps, sharp extrema are

$$\max(0,\lceil(L+5m-15)/8\rceil),\qquad \min(m,\lfloor(U+5m)/8\rfloor).$$

For the maximum, start at U and spend whenever allowed. After the first forced low the stock lies in 0 through 7 and stays there under that rule. For the minimum, start at L and spend only when forced. After the first high it stays in 8 through 15. The endpoint cases with no such first event give the trivial bounds. [The filter](filter.csv) checks 115 reachable intervals and all horizons through 128, retaining sample rows. This is an exploratory extension beyond the base count policy.

## The same past can require opposite next predictions

Use three eight-event words

- B = 10101101, with five highs, cycles stock 3 or 11 back to itself.
- C = 00101101, with four highs, moves 3 to 11.
- D = 11101101, with six highs, moves 11 to 3.

Repeat $B^8 C B^8 D$ with a uniform phase. This is a single 144-position invertible ergodic permutation. Both positions just before C and D show exactly the same previous 64 bits, $B^8$. The [full enumeration](histories.csv) finds precisely these two positions. The next bit is 0 or 1 with probability 1/2 each, and the next count is 39 or 41, never 40 in this context. These two legal paths prove the minimax lower bound. A randomized decision cannot guarantee better than 1/2 on both alternatives.

The matching context occurs with probability 1/72. The best rule with a full model and 64-bit history achieves 71/72 **overall**. The frozen policy guesses high because the learned mean is above one half, just like always-high in this case. Its overall next-bit accuracy is 5/8 under uniform phase. The one-half result is conditional. A forecaster with all past labels in a longer memory may recover more phase.

In $B^{16} C B^{16} D$ even observing the same current stock 3 and the previous $B^8$ allows a different next bit and future counts 39 or 40. The mate at 11 allows 40 or 41. A complete ordered list of future LAW-0131 winners is therefore unidentifiable from the base records. Their count transfers under the intact interaction and readout model. Reversing the word and replacing stock by 15 minus stock preserves legal reversed transitions. The drive direction and fresh tape are extra information defining the observational arrow.

## Per original 128-shot preparation

Independent illustrative availability .95, memory survival .98, final report .98 and binary-label survival .99 per shot. The ready counter is assumed reliable even when labels are erased. Failure attribution is disjoint in the order shown. [Exact ledger](loss.csv)

| Outcome | Probability |
|---|---:|
| Assembly unavailable | .0500000 |
| No forecast due to lost calibration | .4506833 |
| Forecast revoked | .0099863 |
| Future count unverified | .2321400 |
| Terminal report lost | .0051438 |
| Verified interval success | .2520465 |
| Verified interval error under the premises | 0 |

With reliable stock endpoint bits instead of 64 future labels the verified fraction is .4795437. Two stock readings with independent .99 availability give .4700008. This changes the instrument and information budget. Erased and incorrect records are different failure modes. Unflagged flips, feed failures and nonreturns require separate treatment. In particular a terminal report cannot certify the end of an indefinitely silent branch.
