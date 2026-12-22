# Proposed one-LAW test • Recoil, phase and an independently measured mass

## Why this is the next question

The [original action note](../../../project/action_scale_note.md) and [G40 brief](../../../project/G40_unified_action_comparison.md) already distinguish an overall unit from a ratio. [B205](../../../docs/B205.md) showed in simulations how a grating phase can hide a rival force. [0103](../studies/LAW-0103/README.md) and [0104](../studies/LAW-0104/README.md) restricted the generators commuting with an independently assigned energy, with specific locality conditions. Enlarging the generator basis or allowing small average errors changed the answer. [0130](../studies/LAW-0130/README.md) needed a separate centre-of-energy principle. [0379](../studies/LAW-0379/instrument.md) used photon momentum ℏk in the instrumental model and [explicitly proposed a second species](../studies/LAW-0379/README.md). [0397](../studies/LAW-0397/README.md) identifies a Hamiltonian direction only in a stated span. None of those results alone proves atom-to-light transfer.

## First gate • derive or find the hidden assumption

1. Write a closed system including atom, light, supports and pulse source. Define the mechanical momentum and energy by independent balances. Allow the phase generator and translation generator to be independent initially. Require local exchanges, state all extra symmetries and a fixed interaction range. Exhibit a nonzero transfer. Do not insert a common conversion into the translations being tested.
2. A useful lemma concerns two ports exchanging signed wave number q and −q. If mechanical changes are κ₁q and −κ₂q and add to zero, then κ₁=κ₂ for q≠0. This assumes independently established additivity of both quantities. For three ports, transfers (1,−2,1) and conversions (1,2,3) conserve both sums. Uniform conversion needs the permitted transfer vectors to span the zero-sum subspace, or an independent reason the other directions cannot occur. With rows A, the condition is Aκ=0. If rank A=n−1 and A1=0, only constant κ survives. A connected list of pair exchanges suffices. Connectivity of simultaneous multiparty events alone does not. Bound the finite-precision loss with the smallest nonzero singular value. This is elementary linear algebra.
3. Apply the same check to energy and angular frequency. Even if each conversion is universal across ports, equating the two conversions needs a bridge. State where that enters. If the apparatus uses a common quantum translation operator or a pulse law that already forces the equality, record it as an assumption. Seek a local, energy-conserving extra generator and an unobserved recoil channel first.
4. Stop the derivation claim if either the shared scale or its link to actual readings has been inserted. A proof confined to a model should be labeled conditional. No absolute SI action, emergent time or Newton coefficient follows.

## Historical diagnostic, already seen

Let $r_s$ be the published recoil estimate traditionally called $h/m_s$. Let $A_s$ be the neutral atomic relative mass. Form the dimensionless check

$$
R=\frac{A_{\rm Cs}r_{\rm Cs}}{A_{\rm Rb}r_{\rm Rb}}.
$$

Under the conventional extraction $R=1$. This is an overdetermination check. Both extractions can use the same photon law. Their ratio could equal one even if a separate photon-to-matter conversion were wrong. A hypothetical nonstandard interaction needs a fresh prediction of the original measured pulse phases or velocities.

Use [CODATA 2022, input labels D3–D6 and correlation D5,D6](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf), keeping the published input precisions. The [cesium](https://arxiv.org/abs/1812.04130) and [rubidium](https://doi.org/10.1038/s41586-020-2964-7) determinations were already known. Do not multiply the resulting statistic by the equivalent α comparison.

|Species|Recoil input in 10⁻⁹ m²/s|Relative mass|
|---|---:|---:|
|⁸⁷Rb|4.59135925890(65)|86.9091805291(65)|
|¹³³Cs|3.0023694721(12)|132.9054519585(86)|

Assume independent recoil errors, independent of both masses, and mass correlation .1032. Combine fractional variances with the negative twice-covariance term for the mass ratio. First-order propagation gives **ln R = +2.33104 ± .43425 parts per billion**, of which the mass ratio contributes .09371 ppb in standard uncertainty. The nominal pull is 5.37. Scaling all four standard errors by the 2.5 used for the inconsistent α input group gives a sensitivity pull of 2.15. These are alternative uncertainty conventions on the same old measurements. Neither is evidence for a species-dependent Planck constant. [Prior universality work](https://arxiv.org/abs/1312.3566) and [modified dispersion tests](https://arxiv.org/abs/2508.06171) further limit novelty.

The [AME2026 release](https://amdc.impcas.ac.cn/web/masseval.html) lists an atomic mass table and covariance archive. Only release availability was checked. Before updating the diagnostic, trace the input ions, charge states, binding corrections, reused masses, shared standards and any recoil-dependent inputs. Missing correlations require bounds. Updated masses alone cannot supply a fresh recoil measurement.

## Second gate • a measurement capable of losing

In log units model a trimmed reading as $Y_{sa}=\mu+d_s+b_a+i_{sa}$, where s labels species, a labels apparatus and i denotes their interaction. The two leading measurements occupy opposite cells. With i=0, their difference estimates $(d_C-d_R)+(b_B-b_A)$. An equal shift moved from species to laboratory leaves the data invariant.

* Measure one species in both instruments or both species in one instrument. A third cell identifies separate additive differences. Complete the fourth cell to test the additivity assumption via $Y_{CB}-Y_{CA}-Y_{RB}+Y_{RA}$. Reading zero does not eliminate a persistent species-dependent bias.
* Use an independent mass comparison, reverse the momentum transfer and vary the pulse number, beam curvature and interrogation time. Measure wavefronts independently. [NIST's wavefront work](https://www.nist.gov/publications/wavefront-mapping-absolute-atom-interferometry) shows a calibration method. It supplies no correction to these two experiments.
* Add a **different kind of reading**. For signed optical wave number transfer q in rad/m assume mechanical $p=p_0+\kappa_p q$ and measured angular phase frequency $\omega(q)=[E(p)-E(p_0)]/\kappa_E$. If a separate trajectory measurement gives $v=dE/dp$, integration yields $\Delta\omega/\int_{q_1}^{q_2} v(q)\,dq=\kappa_p/\kappa_E$ for a nonzero denominator. This cancels an arbitrary differentiable dispersion under the hypotheses. Using velocity inferred from the very same measured phase derivative would impose the result. Choose a one-sided interval, repeat with reversed sign, account for finite sampling and independently calibrate baseline, elapsed time and the source. The q and ω definitions use radians. No assurance of ppb trajectory precision is implied.
* **Prospective threshold.** A 1 ppb reference deviation chosen for planning needs total SD ≤.3085 ppb for 90% two-sided Gaussian power at .05. Historical SD gives .634 power or .151 with the wider convention even before fitting an unconstrained lab offset. Neither meets the gate. The 1 ppb figure is an illustrative resolution target, not a theoretical prediction. With independent equal per-species errors, a single same-instrument difference needs ≤.218 ppb per cell if all other errors vanish.
* Before any future fit, freeze actual alternative amplitudes, covariance and cuts. For a forecast compare the point restriction to a zero-centred 1 ppb Gaussian species offset with 0.3 and 3 ppb sensitivities, identical independently calibrated lab priors and a separately priced interaction rival. Report both normalized predictive evidence ratios and simulated power. No evidence for a species mechanism from a likelihood flat along a species–apparatus direction. If no independent input bounds that direction, stop.

This plan can return an informative impossibility or a minimal measurement specification now. It cannot deliver a fresh empirical detection from the two existing cells.
