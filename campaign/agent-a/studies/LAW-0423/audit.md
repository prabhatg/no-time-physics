# A monitored protocol and the cost of keeping the result

[Fixed plan](protocol.md) · [Code](audit.py) · [Output](audit.log) · [Independent derivation](audit_check.md) · [Apparatus attack](phys423.md)

## A random energy challenge

After the five preparations are committed, an independent common switch selects signal with probability p. Otherwise test all five for excitation in the energy basis. Any detected excitation, missing audit or invalid operation aborts the entire run without rejecting locality. After 24 signals, reject for at least 17 perfect rounds only when **all 24** are complete. Timeout at 6,000 attempts also yields no rejection. No restarts. Keep all failed and timed-out campaigns in the denominator. A signal that fails to give a valid record is a failed signal. Fresh preparations are required after destructive tests. If the flag is known to the source in advance it can send ground states on tests and predictable classical bits on signals. The rejection probability can then approach one.

Use a trusted switch independent of the state and the devices conditional on every prior history. A broadcast must leave all five committed states sealed until the setting is applied. A shared protected random tape, control pulses and verified synchronization would be extra resources. The gate does not emerge from the qubits. Any allowed evolution from commitment to measurement must preserve the stated energy and readout assumptions, or be incorporated into the calibrated instrument. No part of this procedure establishes independence from nothing.

With A and D as in [the energy calculation](mechanism.md), a passed audit at the same signal count returns to a state with continuation bounded by W. For each excitation e the Bellman upper bound needs

$$
p(A+D\sqrt{e(1-e)})+(1-p)(1-e)W\le W .
$$

Put $t=\sqrt{e/(1-e)}$. The smallest W satisfying the inequality is

$$
\max_t\frac{A(1+t^2)+Dt}{1+t^2/p}
=\frac{(1+p)A+\sqrt{(1-p)^2 A^2+pD^2}}{2}.
$$

Use the continuous limit at e=1. [Lean](Work.lean) gives the square certificate for the upper bound. Equality occurs at $t=pD/[2(W-pA)]$ when the denominator is positive, with zero-value nodes handled separately. The two-apex attack excites both sites jointly, so the audit failure probability really can be e rather than five independent chances of failure. Reprepare until a signal or abort. A capped decision substitutes the previous-attempt continuation for W on the left before optimization. The [independent checks](audit_check.log) also use shorter horizons and integer brackets.

|Signal fraction|Maximum false rejection, cap 6,000|Unlimited envelope|Mean attempts to 24 signals without abort|Power with independent .0001 bad audit per site|
|---:|---:|---:|---:|---:|
|.01|.03394508|.03394508|2,400|.28573|
|.05|.04283408|.04283408|480|.72595|
|.10|.05624300|.05624300|240|.81780|

The last column assumes independent signals with perfect-round probability .8. It includes abort and timeout. The .10 row fails the .05 size requirement in this design. At p=.05 an ideal alternative would yield .91083 power. To retain .90 power in the stated independent model the per-site bad audit rate must be at most about $5.25\times10^{-6}$. At .0001 only .7970 of campaigns complete, .72595 reject, .07107 complete without rejection and .20298 abort or time out. For a finite cap, if $a=(1-p)(1-f)^5$ for per-site bad fraction f, the completion probability is $\sum_{j=0}^{5976}\binom{23+j}{j}p^{24}a^j$. Accounting for failed campaigns is essential. Real detector efficiencies need a conditional lower bound. A 90% excitation-detection guarantee raises the p=.05 envelope to .04412.

The independent flag settings consume an expected $24 H_2(p)/p$ Shannon bits for unlimited attempts without abort, about **137.47 bits at p=.05**. This is a resource illustration for that exact scheme, not an entropy lower bound for all certifications. At 5×24=120 public bit outcomes the design does not establish net creation of private randomness. The acceptance statistic certifies neither a long private output string nor permanent storage.

## When the meter has hidden memory

The finite [conservation-law construction](phys423.md) has the same mean energy transfer, identical repeatability and accessible classical-record instrument in two realizations. A known exterior sign can still shift a ground-state guessing probability from .50000 to .52236. Finite ladder states with the same levels, two three-state record cells and identical energy book-keeping realize the example. The observer cannot read both latch copies coherently or access the sign jointly with the output during calibration. These resources would enable additional tests. This counterexample defeats using source energy alone when the measuring device itself is untrusted.

