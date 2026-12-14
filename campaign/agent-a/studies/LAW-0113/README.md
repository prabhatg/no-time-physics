# LAW-0113 • Can a clock report its energy without losing its reading?

**A clock can transmit a chosen interaction phase perfectly and still fail as a detector.** In this model, copying the energy of a clock spoils its timing. A broad quantum message protects the sender, but leaves a phase uncertainty at the receiver. Sending the message a third time cancels that uncertainty. By then, both detector signs are present with probability only .316 on the tested schedule.

[Theory and derivations](theory.md) · [Frozen design](protocol.md) · [Data, formal checks and replay](replay.md) · [Next proposal](next.md)

![Visibility, the certified width threshold, upper bounds on two-flight focus and records present during travel](summary.png)

## What the theory predicts

Use one operator for the energy that runs a finite clock, pays for its memory and contributes to a spherical gravitational constraint. The prescription gives a mixed energy increment $y[s(a+x)-s(a)]$, where $s(a)=\sqrt{1-(a-a^2/8)/5}$. No interaction strength is fitted to the interference test. A competing tangent-plane law reproduces the mean energy and both clock rates but gives zero mixed increment.

In an inner two-level interference experiment, the outer clock's **whole energy distribution** sets visibility. At elapsed exterior time 35.8432 the sharp, binomial and three-point preparations give 1, .992219 and .993407. All three have the same mean. The last two even share their variance. The fixed position readout distinguishes the conditional three-point states by .00924 in total variation, against an optimal trace distance .11464. A clock can carry a record its pointer barely reveals.

**The instantaneous law has a locality problem.** If a late operation can replace the outer total energy distribution at fixed mean, the predicted contrast changes by .00005472 at time 3, before the earliest permitted arrival at 8.9608. An operation exchanging energy with an included local supply at fixed total leaves the contrast unchanged to within $2\times10^{-16}$. The general proof in [§3](theory.md) requires independently selectable sources and an accessible phase reference. A constraint on initial states alone offers no such control. This test disqualifies an unrestricted instantaneous update as a local mechanism. It establishes no violation by general relativity.

## What it costs to replace the update by a message

The task is to implement the mixed action of 7.55 time units while local clocks keep running. The register shifts by the outer clock's energy label. It visits the inner clock for an energy-dependent phase, returns for the inverse shift and can revisit the inner clock to remove the remaining phase. Focus measures the ideal endpoint probability of the outer 128-step clock during transmission. The sign of a detector and the visibility of a separate inner probe are different observables.

| Test | Finding |
|---|---|
| Exact energy copy | Only .04982 focus while the readable label is away |
| Initial 33-level sine packet | Neighbor coherence .995734 and inner visibility .999245, yet focus .81546 **fails** the .90 prediction |
| Any envelope on 45 consecutive levels | Focus at most .899566 by a positive-vector bound |
| Shaped packet on 46 levels | Attainable focus above .90085, numerical optimum .90215. A sine packet still fails at .88966 |
| Two flights, arbitrary unwrapped width | Focus below .863443 if the extra loss factor is no larger than the target contrast loss .00034652. Below .589423 at one tenth of that budget |
| Third flight, no loss or wrap | Restores the register and the exact mixed phase on every occupied energy pair |

The threshold is **46 input levels plus space for 128 shifts**. It concerns a specific linear encoding. The stronger two-flight bound comes from the uncertainty between register translation and phase. See [§§4–6](theory.md) for the hypotheses. These follow-ups were designed after preserving the failed 33-level prediction. Neither the minimum width nor the contrast bound was a target in the original detector test.

For a fully delivered, synchronously launched pair, the 129-level sine protocol has both signs present with probability .97919 at 7.55, before any message arrives at A. At 41.98241 the intended joint phase has unit overlap but only .31554 probability of both signs. The simple energy copy gives .57049 early and .97055 at its earlier completion, 25.47161. These are **snapshots**. The records can vanish and recur. The same free evolution with an ideal phase gives the same final probabilities. The poor late score is a timing failure on a fixed schedule, with no claim that every three-flight schedule fails.

Loss and environmental records also matter. With independent 1% loss per leg, completion probabilities are .9801 and .970299. An unread copy of the translated register before the inverse shift can destroy the final outer coherence even while the inner fringe is correct. The largest streamed calculation checks 129 × 129 × 641 amplitudes. It exploits the diagonal interaction. It is not a simulation of 10 million independently interacting particles.

## Can the finite detector decide in time?

A fixed-number packet supplies two materials coupled through a shared 512-interval elastic channel. Eight reversible attempts compete with a local timeout. Every unresolved, missing or late output scores +1. The nominal synchronous test uses 128 steps and observation time 7.55. Probabilities below are deterministic ensemble calculations, with no experimental sampling errors.

| Rule matched at one attempt | CHSH score | Both signs per trial | Worst timeout per active detector |
|---|---:|---:|---:|
| Retain the residual amplitude | 2.41076 | 95.003% | 1.046% |
| Fresh tap on every attempt | 2.41826 | 95.639% | .715% |
| Reverse residual phase | 2.22315 | 78.585% | **10.002%** |

The four nominal correlations are .801893, .847113, .438111 and −.323642. The first two designs pass the 2.2 and 2% thresholds. The reversed residual fails the timeout test. A common first capture probability .48 permits second tag probabilities .33439 and .02401. At time 19 the detector has reversed, the pair weight is effectively zero and the score is 2. These are simulated scores with imposed settings and geometry. They do not establish an experimental Bell violation.

With inherited launch offsets the baseline gives 2.41076, separate lines 1.65901, reversed direction 2.41462, hot line 2.40026 and longer route 2.40509. The shared-line advantage exceeds .2. At 64 steps the nominal synchronous score is 2.41075. The tangent model also scores 2.41076 at 128 steps. **The correlation alone cannot identify the gravitational law at this precision.** The independent Ramsey experiment supplies the distinction.

Two asymmetric routes have the same rounded radar hold 8.0625 yet need opposite launch corrections. The four-quantum timing margins are −.14710 and −.02793. Both routes give attractive correlations above 2.40 and fail causal isolation. The radar record cannot determine one-way timing or independently recover geometry.

## Scope of the proposed unification

| Sector | Shared input or test | Still supplied or missing |
|---|---|---|
| Quantum measurement and matter | One finite energy spectrum drives timing, timeout and record weights | Resonant sign effects are calibrated. A fully autonomous analyzer and permanent storage are open |
| Mechanics and thermal physics | Mobile supports, recoil, loss, elastic preparation and retained amplitude | External work remains. The baseline offset record entropy 5.531 bits corresponds to 3.834 in units of bath thermal energy for local ideal erasure with settings known. No physical reset cycle |
| Relativity and gravitation | Static matching fixes both clock slopes and the mixed phase. Weak-load ratio reaches .9999983 | Radii, reference time, causal route, $G,c,\hbar$ and static boundary data are inputs. No dynamical spacetime solution |
| Time and distance | A local race can define which mark comes first. Equal radar readings fail to fix the two corrections | A reference parameter still controls launches, transit and observation. Neither time nor distance has been derived |
| Electromagnetism and other fields | Optical timing and a material channel enter the experiment | No Maxwell, weak or strong gauge dynamics derived. No astrophysical or cosmological fit |

The finite race replaces the previous continuous detector and uses simpler resonant sign effects. Scores across the two studies cannot be read as a controlled improvement. The instantaneous shell calculation, prior elastic preparation and delayed message rival are linked tests with explicit interfaces. A closed theory would have to source the traveling field and its controls from the same conserved stress and reproduce these limits.
