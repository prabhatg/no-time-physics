# Data, causal order and timed alternatives

[Protocol committed before new numerical extraction](https://github.com/prabhatg/no-time-physics/commit/83d5177f8de7f92a99ee28e22211fec7d9fc5aea) · [Inputs](inputs.csv) · [Summary evaluator](score.py) · [Results](score.log)

This is a retrospective comparison using reported summary statistics. Long optical coherence and meson mixing were known. The common quarter turn was fixed before extracting the scores. No detector events were collected. Two one-sided .025 slots test the independent quarter-turn rule, one for excess surviving optical coherence and one for too little measured mixing. For $0<x<1$ the latter direction follows from $(1+\alpha x)^2+x^2>(1+\alpha x)(1+x^2)$, including maximal sharing. Correlated variants, the Belle minimum, the switch studies and the proposed triple are sensitivities or follow-ups. No pooled significance.

## Optical comparison

[Young et al., Fig. 4b](https://doi.org/10.1038/s41586-020-3009-y) give a fitted 1/e time of **14.6 ± 0.7 s** for an average connected correlation of pairs of strontium-88 clock atoms. The [source audit](optical-audit.md) distinguishes the 19.5 s ensemble contrast and inferred 48 s individual coherence. The resonance at about 429 THz is a [separate optical calibration](https://pmc.ncbi.nlm.nih.gov/articles/PMC4671017/). A common laser phase cancels in the pair statistic.

Even stopping at the first reference mark, the most permissive gamma stop at fixed mean, the independent quarter-turn law predicts a 1/e time at most $3.19\times10^{-16}$ s. For a homogeneous response the fitted crossing constrains $\alpha(1-f)\le2.41\times10^{-17}$. This depends on applying the rule to bare optical gaps, an initially aligned correlation, passive additional loss, no re-preparation, and unbiased retention. It does not constrain a fully shared process on equal gaps. Different correlations for different sites weaken the inference as quantified in the audit. Independent phase events through the entire optical transition are untenable on these assumptions.

The normal summary profile at the fitted crossing gives log likelihood ratio 217.5 favoring an unrestricted passive envelope over the quarter-turn ceiling. At a true 14.6 s crossing and the same quoted error the rejection power rounds to one. The smooth model has an adjustable ordinary envelope and does not predict the lifetime. Extrapolating its fit error to sub-femtosecond contrast is not reliable evidence of extreme significance. The transfer is one of scale. A control circuit, preparation or laser that changes with the hypothetical kicks would require a new experiment model.

## Weak interaction transfer

[The independent derivation](weak-audit.md) sums the geometric series of phase marks before each decay and checks it against direct enumeration. For decay weight $\Gamma$, angular splitting $\omega$, and $x=\omega/\Gamma$, the opposite-minus-same flavor contrast integrated over an antisymmetric neutral pair is

$$
1-2\chi_d=\frac{1+\alpha x}{[1+(1-f)\alpha x][(1+\alpha x)^2+x^2]}.
$$

Joint marks cancel only until the first decay. [Belle II](https://arxiv.org/pdf/2302.12791) supplies $x=.773484\pm.014675$ including the measured statistical correlation −.29 and assuming zero systematic correlation. The [CLEO partial-reconstruction measurement](https://arxiv.org/pdf/hep-ex/0005013) gives $\chi_d=.198\pm.013\pm.014$. It has no need to classify which decay occurred first. It does require a prepared source, coincidence cuts, tagging and background corrections. The two inputs use different data sets. Belle II's frequency fit presupposes the usual temporal shape.

| Phase law | Predicted mixed fraction | Residual in combined errors | Log likelihood ratio favoring smooth | Power against law if smooth |
|---|---:|---:|---:|---:|
| Smooth | .18716 | +.55 | 0 | — |
| Independent quarter turns | .36644 | −8.73 | 37.95 | >.99999 |
| Fully shared until first decay | .26313 | −3.37 | 5.52 | .974 |

Use linear propagation and Gaussian summaries including the normalization from each predicted width. Inputs and systematic-correlation sensitivity are in [weakcheck.log](weakcheck.log). The comparison assumes approximately equal widths, charge symmetry and ordinary flavor tags. A changed survivor after the first decay or biased efficiencies could change the conclusion.

**Exploratory bound without a frequency calibration.** In the timed realization, a survivor evolves with contrast $e^{-\alpha u}\cos u$, $u=\omega|\Delta t|$. Earlier unshared noise only reduces its magnitude. Minimizing over all $u\ge0$ gives $M(\alpha)=-\exp[-\alpha(\pi-\arctan\alpha)]/\sqrt{1+\alpha^2}$. This also bounds any positive mixture over time differences if selection is independent of the phase history given the time. Quarter turns therefore require $A\ge-.06702$ at every frequency. [Belle, Table I](https://arxiv.org/pdf/quant-ph/0702267) gives $-.961\pm.077$ and $-.974\pm.080$ in the 5–6 and 6–7 ps bins. The latter supplies the most restrictive of 11 simultaneous upper endpoints, −.74699 at one-sided Bonferroni .025. This yields $\alpha\le.0943$ for the specified damping law. The [plot](order.svg) shows the first nine bins and [the log](weakcheck.log) retains all eleven.

The first negative minimum is also a detector design target. A positive mixture of valid signal with a fraction $b$ of arbitrary physical contaminants satisfies $A\ge(1-b)M-b$. Reaching even the simultaneous endpoint at a quarter turn would require at least 72.9% adversarial replacement in this model. **This is not a bound on Belle's background.** Regularized unfolding need not preserve positivity. Refold the theory into reconstructed bins with a measured migration matrix, tag asymmetries and efficiencies before claiming a detector-level exclusion. Selecting exactly two quarter turns is a counterexample to phase-blind selection.

[Alok et al.](https://arxiv.org/pdf/2501.03136) report damping fits for both neutral B systems. Translating their central damping and oscillation frequencies to this parametrization gives .1173 for $B_d$ and .09125 for $B_s$. These are suggestively similar ratios, with diagonal-only propagated widths .0192 and .0276. The inputs include selected points from published plots. The $B_d$ central value gives $M=-.697$ and thus motivates a joint reanalysis with Belle. No joint covariance or consistent detector fit is available here. No discovery follows from the similarity. Such a universal step would require near-perfect sharing in the optical case or a different optical mechanism. [Earlier phenomenology](https://arxiv.org/abs/2402.02470) and [extensions to other decays](https://arxiv.org/abs/2511.12958) provide ordinary open-system alternatives.

## A more direct question about order

A neutral-meson oscillation can disprove a timing mechanism without testing whether two laboratories have a definite order. For the latter, consider the van der Lugt–Barrett–Chiribella (VBC) experiment. The score adds two conditional successes in transmitting one input to the other party, tagged by a distant observer's output, and a CHSH winning probability at a control setting. Under definite order at the specified laboratory scale, relativistic causality and free interventions the bound is 1.75. The quantum-switch benchmark is $Q=1+\cos^2(\pi/8)=1.853553$. A coherent route may be early or late at the same laboratory. A circuit implementing both time slots still has a conventional evolution parameter.

| Report | Score | Lower endpoint | Minimum weight outside the definite-order class under the stated mixture |
|---|---:|---:|---:|
| [Photonic switch](https://arxiv.org/pdf/2508.04643) | 1.8090 ± .0024 | 1.80430 | .524 |
| [Independent switch, updated manuscript](https://arxiv.org/pdf/2506.16949) | 1.8328 ± .0045 | 1.82398 | .714 |

These are exploratory conditional calculations. Use two one-sided .025 normal endpoints. For a setting-independent mixture of definite-order trials bounded by 1.75 and other trials capped at $Q$, the latter weight is at least $(S_{\rm low}-1.75)/(Q-1.75)$. This cap assumes the ordinary quantum CHSH bound and that the two route terms sum to at most one. It is not a device-independent count of trials without time. When using the second paper we used the retrieved revised manuscript and its analytic maximum, in place of older indexed summary values.

If at least a fraction $\eta$ of trials survive in every setting and each omitted score contribution is nonnegative, a conservative complete score is at least $\eta S_{\rm low}$. To force a violation by that argument alone takes efficiencies above .970 or .959 respectively. The second manuscript discusses roughly 1% overall detection and open locality and setting loopholes. This is a sufficient efficiency test, not an optimal threshold. In a balanced two-route visibility model with Bell-pair coherence $V$, the maximum CHSH win probability is $1/2+\sqrt{1+V^2}/4$ by optimizing the two largest squared correlations of diag$(V,-V,1)$. Taking both route terms together at most one requires $V\ge.694$ or .824 under those extra assumptions. An irreversible tag distinguishing both branches in that specific control would remove this coherence. The phase controller in LAW-0487 has different measured ports and can retain path records.

[Fine-graining results](https://arxiv.org/abs/2408.13387) explain why an indefinite order of operational laboratories can coexist with an acyclic spacetime description under stated embedding assumptions. [Local measurement proposals and demonstrations](https://arxiv.org/abs/2604.11878) address readout across multiple times. [Recent circuit work](https://arxiv.org/abs/2609.18559) studies a particular class of separable processes. A convincing next order test would choose settings locally after heralding, latch each outcome before future choices can affect it, randomize the separation of the two possible visits, audit every missing trial, and test the same inequality on the physically resolved ports. Delayed records and freely reusable visits enlarge the timed rival. None of these reports excludes every timed dynamics.

## Literature boundary

[Milburn's intrinsic decoherence](https://doi.org/10.1103/PhysRevA.44.5401) already uses stochastic unitary steps. Here the elementary angle is fixed across different gaps while the update weight scales with the gap. That differs from a common fixed time step. [Stochastic clock bounds](https://doi.org/10.1103/PhysRevX.6.041053) address resources for a different clock class. [Recent optical proper-time work](https://doi.org/10.1103/qhj9-pc2b) shows why quantum motion matters to time-dilation measurements. These targeted checks through December 2026 do not establish priority. The candidate contribution is a restricted cross-sector transfer and its two-coherence falsifier. No unified dynamics or new empirical law is established.
