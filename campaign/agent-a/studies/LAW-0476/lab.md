# Prospective natural tests

Each primary below belongs to a separate experiment. Select it before accessing any new data. Reproduce all sign calibrations on hidden injections. Report every attempted block, uncertainty from calibration, invalidity, loss and correlations. Withhold inference on a failed qualification. Budget and statistical assumptions are in [the ranking](ranking.md). The quoted powers assume the stipulated sources and noise. No new measurements were made.

## 1. Terrestrial spin or rotation?

A nuclear-spin laboratory can start with the [liquid xenon–hydrogen pilot and two-sign inversion](../LAW-0456/experiment.md). Use signed up/down half differences in nHz. Dither fields for shielded gyromagnetic ratios. Randomize ABBA/BAAB, alternate density, temperature and field polarity, record local gravity and axis, reverse preparation separately and add horizontal shams. Require run SE ≤0.22 and total bias ≤0.10. Stop on an unqualified pilot. Reject zero for magnitude above 0.666683. A value plus that uncertainty in magnitude below 1.5035 excludes the locked pilot set. An intermediate value can reject both.

Use fresh Xe/H and Xe/He data for the signs. Collect 64 independent blocks per channel within 80 attempts, SD ≤0.24 per block and bias ≤0.015 on each mean. On every one of five Xe maps invert the response and require both $\hat k_p>c_p$ and $-\hat k_n>c_n$ with $c_i=.015\|R_i\|_1+2.57583(.03)\|R_i\|_2$ for inverse row R. This tests a prespecified direction. The union bound in [verdict.py](verdict.py) covers ten missed inequalities and both campaign failure allowances. The pilot reuses no replication records. Correlated rig errors invalidate the independent noise calculation. [Ne–He alone](spin-audit.md) is a separate 240-hour prospect with absolute cutoff 0.27623 nHz, dependent on rotation control.

**New three-channel comparison.** Co-mount the instruments and synchronize complete reversals. For the three pairs Xe/H, Xe/He and Ne/He let the readings be x,u,v, ratios h,y,z and nuclear frequency shifts X,H,Y,N. Use the same helium response throughout. For example $x=X-hH+(1-h)\Omega$ after magnetic subtraction. The nuisance Ω is the same signed rigid rotation projection in all three instruments. With $w=(y-h)/(1-z)$ form

$$
 C=x-u-wv,\qquad (1-z)C=(y-hz)Y-h(1-z)H-(y-h)N.
$$

Xe cancels even if the common nuclear matrix element is unknown. The rotation cancels only if it is shared. Verify the null by a known rigid rotation, field injection, swapped cells and deliberately mismatched tilts. Use the full covariance of reversal means. Differential Xe chemistry, phase lag, quadrupolar shifts and field gradients remain. [Lean](Work.lean) gives the residual from unequal rotations. The [calculator](joint.py) accepts an optional JSON path with mean vector, covariance matrix and independently established total projected bias bound as described in its header.

|Hypothesis|x|u|v|C in nHz|
|---|---:|---:|---:|---:|
|Energy centre with arbitrary common rotation removed|0|0|0|0|
|Opposite ±0.6377|−2.39966|−2.06639|−0.59354|+0.09050|
|Common +1/2|4.96985|1.94186|0.63323|2.57589|
|Pinned ±1/3|−1.25433|−1.08013|−0.31025|0.04731|
|Two alternate axial transfers|−2.024, −2.151|−1.871, −1.954|−0.533, −0.556|0.228, 0.192|

Reject zero for $|C|>0.013304$ and test fixed-point compatibility with that same half-width. This assumes projected SE ≤0.004 nHz and absolute bias ≤0.003. A fitted common coefficient can imitate this single projection. Opposite slopes with free scale cannot be separated from one another. Joint inversion needs the independent axis data. A third precision problem is more serious. The response coefficients for proton and neutron are 2.64685 and 2.50493, nearly canceling for opposite spins. Changing the Ne neutron fraction from .196 to .176 moves C to **−.00431**. The sign changes at .17691. To keep the error from this source alone below .003 nHz requires absolute precision about .00063. This is a sensitivity test, without a probability distribution on nuclear theory. An unknown calibration destroys the fixed prediction. Even if the other arms were noiseless, white extrapolation of independent Ne noise needs about 64,306 live hours at published resolution. The standalone Ne transfer uses −.027 instead of −.030 for He proton content. [Both consistent joint choices](joint.log) are reported. No second evidence factor comes from recycling these data.

The [mechanically driven variant](physics.md) uses a different physical hypothesis and an independent apparatus. A static signal without the driven response can reject this extension while leaving the old axial ansatz alive.

## 2. The strongest committed ordered rival

Let A then B then C receive independent N-bit choices, each after its entire local vector is committed. For a fixed slot let r be the probability A or B already raised its flag. At most one can raise. This decision cannot use B's or C's fresh bit. Conditional on either early choice there is a 1/2 unconditional probability of winning on a mixed word. With no early flag C can win only when A and B differ, with probability 1/2 independent of the early decision. Thus the probability of a mixed win is at most $r/2+(1-r)/2=1/2$. Divide by 3/4 to obtain **2/3**. Fixed orders and their independent mixtures cannot match 11/15. At the requested identical score the rival set is empty.

