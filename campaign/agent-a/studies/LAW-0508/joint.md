# Three lifetime measurements and a test with four gates

[Prospective protocol](forecast.md) · [16-outcome example and second quadrature](joint.py) · [Results](joint.log)

## What is counted

For each incoming preparation draw a branch j and kinematics z from a normalized measure including no decay in the fiducial volume, lost exposure, ordinary beta, radiative beta in a specified band, bound hydrogen and possible dark events. For example a timed exposure of duration t has survival $e^{-t/\tau}$ absent competing losses. In a bottle, count surviving neutrons calibrated for nondecay loss. A beam experiment uses independent exposure normalization. Photon tags can overlap free-charge tags. Include photons outside the band with the unresolved class. With ideal background subtraction and independently responding channels given j,z the probability of each stored mask $x=(p,e,\gamma,H)$ is

$$\Pr(x)=\sum_j\int dP_j(z)\prod_i q_i(j,z)^{x_i}(1-q_i(j,z))^{1-x_i}.$$

Free branches have $q_p=(1-L(p_z))\epsilon_p$, $q_e=\epsilon_e$. Radiative free events additionally have $q_\gamma=\epsilon_\gamma$ in band, with their own recoil kinematics. A bound event has $q_H=\epsilon_H$ with no initial free tags. Other entries vanish in this minimal alphabet. Electron cuts might select some radiative or secondary events differently. A realistic correlated detector response is a normalized stochastic matrix on these masks with measured timing, thresholds and accidentals. Independent channels are a testable simplification. All 16 masks sum to one, including silence. Counts are latched arrivals through gate close, with no erasure or revocation in this model. Late, unresolved and dead-time losses reduce efficiencies. A second hit folded into the same trigger could violate independence. Record and vary the launch spacing and separate multi-hit histories in any new run.

The explicit synthetic check uses probabilities .06, .90, .03, .01 for no event, ordinary, radiative and bound with conditional efficiencies .97, .85, .73, .62. These deliberately exaggerated fractions test bookkeeping. The missing-mark case with a constant calibrated fraction and the ordinary lower-efficiency case agree on **every mask**, including .069419 silence. In the momentum-dependent model replace the efficiency pointwise by $\epsilon'_p(z)=(1-L)\epsilon_p(z)$. This exact mimic survives all joint masks downstream of the same veto. Independent calibration must bypass the putative event restriction and cover those same momenta. A pulser alone cannot establish collection from the decay site.

## Ordinary apparatus and dark alternatives

1. [Proton trap](trap.md). The published detector line predicts five held-out 32.5 kV summaries with $p=.488$, a constant with $p=.254$. Molecular charge exchange at up to one percent per series shifts the BL1 intercept at most .290 s downward including rounding in this scenario. A common count loss remains exactly free. The ordinary rival can account for the full gap if assigned that loss, with no evidence the loss actually has that magnitude. The discovery gate stops here. All further tests challenge hypotheses and cannot establish an anomaly beyond detector physics.
2. [Electron beam](electron.md). The four pressure and chopper summaries disfavor a common missing fraction in a diagonal error model. Calibration transfer is sensitive to covariance and the required background offsets. The 2026 [pressure study](https://doi.org/10.1140/epja/s10050-026-01929-x) was available only as a preview. We use no result inferred from inaccessible text.
3. **Dark events.** A branch emitting neither free beta tag increases both inferred lifetimes by $1/(1-b)$ and leaves total bottle disappearance unchanged at fixed total lifetime. Calibrating to the proton average predicts 888.1 s for J-PARC, a residual −2.278 combined SE with its upper systematic. A proton-only veto predicts 877.8 s, −.138 SE. Against saturated means at each benchmark the Gaussian log likelihood penalties are 2.595 and .0095. The former family-adjusted p is .273. Resolving a 10.3 s difference at 90% design power requires combined SE ≤2.36 s. This comparison by itself is insufficient. Do not count the four cells again. The Rb test applies only to the universal veto.
4. [Fornal and Grinstein](https://arxiv.org/abs/1801.01124) motivate dark modes. [Tang et al.](https://arxiv.org/abs/1802.01595) exclude the required two-body photon branch above four sigma in their search. A pair-producing channel needs explicit electron selection. [UCNA](https://arxiv.org/abs/1803.10890) and [PERKEO II](https://arxiv.org/abs/1905.01912) limit it, the latter excluding a 1% contribution across 95% of its allowed mass range. [Neutron-star masses](https://arxiv.org/abs/1802.08282) constrain stable weakly interacting products under the assumed dense matter physics. None excludes every invisible model. No dark branch is required in the source model.

## Time and distance can be varied separately

Cross usable width W with independently measured speed v. For rectangular exposure and a differential spatial loss b and temporal loss d, the corrected relative yield is

$$Y(W,v)=A[1-(b+dv)/W],\quad J=WY=AW-B-Dv,\quad (B,D)=A(b,d).$$

Take $A>0$ and $0\le b+dv<W$. The width difference of J divided by the width difference measures A. The negative speed difference of J divided by the speed difference measures D. B follows from any cell. The unused fourth cell has a required zero mixed difference of J. A single speed permits exchange of b and d, a single width exchange of A and B. These are exact degeneracies. Constant physical loss and constant collection efficiency are still confounded within A. Speed-dependent efficiency linear in v divided by W can mimic the time edge. Use matched helium and electron pulses, independently calibrated charged tracks and reversed software offsets to constrain this second rival.

Calibrate three **controls** to the same 1.15978% loss at .60 m and 800 m/s. A constant loss, a spatial cut of 6.959 mm, and a time cut of 8.698 µs predict the following missed percentages.

| W in m | v in m/s | Constant | Spatial | Temporal |
|---:|---:|---:|---:|---:|
| .48 | 537 | 1.160 | 1.450 | .973 |
| .48 | 1137 | 1.160 | 1.450 | 2.060 |
| .72 | 537 | 1.160 | .966 | .649 |
| .72 | 1137 | 1.160 | .966 | 1.374 |

These illustrative electron controls calibrate an artificial loss. No such shift is claimed in the current electron average. The absolute source forecast at 9–11 eV requires the original proton channel and a genuinely independent way of knowing which recoils were available. A second detector along the same path would violate that requirement if the veto were universal. A separate, more feasible one-sided test takes all beta events with calibrated total fluence and bounds the **integrated** deficit by the observed proton yield corrected for known backgrounds. A neutron detector with precision below .00123 in total normalized yield could separate the frozen mean loss from zero at the stated power if its calibration were independent of that loss.

The stored comparison uses plateaus, flight times, calibrated apparatus widths, an axis, supplied kinematics and independent timing hardware. Remove time labels and a common exposure cancels in the ratio. A matched ordinary timed apparatus yields the same counts. A spatial displacement and an electronics latency with identical $b+dv$ give the same readings at one speed for different live spans. Reversal of the accepted momentum leaves the even mark unchanged. An asymmetric field, hysteresis or gate drift can spoil that check. There is no clock-generation result.

The independent numerical path in [joint.py](joint.py) integrates directly over electron energy with adaptive quadrature, using incomplete beta primitives for the recoil moments by parts. It separately integrates the radial density at the Rb endpoint. This is a second implementation by the lead with common physical inputs.