**Exploratory second audit.** On nonsignal attempts choose energy test or meter test with equal probability. The latter replaces the source alone with an equiprobable known ideal bit eigenstate, preserving the meter and its correlations with the exterior. Score a failure for an incorrect meter result. No source or meter may learn which test is selected except through the prescribed probe input. This requires a trusted replacement, phase reference and label isolation. The following loose bound handles correlated pre-existing source and meter states.

Let f be this meter error probability at a late station, e the original excitation, and $r=(e+f)/2$. In the normalized ground branch let the corresponding calibration error be $f_g$. Linearity under source replacement gives $(1-e)f_g\le f$. With a binary contraction M the [orthogonal-projection argument](phys423.md) bounds ground guessing advantage by $\sqrt{f_g(1-f_g)}$. The excited branch contributes at most e/2 in advantage and the off-diagonal term at most $\sqrt{e(1-e)}$. Thus

$$
q-\tfrac12 \le \sqrt{1-e}(\sqrt f+\sqrt e)+e/2
\le \sqrt{e+f}\big(\sqrt{2(1-e)}+\sqrt e/2\big)
\le \tfrac32\sqrt{e+f}.
$$

The last inequality is Cauchy with coefficient vector $(\sqrt2,1/2)$. The full audit fails with probability at least r. Using $\kappa=(1-p)/p$ and maximizing $(A+3D\sqrt{r/2})/(1+\kappa r)$ bounds the retry value by

$$
\min\left\{b,\ \frac{A+\sqrt{A^2+4.5D^2/\kappa}}{2}\right\},
$$

where b is the success continuation. The minimum is valid because no branch can beat b after a signal. For p=.01 the resulting upper bound is .04129. At p=.05 it is .08937, inconclusive. The largest sufficient p for .05 is about .01839. This bound is not claimed sharp. It does not apply to side channels, hidden setting access or mismatched reference loading. It replaces an ideal meter assumption with other physical trust assumptions. The second audit was derived after seeing the apparatus objection. It needs independent review.

## Finite duration, energy and overwrites

The energy-conserving involution in the audit returns a perfect blank at twice the writing time if the interaction stays on. A hand-selected snapshot at the first peak can therefore label a completely reversible process as final. For its sinusoidal gate, keeping the chance of failing to leave the blank below .001 requires stopping within about 2.01% of the first peak time. Switching and preserving are separate operations. There is no autonomous stop derived here. If launches overlap a changed ladder or an uncleared latch, the fresh-meter assumption fails. The model allows history-dependent preparations but requires the stated conditional readout property. A reverse interaction can erase the record. Late edits must be detected or independently bounded.

For a finite illustration take a 5 GHz gap at 20 mK. Ground-state pinching raises internal energy by $1.657\times10^{-24}$ J. In the ideal-contrast sine family 79 initial mean ladder gaps are $2.617\times10^{-22}$ J. This reference energy is not all consumed. Blind isothermal reset of a fair degenerate bit without side information has reversible lower limit $k_BT\ln2=1.914\times10^{-25}$ J. A coherent copy can be uncomputed with a retained source. Erasure, input preparation, measured backaction, controller energy and heat exported must be recorded separately. None sets a universal cost of elapsed time.

As an explicit storage model let M independent bits flip at symmetric Arrhenius rate $\gamma=\nu e^{-B/(k_BT)}$. The probability that **any** bit changes by a deadline t is $1-e^{-M\gamma t}$ when every flip counts as revocation. A bit sampled at t instead differs with probability $(1-e^{-2\gamma t})/2$, which ignores even numbers of flips. To limit any revocation to δ, require $B/(k_BT)\ge\ln[M\nu t/(-\ln(1-\delta))]$. At t=1 ms, ν=1 GHz and δ=.001, this is 20.72 for one bit or 27.12 for 600 cells (24×(5 input labels + 20 guesses)). A barrier is not dissipated work. No audit logs, timing margins, redundant cells, flags or heat from continuous monitoring are included in 600. Correlated errors or assisted overwrites defeat the independent example. A bound on an undetected failure anywhere in a campaign must be **added** to its false-positive budget. A verified invalid campaign cannot count as a positive result.

[Scale and retention calculations](summary423.log). This model supplies a thermal reservoir, switching, attempt rate, reference and deadline. A finite closed apparatus can store a readable record over a specified interval, but exact permanence under unrestricted reversals has no such guarantee.
