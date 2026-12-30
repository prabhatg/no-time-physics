# A local rule for regular outputs without a schedule

## Dynamics, inputs and records

Give a local device three states. E is ready, F has already emitted, and P owes an emission. A contact is a physical exchange that consumes the active state and enables the next exchange. Let 1 record an output and 0 a silent contact.

| State | Allowed successor, record and conditional probability |
|---|---|
| E | F with 1, probability 1/2. P with 0, probability 1/2 |
| F | E with 0, probability one |
| P | E with 1, probability one |

Starting at E, two contacts always produce 10 or 01. This pair is called a cell. Each contact has a predecessor and a local successor. The probabilities and state graph define a measure on finite prefixes without specifying any holding times. With a separate reference or second device, use local arbitration weights at a common junction. Disjoint updates commute when they have no shared resources. A shared junction must physically arbitrate. This prescription supplies an arrow, interactions, causal adjacency, available fuel and random outcomes. It does not explain the initial event or why a particular substrate implements these transitions.

For a physical implementation the first contact can load one excitation from a donor. The device immediately releases it or holds it in P until a closing exchange. Both paths transfer exactly one excitation, with receiver and donor receiving opposite changes. A silent close still requires an interaction. To be reversible the successor must preserve distinguishable earlier histories in the outgoing systems or an ancillary memory. Returning to E alone erases which path was taken. A physical phase mark on a probe with generator G applies $\exp(i\phi G)$, with the sign specified by the measured coherence. One may realize a coherent dilation using orthogonal outgoing tags recording early versus late and then trace them out. Erasing the tags coherently can change this classical mixture. There is no isolated unitarity claim for the three-state graph.

Write $z_j=0$ for early and 1 for late, drawn independently. Output j sits at local contact $2j-1+z_j$. Thus

$$
G_j=2+z_{j+1}-z_j,\qquad
P(G=1,2,3)=(1/4,1/2,1/4),\qquad
\operatorname{Cov}(G_j,G_{j+1})=-1/4.
$$

The variance is 1/2 so the lag-one correlation is **−1/2**. More distant gaps are independent. A sum of l gaps has variance 1/2 for every positive l, versus $l/2$ for independent gaps with the same marginal. Two consecutive gaps of 3 are impossible. The count M after n contacts satisfies $|2M-n|\le1$ from E. A typical observer sees only outputs or a phase. The formulas involving G require access to silent contacts too.

## Is there a hidden clock?

For a finite irreducible stationary Markov device with a binary output b per contact and mean 1/2, the variance of M divided by contact count tends to zero **if and only if** $2b-1$ sums to zero around every directed cycle. Equivalently $2b-1=H_{\rm next}-H_{\rm current}$ for a bounded integer height H. Consequently height parity toggles on every contact. Perfect relative regularity requires an internal two-phase state even if the microscopic events have no assigned durations. The [mathematical audit](math-audit.md) proves the equivalence, including periodic chains, by separating a martingale from a telescoping endpoint.

In this device $(H_E,H_F,H_P)=(1,2,0)$. For a span L, counting walks on the path graph gives the binary placement entropy ceiling $\log_2[2\cos(\pi/(L+2))]$ bits/contact. Span one forces alternation and has zero placement entropy. Span two admits at most half a bit per contact. Independent fair placements attain it. This gives a **conditional selection principle** for the rule if nature minimizes the span and requires a full bit of information per output in its placement. It supplies no reason nature must choose either criterion. Reading a placement requires joint access to the contact history. An independent output label is another possible coding resource. Do not charge the same bit twice or infer a communicated bit merely from a local random decision.

## Which regularity survives a separate clock?

If contact and reference weights are A and R, a race ending at reference count N has a geometric number of contacts between successive reference marks. Its probability generating function is $[1+(A/R)(1-z)]^{-N}$. A timed pair of independent Poisson processes with these rates reproduces that law. In the sharp reference limit $N/R=t$, $R\to\infty$, the contact count is Poisson with mean At. The equations for the race use just the ratio. Actual comparisons in seconds require external calibration.

At $A=2J$, conditional on an even contact count $2l$ the output is l, and at $2l+1$ it is l or l+1 equiprobably. Therefore

$$
E M=Jt,\quad \operatorname{Var}M=Jt/2+(1-e^{-4Jt})/8 .
$$

The Fano factor tends to 1/2 even though it vanishes relative to a fixed contact count. If $L(z)$ is the contact-count generating function at any stop independent of the offset choices and $v=e^{i\phi/2}$, the phase gain is

$$
C=\cos^2(\phi/4)L(v)+\sin^2(\phi/4)L(-v).
$$

This follows by separating even and odd counts. The two nonnegative coefficients sum to one. See the [independent derivation](atom-audit.md) and [tests](atomcheck.log). A count-driven oscillator can acquire relative order and suppress noise without producing an absolute second.

