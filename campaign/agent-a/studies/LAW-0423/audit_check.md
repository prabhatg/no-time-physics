# Independent check of the interleaved energy test

The author supplied the Bernoulli protocol, an uncapped ratio recurrence and the three signal probabilities. I independently reduced that recurrence to an eigenvalue, derived a capped version and tested both without the author’s numerical answers or scripts. [Integer code](audit_check.py) · [Brackets](audit_check.log)

## A second derivation

The current five-qubit state must be committed before a trusted independent flag chooses signal with probability p. The choice must remain independent conditional on the full past, the devices, and the source state. Each read applies the specified observable to **that same state**. Failure, missing audit outcome or late audit aborts without rejection. A failed signal cannot be discarded. Every signal counts toward 24. Rejection requires 17 perfect signals and completion of all 24 without an audit failure. Repeating aborted campaigns until one rejects would invalidate the size bound.

Let a and b denote optimal continuation values just after a failed and a perfect signal, with $A=(a+b)/2$ and $D=b-a\ge0$. The one-late-endpoint population e bounds perfect-signal probability by $1/2+\sqrt{e(1-e)}$. By the union of excitation events the all-ground audit can pass with probability at most $1-e$. Both limits hold simultaneously with equality in the paired-source construction in [the first audit](math423.md). Both apexes are excited together on an energy measurement. There is no factor of five improvement from independent tests on correlated inputs.

With unbounded attempts the continuation after a passed audit is W for the same signal count and success count. Rearranging the one-step Bellman inequality gives the maximal ratio over e. Substitute $t=\sqrt{e/(1-e)}$ to obtain

$$
W=\max_{t\ge0}\frac{A(1+t^2)+Dt}{1+t^2/p}
=\frac{(1+p)A+\sqrt{(1-p)^2 A^2+pD^2}}2.
$$

The last expression is the largest eigenvalue of a two-by-two matrix with diagonal A and pA and off-diagonal $\sqrt p D/2$. Its top eigenvector can be chosen nonnegative. The cost of audit failure and the signal advantage must be traded off on each attempt. The optimal strategy can reprepare the same pair after a successful energy test until a signal occurs at that node. Independence of flags and p positive imply that infinite unresolved survival has zero probability. The argument remains an upper bound for history-dependent states because it is a conditional inequality at every node.

With one fewer physical attempt available, let c be the value after a passed audit at the same node. The cap changes the recursion to

$$
W_n=pA+\tfrac12\left[(1-p)c+\sqrt{((1-p)c)^2+p^2D^2}\right].
$$

Terminal values are zero at timeout except for completed campaigns. The shortfall versus the uncapped optimum is at most the probability that an independent binomial count of flags by the cap is below 24. The code uses fixed-point upper and lower recursions with integer square roots. It checks gap widths below $10^{-17}$ before display and the cap shortfall inequality. The uncapped value increases with p by the ratio form and monotonicity of the continuation operator. At p=.05 the uncapped null rejection supremum is .0428341. The maximum p at size .05 is .07795888591 and at size .04 is .03798048758.

## The physical price of the flag

Each attempt needs five preparations, a joint flag inaccessible until commitment, trusted local switches and final records of test outcomes. A centrally broadcast flag consumes time. A predetermined common list correlated with the source can defeat the premise, as can rotating a source out of the ground state after learning the flag. A source that knows the setting beforehand can supply only ground states to the audits and predictable Z values on signal attempts. These are limits on what the audit certifies in a closed apparatus.

If the abort probability is at least ηe for every state and every history, replace p by $p/[p+η(1-p)]$ **in the uncapped formula** for an upper bound. The calculation for η=.9 is illustrative. A measured average detector efficiency alone does not imply this conditional lower bound. False positives reduce the utility of the trial. In an ideal ground-state design with independent false-positive rate f per site on every audit and no other failures, the probability of retaining an uncapped campaign is

$$
\left(\frac{p}{p+(1-p)[1-(1-f)^5]}\right)^{24}.
$$

At p=.05 and f=.0001 this is .7970. With independently perfect signals at probability .8 the corresponding power is .7259. The .8 alternative is a sensitivity benchmark with no mechanism proposed. Finite storage, stochastic preparation failures, finite deadlines and timeouts can reduce it further. The calculation never distinguishes emergent and fundamental descriptions with matched instruments.