At the **maximum feasible** score and the same e=1/4 there is an exact counterfeit. Always leave A and B silent. Before its settings C sees both earlier words. Let E count equal A,B positions. Leave K uniformly chosen positions among those E empty. C raises at every other position.

|E|Probability|Distribution of K|
|---|---:|---|
|0|1/8|0 surely|
|1|3/8|1 with probability 3/5, else 0|
|2|3/8|2 with probability 2/5, else 0|
|3|1/8|1 with probability 3/5, else 3|

Every A,B disagreement wins. Mixing gives $P(K=0,1,2,3)=(.50,.30,.15,.05)$, so every pair is empty with probability .10. The unused event H, every slot 000 or 111, forces E=3. Its K law agrees **exactly** with the optimum. Permute the order randomly to restore party symmetry if desired. The minimum conditional zero-count probability is zero. Without requiring the full marginal count law its maximum is one, attained by setting K=1 just when E is 1 or 2. [Exhaustive enumeration](ordered.py) checks all 512 settings. Thus the old ≤2 zero counts in 40 H blocks rule has false-positive probability one against a legitimate sequential rival. The 30% matched alternative was too weak.

**Strict spacelike version.** Make all commitments independent of all settings. At each site latch the entire vector before its own choice, with every remote commitment outside the light cone of each fresh choice. Use separated optical or spin stations with independent entropy and irreversible monitors. Require a surveyed lower baseline larger than c times each absolute cross-site time difference **plus** timing and position uncertainty expressed as length. For example 300 m permits less than about 1 μs including uncertainty. Retain raw pulses, heralds, frozen references and failed trials. Audit light leaks, common seeds, clock synchronization, latency tails, memory, route reversals, deliberate delays and grouped local interventions. An apparatus that gathers settings first can fake everything. [Vilasini and Renner](https://arxiv.org/abs/2408.13387) address spacetime localization. The numerical game ceiling follows from the commitment assumptions above.

Here the ordinary independent-choice score is $2(1-e)/3=1/2$. At N=3, $P(K=0\mid H)=P(K=0)\ge1-EK=1/4$, sharp with K=1 on three quarters of blocks. The old ≤2 rule then has size .001016 and power .99661 at the hypothetical near-optimal rate .0075. Use the first 40 H blocks, about 2,560 attempts. Calibration of e and the assumed .001 deficit must be independent. If e has uncertainty, use its upper limit in the floor with a separate error allowance. This is a different null from the sequential one.

**Main run.** Follow [0474](../LAW-0474/lab.md). No natural source of the exceptional exchange is known. In disjoint runs take 3,000 mixed words on one prespecified position per fresh reset at each N, and 3,000 unconditioned pairs each at N≥2. Count missing or ambiguous flags as losses. Validate choices regardless of preparation, invalidate causal inference on timing failures and never call silent detectors empty records. At least 2,080 wins rejects the 2/3 ceiling. At least 231 double empties rejects independence at 1/16. Sizes ≤.000973 and ≤.000822 per arm. Seven-test family size below .007. The latter test alone says nothing about order.

|N|Win point|Power|Pair point|Pair power|95% upper f if 2,000 wins|
|---|---:|---:|---:|---:|---:|
|1|1|1|–|–|.04260|
|2|7/9|>.999999|1/12|.90226|.08519|
|3|11/15|.9999995|1/10|.999994|.12779|
|4|5/7|.99454|3/28|>.999999|.17038|

The f column inverts a binomial tail at $p=2/3+f/(3N)$ with a saturated sequential background. Under strict independence use instead $p=.5+t(p_N-.5)$ for fraction t of complete target blocks. At 1,500 wins the limits are .03036, .05464, .06505 and .07083. A poorer background, missing choices or memory invalidates these specific conversions. [Exact forecasts](ordered.log). About 25,000 primary blocks before controls. No assumption that these score models explain the same faulty trial.

Separate secondary runs within the conditional platform budget can test [0473 cyclic asymmetry](../LAW-0473/lab.md), ≥150 of 250 eligible A choices against 1/2 versus 7/11, and [0475 tag coupling](../LAW-0475/lab.md), ≤1 vertex in 12 double empties at rates .598 versus .01. Their sizes and powers are .000942/.89577 and .000336/.99383. They measure routing. The [0472 private control](../LAW-0472/lab.md) at ≥2,759 of 4,000, size .000979 and power .9236 at .70, is a timing audit only. Do not promote a successful controller to a new physical process.

## 3. Data-owner protocols

Use the [tagged photon design](dark.md) with CLAS g2a before the neutron selection, and a separate lower-energy dataset for the earlier two-body dark subsystem. The main alternative is a continuum, with unknown production amplitude. Selection requires a second energy and control of lost visible events. [Annual neutron EDM analysis](annual.md) includes an owner-side covariance fit. This is a closed model control and does not justify new running. Neither protocol has yielded a signed measurement of the prediction here.
