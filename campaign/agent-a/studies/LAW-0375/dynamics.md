# Do order dynamics fix a coupling?

[Plan](extension.md) · [Exact histories](growth.py) · [Log](growth.log) · [Vacuum fluctuation attack](ever.md)

**No selection in the tested family.** A dynamics can choose a reproducible dimensionless relation count and its noise. Fixing even the complete unperturbed growth law, a second mark law and reciprocity does not fix the mixed susceptibility. That is a stronger requirement than ambiguity of an embedding scale alone.

## A local example with backreaction

Use the transitive percolation subclass of [Rideout and Sorkin](https://arxiv.org/abs/gr-qc/9904062). Each newborn independently attempts each previous event as a parent with probability p and inherits its past. The birth label orders the construction. The physical causal order is the transitive closure. No spacelike metric, elapsed duration, four-volume assignment or hidden SI rate is input. The proliferation of attempted links and the use of the entire past are significant costs. This model has not been shown to produce four-dimensional geometry. [0347](../LAW-0347/growth.md) already found failures of a link-duration transfer.

Let X be a binary parent attempt and Y a signed exchange mark at that attempt. Couple them locally by

$$
 P_a(x,y)=p^x(1-p)^{1-x}[1+a y(x-p)]/2,\qquad y=\pm1 .
$$

This is a probability for $|a|\le 1/\max(p,1-p)$. Every unforced parent history, every closure and each complete **separate** mark history has the same marginal law for all a. Therefore every unmarked count statistic, including all temporal count correlations available within this process, is unchanged. The joint order and mark history can distinguish a. Recording redundant attempts is additional information beyond the final order.

Introduce conjugate sources U and H through weights $\exp(UX+HY)$, normalizing each attempt. Both mixed derivatives of the log partition function equal $a p(1-p)$ at the origin. At U=0 a finite H changes the parent probability to $p+a p(1-p)\tanh H$. There is real backreaction on the *order law*. This is a stochastic equilibrium perturbation of the update weights, without an identified relativistic stress or price in mechanical work. The susceptibility illustrates a freedom analogous to a matter vertex. Identifying a with the scalar coupling d would require a separate dynamical derivation.

Set p=1/3 and tilt the signs with odds three. Through five births all 1024 attempted-edge histories give 357 different naturally labeled closures. The unforced expected comparable fraction is 120593/295245. With a=1, the tilted attempt probability becomes 4/9 and the comparable fraction becomes 1918402708/3486784401. With a=0 nothing changes. Even the extreme a=3/2 only gives squared correlation 1/2. Perfect sharing of a single binary fluctuation fails here because the marginal probabilities differ. Equal binary marginals and a stipulated deterministic identification can impose unit correlation, but neither the saturated channel nor the ratio of physical normalizations follows from growth.

## Quantum and vacuum alternatives

The path examples in [0306](../LAW-0306/growth.md), [0307](../LAW-0307/README.md), [0308](../LAW-0308/stems.md) and [0348](../LAW-0348/README.md) distinguish scalar sums, history states and persistent records. A norm-preserving two-branch evolution can be followed by $\mathrm{diag}(1,e^{ibJ})$ on orthogonal order sectors. This preserves every diagonal order probability and vanishes as a change at source J=0. An initial balanced superposition measured in its original basis after recombination returns with probability $\cos^2(bJ/2)$. At J=1 the [explicit examples](growth.log) give 1, 1/2 and 0. This is a finite path counterexample assuming coherent recombination and an externally supplied phase reference. A coherent path integral with fixed action and boundary conditions could forbid such rephasings. No result here classifies all quantum gravity laws.

The [independent cosmology calculation](ever.md) finds that fixing a stochastic action-density history leaves a thinning degeneracy if silent events are permitted. A higher cumulant separates one alternative without silent events. For a canonical field with varying masses as its only exchange, positive excursions of the energy have a finite budget. The specified unsmoothed Gaussian everpresent-Λ walk violates it under refinement. An independent conserved sector could supply new dynamics but would add couplings. This excludes a particular identification, not the general idea of a fluctuating vacuum.

## What a further experiment would have to distinguish

A source-driven change in a conditional **order** statistic at fixed detector efficiency tests the mixed response. Measure the change in predecessor counts under a reversible bias of marked transitions and, separately, the response of the marks to a bias of the growth process. The model predicts reciprocity in conjugate units. Unknown work per mark, feedback on detection probability and inability to address unrecorded parents can make this impossible. It is a mathematical proposal, without a demonstrated control knob in spacetime. A fundamental metric with identical recorded probabilities survives. A field theory predicting the vertex and all normalization factors from one specified action would be a stronger candidate.
