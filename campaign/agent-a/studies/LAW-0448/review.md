# Earlier work, measurements and adversarial review

Read [Agent B #947](https://github.com/prabhatg/no-time-physics/pull/947), parent [#948](https://github.com/prabhatg/no-time-physics/pull/948), and [review #949](https://github.com/prabhatg/no-time-physics/pull/949) before locking. B reproduced the loss of suppression and independently found a BAO penalty for walls. B judged eight of eleven recent hypotheses rejected by data, one inconclusive and two lacking a scale. B's preferred new line is finite-clock decoherence. This checkpoint takes B's option 1 to finish the source question first. The previous wall and polarization failures stand.

## Repeat screen

[prior.py](prior.py) indexed 446 earlier summaries by hash and topic plus [0030 issue 65](https://github.com/prabhatg/no-time-physics/issues/65), [447 entries](prior.tsv). This is a screen with targeted reading, not a rerun of the entire project.

|Precedent|Challenge applied here|
|---|---|
|[0206](../LAW-0206/README.md) and [0288](../LAW-0288/README.md)|A static force can hide a changed radiative vertex. Hold Newton fixed in the scalar rival and the long-wave slope fixed in the driven comparison.|
|[0289](../LAW-0289/README.md), [0290](../LAW-0290/README.md), [0291](../LAW-0291/README.md), [0292](../LAW-0292/README.md), [0293](../LAW-0293/README.md)|Track recoil, stability, bound clocks and available radiation separately. Find both a nonzero matrix element and an on-shell intersection. No rate for real protons.|
|[0420](../LAW-0420/README.md), [0421](../LAW-0421/README.md)|Conservation leaves a positive scalar option. A truly universal coupling must include binding energy. The repair omits its own quadratic energy from the monopole.|
|[0438](../LAW-0438/README.md), [0439](../LAW-0439/README.md), [0440](../LAW-0440/README.md)|Keep work and propagation independently observable. Check return time versus reachability, report missing reaction. This permutation has no dissipative reservoir.|
|[0441](../LAW-0441/README.md), [0442](../LAW-0442/README.md)|Replace an assumed directional relaxation or source condition by exact collision fluxes. Four conserved currents are weaker than the four metric constraints. A scalar counterexample survives.|
|[0443](../LAW-0443/README.md), [0444](../LAW-0444/README.md), [0445](../LAW-0445/README.md)|Graph reach, order independence and a chosen metric do not select all clock rates. Here the tensor stencil reaches further than a ray and a bound clock fails.|
|[0446](../LAW-0446/README.md), [0447](../LAW-0447/README.md)|No previous gap assignments or photon projection imported. Replace damping by restrictions at emission. A resonant conserved source still defeats energy closure.|

## Literature and scope

* Stream and collision are familiar from [lattice gases](https://arxiv.org/abs/cond-mat/0005260). The virial argument is a discrete moment identity. Its use here gives a quantitative lower bound for an exchange clock. No priority claim.
* The Dirac procedure tests preservation and brackets of constraints on canonical variables. [Hojman, Kuchař and Teitelboim (1976)](https://doi.org/10.1016/0003-4916(76)90112-3) require a representation of hypersurface deformations with specified geometric variables. Our four commuting difference identities establish neither that algebra nor nonlinear spacetime covariance. [Di Bartolo et al.](https://arxiv.org/abs/gr-qc/0404052) discuss mimetic discretizations. The assumed linear field here is correspondingly limited.
* Lattice transverse projection has to use the evolution derivative, as in [Figueroa et al.](https://arxiv.org/abs/1110.0337). [Charge-conserving particle simulations](https://arxiv.org/abs/1502.01376) also encounter numerical Cherenkov radiation. The extra tests here concern an exactly normalized gravitational source, a finite resonant pair, and the pointwise stress cost of a half-step lift.
* [Moore and Nelson](https://arxiv.org/abs/hep-ph/0106220) used gravitational Cherenkov losses to bound a slower gravity cone. The phase deficit here varies with direction and wave number. Applying their constant-speed bound at an arbitrary energy would ignore the particle spectrum and recoil. [GWTC-3 anisotropic dispersion](https://arxiv.org/abs/2302.05077), [GWTC-4.0 parameterized tests](https://doi.org/10.3847/2041-8213/ae907a) and a [2026 analysis of dimension-six operators](https://arxiv.org/abs/2608.01118) are closer comparisons. At fixed direction in units $\hbar=c=1$ the low-momentum $p^4$ coefficient in $E^2$ is $-2C(d)\ell^2$. A fit needs a preferred-frame orientation, propagation history and merger waveform. A single isotropic limit cannot fit the cubic pattern.

## What the requested data actually score

Use [waves.py](waves.py) and [its output](waves.log). All published summaries were already known. No event data reanalysis, no combined odds for models lacking a signal.

|Observation|Prediction and result|
|---|---|
|[Cassini solar delay](https://doi.org/10.1038/nature01997), $\gamma-1=(2.1\pm2.3)10^{-5}$|Assume a common weak metric including photons. The static dust source gives temporal coefficient $a+b=1$ and spatial coefficient $-b=1-\delta$, hence $\gamma=1-\delta$. The tensor endpoint is −.913 standard deviations from the mean. At $\delta=10^{-5}$ the Gaussian log likelihood relative to tensor is −.4915. The solver example $\delta=.5$ is grossly incompatible in that completion. The gas alone supplies no Shapiro probe.|
|[Double Pulsar, Eq. 48](https://arxiv.org/abs/2112.06795), radiation damping ratio .999963 ± .000063|The GR reference 1 lies +.587 standard deviations away. No rotating steady binary, no binding or reaction energy in the candidate. Its damping ratio is undefined. Assigning GR's residual to it or treating the lack of a binary as zero radiation would be invalid.|
|[LVK GWTC-4.0, Table 9 and §5](https://arxiv.org/abs/2603.19019)|The survey disfavors pure alternative polarizations and remains uninformative for several tensor mixtures. The added pure tensor pole has zero scalar and vector radiation. Gas conservation alone allows both the pure and mixed scalar examples. No likelihood for the gas, which lacks a compact waveform and detector coupling.|
|[GW170817/GRB 170817A](https://arxiv.org/abs/1710.05834), relative speed range $[-3,0.7]10^{-15}$ under the paper's assumptions|Supply $\ell=\sqrt{4\pi}\,1.616255\times10^{-35}$ m from 0447 and nondispersive axial light. At 100 Hz, $p=2\pi f\ell/c$ gives axial group shift $-3.17\times10^{-81}$. This conditional shift fits easily. The body-diagonal gravity shift is $-1.97\times10^{-81}$ relative to the same speed unit. The gas has no direct body-diagonal photon. This comparison cannot validate a universal cone.|

The microscopic claim fails before an astronomical likelihood can be assigned. Its fixed dispersive coefficient is a property of the chosen stencil. The independent dimensionful length remains free. No observation here selects emergence over an otherwise identical fundamental lattice.

## Challenge ledger

Two independent reviewers received the source idea, conservation requirements and stability question before the numerical replay. They returned analytic challenges, with no shared scoring code. They are separate from the project's Agent B, whose review covers 0447. The implementing author wrote all replay code. No blind independent laboratory evaluation.

|Attack|Disposition|
|---|---|
|Field reviewer found line conservation, the centered virial obstruction and the resonant four-cell pair|Reproduced in [matter](matter.md), [field](field.md) and the [compact and box runs](packets.log). These refute the proposed sufficiency.|
|Stress reviewer found that half-step source interpolation forces stress above local density and suggested a transverse filter|Moment bound, alias correction and exact second oblique resonance in [field](field.md). Narrow to this derivative, support and lift.|
|Regular source corrections could hide the low-frequency event|Fourfold-symmetry projection bounds the leading term. Singular vertices remain open.|
|Self-review found that a longer-range filter matches all first-mode data|Second phase test and equal prior point forecasts in [lab](lab.md). Higher filters remain possible.|
|Reciprocal one-mode repair could hide external supports|Energy and current replay pass separately. Missing monopole feedback, free translation and nonlinear constraint closure remain open.|

The Lean proof covers local polynomial implications, a width induction step, coefficient and residue identities, stability, work, the quarter-cycle recurrence, a support inequality and statistical margins. The finite Z3 queries include five pinned satisfiable witnesses and fourteen exclusions over reals. In particular the periodic query checks only the zero sum of four nonnegative terms. The general time sum, Fourier analysis, covariance argument, physical assignments and experiments are analytical or numerical work outside the kernels.