### Sharing a reference, after the primary comparison

Use three competing local events with weights $1-c,1-c,c$ for a private contact, private reference count and joint increment. Normalize all three by $2-c$. There is no independent time variable. At N reference counts,

$$
L(z)=\left[\frac{1-c+cz}{1+(1-c)(1-z)}\right]^N,\quad
E n=N,\quad \operatorname{Var}n=2N(1-c).
$$

Each recorded reference event includes a joint contact with probability c, preceded by geometric private contacts. The numerator and denominator encode these two contributions. At c=1 all contacts are shared. At c=0 both streams are noisy. The latter is a different reference from the sharp gate used in the primary test. For even N and full sharing the ideal output magnitude equals one. The fixed-mean comparison is sensitive to which clock stops the experiment.

At the frozen Cs parameters take N the closest even integer to $2Bt$. For the unweighted and weighted lower amplitude endpoints at 20 s the **necessary** sharing fractions in this exploratory model are about .786 and .835 respectively. They are obtained from the magnitude envelope, not measured correlations. The envelope for each unit phasor z follows by squaring the numerator and denominator. For $d_z=2(1-\operatorname{Re}z)$ its squared per-count ratio is $[1-c(1-c)d_z]/[1+(1-c)(2-c)d_z]$. The slow branch increases with c here. The fast branch can have a zero near c=.5, but below c=.75 both branches are already much too small and above .75 both increase. No visibility observation alone proves this model.

**A prospective intervention.** For a fully shared reference independently keep a fraction s of the reference tags and stop at the nearest integer to sN accepted tags. The contact-count generating function becomes $[sz/(1-(1-s)z)]^{\mathrm{round}(sN)}$. At the 20 s equivalent exposure reducing s from one to .95 gives a visibility ceiling .5215 and at .5 gives $4.24\times10^{-6}$, before ordinary loss. [Numerical replay](shared.log) includes 64 checks. This would require control of the hypothesized stream. Changing a laboratory stop itself introduces timing noise. Compare a second independent oscillator, match the actual duration distribution and repeat with unthinned replay. An ordinary timed source sharing the very same contacts reproduces the prediction. A global shared update across separated systems needs a causal mediator, common preparation or a specified propagation delay.

## A test with no timestamps and no silent-contact detector

A rival independently draws two bits at preparation and repeats those two offsets indefinitely. It has the same one-gap probabilities and **every isolated-hold gain** for the same exposure map, since only the last unfinished cell needs a random offset. Two successive gaps sum to 4 with probability one for that rival and 1/2 for fresh choices. At contact 1 and contact 5 an echo of the output-count difference has magnitude $\cos^2(\phi/2)$ for fresh choices and one for replay. This assumes access to internal contact stops. Independent later labels can mimic output entropy without causing the actual placements.

Instead couple two devices A and B to a fair router. At launch both are E and the sources have independent seeds. A routed contact updates one device and consumes its predecessor. Only the acknowledgment enables a fresh fair routing choice. The collector writes a label solely on an output. Stop at the eighth label. Keep the order and erase all timestamps, silent contacts and offset bits. Read this as a test of materials implementing this causal graph, or a controlled emulator, with no claim that an actual gravity channel is routable.

* [Exact recursion](race.py) sums silent continuations and gives all probabilities for both eight-letter distributions. Through three labels both agree. At four, ABAB has probability 811/8192 for fresh versus 193/2048 for replay. The total variation at eight labels is 1367805/16777216.
* Freeze as positive the strings with larger probability under fresh choices. [Full list and power](race.log) use 0 for A and 1 for B. Positive probabilities are .519721806 and .438194275. At least 245 positives in 500 independent launches rejects two-bit replay at .011202 with .91538 power for fresh choices. An [independent check](race-audit.md) counts the shorter words and the binomial tails using integers. This is a forecast.
* Count all preparations. In the ideal model at most 17 contacts suffice to reach eight outputs. Treat missing sequences as nonpositive for a conservative rejection of replay without replacement, provided deletion only removes otherwise intact trials. Misordered or spurious records have to be modeled separately. A 1% symmetric label error changes replay's positive probability to .44610 and requires recalibrating the threshold. Swap paths, randomize launch gaps, test simultaneous requests and vary return delays. Overlapping launches without unique identities invalidate the statistic. Acknowledgments and reset memory cost physical resources.
* **Second rival.** Repeating seven random bits on each branch matches *all* eight-label probabilities. The ninth label can separate them in principle. See the [proof and example](race-audit.md). A finite sample cannot certify ongoing creation of randomness against unlimited prerecorded memory. A timed simulator can execute exactly the same conditional transitions, including feedforward under the same interventions. The test separates mechanisms under specified resource limits. It cannot prove the absence of an underlying clock.
