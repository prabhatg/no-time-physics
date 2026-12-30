# Independent physical audit · neutral B mesons

I received the [decision record](gate.md) and the question about flavor mixing. I derived the pair law and extracted source data separately from the author. [weakcheck.py](weakcheck.py) implements the calculation. The integrated comparison was specified in advance. The oscillation minimum below is an exploratory addition.

## Count marks until two decays

The initial neutral pair from the $\Upsilon(4S)$ is antisymmetric. Neglecting CP violation in mixing, the two mass components are $|HL\rangle$ and $|LH\rangle$ with opposite sign. With flavor-specific decays, the opposite-minus-same flavor asymmetry equals the real part of the averaged relative phase factor, initially one. Define $\Gamma=1/\tau$ and $\omega=\Delta m_d$ in angular units with $\hbar=1$. Use $\Gamma$ merely as a weight unit and put $x=\omega/\Gamma$, $r=x/\sin\theta$. The phase sign for an individual mark depends on the side. Assume independent decay choices with equal widths, no feedback from the phase into the decay probability and fresh state-independent mark probabilities after each event.

1. Before either decay, assign weights 1 to each decay, $(1-f)r$ to each single phase update and $fr$ to a joint update. The joint mark cancels in the relative phase. The total is $D=2+(2-f)r$. Histories of length $k$ before the first decay contribute $(2/D)[r(f+2(1-f)\cos\theta)/D]^k$. Summing gives $1/[1+(1-f)\alpha x]$ with $\alpha=\tan(\theta/2)$.
2. The survivor has a decay of weight 1 and a phase mark of weight $r$. The other clock is gone. The two possible orientations give conjugate complex geometric sums $1/(1+\alpha x\mp ix)$. The real part is $(1+\alpha x)/[(1+\alpha x)^2+x^2]$.
3. Multiplication gives the integrated relation

$$
1-2\chi_d=\frac{1+\alpha x}{[1+(1-f)\alpha x][(1+\alpha x)^2+x^2]}.
$$

The direct marked sums and formula agree to better than $10^{-12}$ at 20 settings. A shared phase process protects the overlap period only. A rule that freezes the survivor or changes its dynamics after the remote decay requires another mechanism. A timed rival with Poisson updates and exponential lifetimes generates exactly the same marks. Shared marks can be prearranged by a common source for fixed settings. A synchronized pair requires a physical correlation resource. Instantaneous response of a shared rate to spacelike separated setting changes would need a separate locality analysis. Phase kicks commute with the free mass Hamiltonian. This assumes the mass gap, flavor basis, production, recoil channels, decay weights and detection dynamics. No weak or strong coupling is derived.

## Integrated measurement

