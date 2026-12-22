# Measurement and prior sensitivity

## What is new here

The historical rivals include [parity](https://doi.org/10.1103/PhysRevD.41.1286), [spontaneous CP](https://doi.org/10.1103/PhysRevLett.53.329) and [Peccei–Quinn relaxation](https://doi.org/10.1103/PhysRevLett.38.1440). See [B's prior-art review](https://github.com/prabhatg/no-time-physics/pull/881) and the [original LAW's history](../LAW-0415/memory.md). [Cherchiglia and Nishi](https://arxiv.org/abs/2004.11318) and [collaborators](https://arxiv.org/abs/2103.04798) studied constrained mixing, [Valenti and Vecchi](https://arxiv.org/abs/2105.09122) derived CKM requirements and mediator loops. [Dine and Draper](https://arxiv.org/abs/1506.05433) and [quality and cosmology](https://arxiv.org/abs/2212.03882) explain the UV problem and possible extra gauge protections. The contribution here is a spectral test of the specific two-contact escape, a finite deficit relation and a phase-independent bound on the norm of a dangerous operator's response, tested on one calibration. The matrix inequalities and Nelson–Barr mechanism are established. No literature priority claim.

[0164](../LAW-0164/README.md)–[0166](../LAW-0166/README.md) separated threshold sensitivity, color alignment and compact photon directions. [0258](../LAW-0258/README.md)–[0260](../LAW-0260/README.md) separated cold masses from thermal stability and showed that an independent flavor direction can matter. Neither series supplies today's Yukawa texture. [0411](../LAW-0411/study.md) motivated the cutoff stress. Read the old screens as scope controls. Their likelihoods are not multiplied into this analysis.

## Calibration and experimental distance

[Antusch et al.](https://arxiv.org/abs/2510.01312), table 2 via [0414](../LAW-0414/data.py), linear interpolation in log scale at M=513974356.2636227 GeV. All six quark Yukawas and four mixing parameters remain charged to calibration, even though the bounds need only the down eigenvalues and mixing in the diagonal up basis. No held-out mass fit. For one pair and fixed M there are four entries of the real Gram and a complex row. Remove the common phase and a relative rephasing of the isolated family in the mass/current sector. Add three up values. Eleven physical continuous mass/current parameters remain. The reconstruction establishes local rank ten on the nondegenerate calibrated outputs, with one continuous freedom r. Phase choices can become physical when the scalar interactions are also specified. The term “pair” refers to an allowed off-diagonal element in the real Gram. It need not be present in the measured light Gram.

Pair 12 at r=y_b has ‖b‖=18.64829, physical leading heavy mass 18.67508 M and total leading row loss 2.44×10⁻²⁰ at v₀=174 GeV. Fixing parameters at M and omitting running between thresholds is a diagnostic. The other choices give heavy masses 948.49 M and 224.69 M. Neither obeys the imposed scalar hierarchy. We omit their portal extrapolation. Pair 23 is also poorly suited to a perturbative small-coupling approximation.

**Exploratory feasibility check.** [PDG 2025 §12.4](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf) gives direct sums 0.9984±0.0007 and 1.001±0.012. Use independent Gaussian errors only to illustrate the contrast Δ₁−RΔ₂. At R=.00781257 the residual is 2.277 errors (two-sided p=.0228, likelihood relative to free contrast .0749). At .01073 it is 2.263 errors. Size .05 gives power .620 or .613 against (.0016,0). These do **not** distinguish this high-scale model from exact unitarity. Assigning the entire first central shortfall to leakage at the central ratio would require Δ₂≈.205, outside small deviations. Only use this as a reductio of that extrapolation. A joint fit would need nonunitary currents, common running, covariance and the actual light mass moment. No Bayes factor from double-counting a unitary calibration. A direct comparison needs superallowed beta transitions, kaons, charm and semileptonic heavy-flavor decays. LHC limits on weak-scale singlets cannot resolve these benchmark masses.

## Strong phase and the neutron

With two independent real component vevs u=100 M the possible dimension-five column is C=ε(c+i d), ε=u/(2.435×10¹⁸ GeV). Compare the leading slope to the size of an **allowed** coefficient. Z=bY⁻¹ and Q₀=ε‖Z‖. A unit coefficient along iZ†/‖Z‖ gives |θ|=atan Q₀ exactly for one singlet. Along Z† the phase stays zero here. The entire five-error box has Q₀<.003 by tr K, so the positive-real branch is safe. This comparison leaves bare angle and all other EDM contributions zero, including the portal. Each source is stressed separately.

Use the signed [PSI measurement](https://arxiv.org/abs/2001.11966), 0.0±1.1±0.2 in 10⁻²⁶ e cm. Independent Gaussian errors. With σ=√1.25 × 10⁻¹³ e fm, conversion mean k and standard error w, relative likelihood is

$$
L(t)=\frac{\exp[-k^2t^2/(2(\sigma^2+w^2t^2))]}{\sqrt{1+w^2t^2/\sigma^2}}.
$$

|Conversion in e fm|θ at 90% power|Frozen pair 12, zero / uniform axis BF at half-widths 1, .01, .0001|
|---|---:|---|
|[Liang et al.](https://arxiv.org/abs/2301.04331) −.00148 ± .00014 ± .00031|2.74×10⁻¹⁰|22.85 million, 228765, 2290|
|[Blum et al.](https://arxiv.org/abs/2607.10606) −.0050 ± .0004 ± .0008|7.75×10⁻¹¹|79.68 million, 796779, 7968|

Power integrates the conversion uncertainty for a two-sided 5% rejection region. The second conversion has unresolved continuum, finite-volume and chiral uncertainties. No pooling. The primary example has Q₀=.002313. The unit direction has essentially unit power under either conversion, conditional on the Gaussian tails. A future statistical sensitivity of 10⁻²⁷ e cm would lower these power thresholds by roughly 11.2 at unchanged conversion errors. No forecast that an experiment will attain that sensitivity.

**Exploratory check against cherry-picking.** Take all six independent real coordinates uniform in a ball of radius R. In units of R any projected coordinate y has density 16(1−y²)^(5/2)/(5π). Hence |θ|≥atan(Q₀R|y|/(1+Q₀R)). L decreases with |θ|. Replace Q₀ by its lower bound and the marginal density by its maximum. [odds.py](odds.py) integrates the resulting upper envelope with interval arithmetic and left endpoint rectangles. The reciprocal is a conservative lower bound for zero versus the whole ball. The coarser and finer rules agree within 1%. See also [independent adaptive quadrature](scores.log).

|Radius|Any real Y, Liang / Blum|Only pair 12, Liang / Blum|
|---|---:|---:|
|1|>44,685 / >155,601|>5,222,433 / >18,207,067|
|.01|>447 / >1,556|>52,340 / >182,265|
|.0001|>4 / >15|>524 / >1,822|

The broadest one-singlet class no longer clears the preselected factor ten under both conversions **by this bound** at the smallest radius. The conditional static ideal axion and hand-zero controls have identical predictions, BF=1 against one another. The inverse factors compare the column model to either control. These are normalized prior integrations of one test. A full axion, cancellation or UV evidence ratio is undefined without its other observables and priors. Fisher rank for a single neutron summary is one in the six column components, still at most one with the loop included. It measures a net angle. The matching scale and vevs are supplied. At vanishing coefficient the scale has no separate first-order response.

## Radiative counterexample

Use [Alves et al. Eq. 152](https://arxiv.org/pdf/2506.03257) for the specified part of the leading one-loop logarithm. Set the scalar mass-squared matrix to u²I, the two couplings to F₁=Re b/100, F₂=i Im b/100 and the portal difference to .01 in their conventions. At fixed vacuum choose the scalar couplings anew for b′=exp(iφ)b. Every mass and current stays fixed but

$$
\bar\theta_{\log}=\frac{.01\ln(u/M_H)}{16\pi^2\,100^2}\,\operatorname{Im}\left(e^{2i\phi}\sum_j b_j^2\right).
$$

This compares physically different CP-basis interactions. Rephasing the full Lagrangian would preserve Im tr F₁F₂†. In the pair 12 reconstruction a zero and ±3.412×10⁻⁶ are both possible. Peak likelihoods relative to zero are 7.46×10⁻⁹ and 6.00×10⁻¹² with power effectively one. The scale ratio is only 5.35. Finite matching, running, remaining interactions and possible other phases matter. A zero here does not compute the first surviving higher order. The scalar sign is unobservable in the calibrated mass/current data. At extrema the phase derivative of this log vanishes. No complete loop prediction or new unconditional number follows.
