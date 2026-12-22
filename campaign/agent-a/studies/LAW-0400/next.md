# Three two-LAW options after holography

**Recommendation — start with asymptotic safety and the top–bottom split.** The hard test is to transfer a quark coupling from two other measured couplings. It avoids the uncalibrated absolute cutoff in the induced-G score and has an independent mass estimator. It could also fail quickly if the fixed point has one more free direction than advertised. No option has been launched.

## Prior-work check

We searched [the claim index](claims.tsv) and cumulative evidence before choosing targets. See [screen](audit.log). We checked the boundaries of [0173](../LAW-0173/README.md), [0174](../LAW-0174/README.md), [0265](../LAW-0265/README.md), [0379](../LAW-0379/README.md) and [0380](../LAW-0380/README.md). The last explicitly cites asymptotic safety. Its imposed vanishing quartic gives 127.78 GeV and adding a vanishing beta gives 131.93 and 174.05 GeV in that calculation. It did not establish a gravity prediction for the quark splitting. For the second route compare [0240](../LAW-0240/README.md), [0389](../LAW-0389/README.md), [0394](../LAW-0394/README.md) and [0395](../LAW-0395/README.md). For flavor compare [0099](../LAW-0099/README.md), [0154](../LAW-0154/README.md) and the neutrino heating check in [0391](../LAW-0391/README.md). The catalogue had no SPARC, trimaximal or JUNO hit. This is a check for duplication in reported claims, with no priority claim about every source file or the literature.

## 1 · Can gravity predict one more Yukawa coupling?

**0401.** Rebuild [Eichhorn and Held, Eq. 5](https://arxiv.org/abs/1803.04027). At the interacting nonzero fixed point with common linear gravitational Yukawa contribution, SM hypercharges and the stated truncation, subtract the two beta equations to predict $y_t^2-y_b^2=g_Y^2/3$ in the UV. Audit eigenvectors on the physical UV critical surface. If a free direction moves this difference, record the failure immediately. Include a rival with nonuniversal gravitational dressing. No top datum in calibration. A low-energy mass is **not** obtained by applying that identity directly at the weak scale.

**0402.** Calibrate the two gravity coefficients with hypercharge and running bottom mass, condition on measured electroweak and strong inputs and propagate their uncertainties jointly. Freeze fixed-point crossover scale, loop order, threshold matching and conversion from running to pole mass before opening the scored residual. Hold out the [ATLAS cross-section pole-mass extraction](https://arxiv.org/abs/2509.15066). Use the asymmetric published errors, document any PDF and strong-coupling overlap and repeat with an independent scale variation. Do not substitute a reconstructed Monte Carlo mass. Count both calibrated inputs in both competitors. A free log pole-mass shift represents one extra IR parameter. If matching uncertainty overwhelms the target report underpower. Regulator dependence that moves the result by more than the predicted interval costs the claimed protection even if one truncation fits.

## 2 · Can emergent distance set the galaxy acceleration scale?

**0401.** Demand a derivation from a horizon record law of $\mathcal A=g_\dagger R_\Lambda/c^2=1/(2\pi)$ with $R_\Lambda=\sqrt{3/\Lambda}$ independently calibrated. A candidate one-cycle rule says the transition is at one unit of dimensionless acceleration accumulated over a horizon circumference. [Milgrom](https://arxiv.org/abs/1605.07458) motivates the scale coincidence. This is a hypothesis. Merely declaring the circumference instead of a radius fails the derivation. Require the same record dynamics to pick the normalization and physical acceleration observable, or log one supplied coefficient and zero emergence credit.

**0402.** Use [SPARC](https://astroweb.cwru.edu/SPARC/) resolved velocities with the [radial-acceleration interpolation](https://arxiv.org/abs/1609.05917) $g_{\rm obs}=g_b/(1-e^{-\sqrt{g_b/g_\dagger}})$. Freeze quality flags 1–2, inclinations above 30 degrees and a galaxy-level split by catalogue identifier before profile analysis. Fit velocity space jointly within galaxies. Integrate distance, inclination and shared mass-to-light uncertainty with published external errors, log-normal disk/bulge standards centered .5/.7 with .10 dex dispersion and a common half-normal .1 dex scatter prior. Use external Λ with uncertainty. Score held-out galaxies as units. Fundamental time and distance with a free log acceleration scale have one extra normalization. Include a locked fundamental competitor with the same record law, which ties exactly. Reject exclusive credit if the lock is equally compelled or copied without additional predictive cost. A prefactor fit or interpolation failure can falsify this new law without excluding emergent distance.

## 3 · Can a residual flavor symmetry survive reactor data?

**0401.** Implement a residual symmetry selecting the trimaximal second PMNS column in the charged-lepton mass basis. Unitary three-flavor low-energy mixing predicts $s_{12}^2=1/[3(1-s_{13}^2)]$. Freeze this low-scale version. A running high-scale variant must pay for extra masses and phases, as illustrated by [existing JUNO work](https://arxiv.org/abs/2511.15654).

**0402.** Use [Daya Bay](https://arxiv.org/abs/2211.14988) for the reactor angle. Propagate its likelihood in $\sin^2(2\theta_{13})$ on the small-angle branch with the correct transformation. Score the [first JUNO solar result](https://www.nature.com/articles/s41586-026-10538-z) conditional on that information. Strip any repeated reactor prior or use the published conditional surface with that constraint once. Compare to a free solar fraction, retaining shared mass splitting and nuisance parameters. No credit for a solar parameter fitted in the training step. This is a replication and a sharp falsifier of the low-scale constraint.

## Prediction-first scores

These are **design scores**, not new fits to the named datasets. The public literature and central values are already known. In each option use a normalized zero-centered Gaussian prior of rms τ for one extra residual in the specified coordinate, and identical calibration priors otherwise. For the solar fraction use a truncated normal over its physical interval and include its normalization in the actual fit. The table uses the local Gaussian forecast with unbounded residual. Marginalize common nuisance parameters before using a summary. Compare the full normalized predictive densities in the actual LAW. Reject the locked model for two-sided predictive p<.05, report both directions of the evidence ratio and flag factors above ten. If the power falls below .90 for the reference miss, record that design failure. No model shopping across tests.

|Residual|τ|Target total SE|Reference miss|Locked/free at zero residual|Locked/free at miss|Power|
|---|---:|---:|---:|---:|---:|---:|
|Log top mass|.10|.020|.070|5.10|.0141|.938|
|Log acceleration|.50|.080|.280|6.33|.0161|.938|
|Solar fraction|.05|.006|.021|8.39|.0200|.938|

[Calculation](design.py) · [Outputs](design.log). Each miss is chosen as 3.5 standard errors for comparable power. Even perfect centering does not clear ten at these widths. A fitted new sector parameter must predict another observable before counting as unification.