[CLEO, Tables I–III](https://arxiv.org/pdf/hep-ex/0005013) used a partially reconstructed hadronic $D^*\pi$ or $D^*\rho$ decay opposite a lepton tag. The raw mixed and unmixed counts are 458 and 1,524. Continuum, lepton, hadron and charged-pair corrections give rounded yields 321 and 1,294. Use their reported $\chi_d=0.198\pm0.013\pm0.014$, without treating corrected counts as independent binomial trials. Hadronic mistags and charged background alone contribute .009 and .007 systematic error. The observable conditions on accepted flavor tags. It presumes the corrected sample represents the integrated flavor probabilities, negligible direct CP asymmetries or suppressed wrong-flavor decays beyond the tag correction, and charge-symmetric acceptance.

[Belle II, p. 6 and Eqs. 9–10](https://arxiv.org/pdf/2302.12791) reports $\tau=1.499\pm0.013\pm0.008$ ps, $\omega=0.516\pm0.008\pm0.005$ per ps and statistical correlation −0.29. This sample is separate from CLEO. Linear propagation gives $x=0.773484\pm0.014675$ with zero systematic correlation. Allowing systematic correlation from −1 to 1 moves the error from .01239 to .01665. Belle II fits an ordinary oscillation model. The input can be biased if the envelope changes. A full likelihood test would refit the vertex resolution, wrong-tag fractions and accepted decay distributions under each model.

| Hypothesis | Predicted mixed fraction | Observed minus predicted, in combined errors | Power to reject this hypothesis if smooth |
|---|---:|---:|---:|
| Smooth | .18716 | +0.55 | — |
| Quarter turns, independent | .36644 | −8.73 | >.99999 |
| Quarter turns, fully shared before the first decay | .26313 | −3.37 | .974 |

Use independent normal summary errors for CLEO and Belle II and linearized propagation at each hypothesis. The lower-tail test of the primary quarter-turn prediction uses .025. The shared case is a sensitivity control. Systematic correlation extremes move the primary residual to −8.76 or −8.71. Approximate one-sided upper limits for $\alpha$ are .180 and .637 for the independent and shared cases, conditional on the same inputs. Matching the central CLEO result with quarter turns requires $x=.260$ or $.493$, or residual mixed-to-unmixed efficiency ratios .427 or .691 at nominal $x$. These are counterfactual requirements. No such bias was measured. The disagreement is conditional on the physical and detector mapping.

## A frequency-independent check of the negative oscillation lobe

An ordinary timed embedding allows one to compare with a proper time difference. Put $u=\omega|\Delta t|$. Conditional on that difference the earlier time has an exponential density of rate $2\Gamma$. Averaging the independent kicks up to the earlier decay and the surviving clock afterward gives

$$
A(\Delta t)=\frac{e^{-\alpha u}\cos u}{1+(1-f)\alpha x}.
$$

For any positive splitting, any lifetime and any $0\le f\le1$, the asymmetry is bounded below by

$$
M(\alpha)=-\frac{\exp[-\alpha(\pi-\arctan\alpha)]}{\sqrt{1+\alpha^2}}.
$$

Differentiate the damped cosine. The first negative minimum is at $u=\pi-\arctan\alpha$, later minima are shallower, and the prefactor can only reduce its magnitude. The same bound applies before averaging over earlier decay times. Every positive bin average, including flavor-blind time smearing, inherits it. The bound is independent of the conversion between measured spacing and phase. It still assumes that conditioning on the recorded spacing does not select a particular phase history at fixed true time. For example, a stopping rule selecting exactly two quarter turns could evade it. A delayed reset or correlations extending across the first decay could also change the prediction.

[Belle, Table I](https://arxiv.org/pdf/quant-ph/0702267) gives $A=-0.961\pm0.077$ at 5–6 ps and $-0.974\pm0.080$ at 6–7 ps. Smooth predictions integrated with $e^{-|\Delta t|/\tau}$ and the Belle II central inputs give −.935 and −.973. Quarter turns require $A\ge -0.06702$. To account for inspecting all 11 bins, form simultaneous upper endpoints $A_i+2.83760\,\sigma_i$ with one-sided Bonferroni error .025 for this exploratory scan. The smallest endpoint is −.74699. Since $M$ increases with $\alpha$, inversion gives **$\alpha\le .0943$ or $\theta\le .188$ radians**, conditional on the quoted Gaussian errors. This is a separate sensitivity calculation with no combined significance.

**Limit on interpretation.** Belle used regularized deconvolution with reduced rank and assessed bias against three other models. Such an inverse map need not preserve a lower bound. The first corrected bin even exceeds one slightly. A robust follow-up would compare the inequality in raw reconstructed bins after treating backgrounds, unequal acceptance and tag dilution explicitly, or forward-fold the full candidate. No direct detector-level exclusion is claimed.

A [recent phenomenological reanalysis, Table I](https://arxiv.org/pdf/2501.03136) reports $\lambda_d=.055\pm.009$ per ps and $\Delta m_d=.469\pm.005$ per ps from selected digitized LHCb data with damping. If translated literally to the survivor law, the central ratio .117 would require $A\ge-.697$. It merits a common detector-level reanalysis. A point comparison neglects parameter uncertainty and correlations and cannot adjudicate that paper. Ordinary open-system dephasing also generates damped oscillations. Neither the presence nor the absence of such damping establishes the origin of time.
