# LAW-0513 · Can six quantum exchange channels predict the Hubble tension?

| Sector | What changed and what could fail | Verdict and inputs |
|---|---|---|
| Gravity | Removing one equal component reduces the homogeneous logarithmic cell-volume slope by 2.51%. Test the zero-change limit and the signed response | Conditional on Friedmann gravity. Local backreaction open |
| Vacuum and cosmology | Predict 66.09 for geometric H and 68.99 for an ideal magnitude ladder. Compare to the adjusted pair and individual subsets | Fails the subset test. BBN density, BAO shape and flat expansion supplied |
| Dark matter | Five silent populations give cold/baryon ratio 5. Planck densities give 5.36 | Fails under standard transfer, even with adverse linear covariance |
| Clocks | 12 proper counts in 15 coordinate counts under an axial rescaling. With 90% efficiency expect 10.8 detections. Compare an independently prepared clock | Conditional. Count symmetry and preparation supplied |
| Distance | Radar span 6 contracts to 4.8 at axial speed .6. Compare fivefold refinement and the independent isotropic wave cone | Axial check passes. The two cones disagree |
| QFT and waves | Two linear branches have speed $1/\sqrt3$ in step units. Two additional branches lack the linear term. Compare axial and diagonal dispersion | Long-wave calculation passes. No physical photon or continuum field dynamics |
| Gauge and charge | A six-port current propagates Gauss law on 27 sites through 12 steps. Test arbitrary gradient rephasing | Kinematic pass with an imported compensator. Missing field work |
| Particles and masses | Rest energy over inertial energy at wave speed is $\theta/\tan\theta$. Refine the step at fixed physical frequency | Conditional. At .2 radians it differs from one by 1.34%. The phase is free |
| Quantum measurement | One incident port gives .45317 at the opposite port. Read all six outcomes. In stars test the independently frozen gain distribution | Device prediction conditional on Born rule. Stellar gain fails |
| Statistical mechanics | A resolved port has entropy 1.5688 nats. A four-percent log-distance shift requires large fluctuations for a broad class of gains | Population bound derived. Arrow and preparation open |
| Strong and nuclear | SU(3) transport changes a selected-port probability from .005325 to .004437. Test commuting and noncommuting rotations | Conditional on supplied color links. BBN uses measured nuclear rates. No confinement |
| Solids, fluids and plasma | A spatial fluctuation measurement and log candles can respond in opposite directions. Test matched populations in a common distance bin | Ideal uniform ladder correction fails. Plasma transfer and stellar physics assumed |

**Decision. The candidate fails.** The predicted enhancement of the ideal ladder rate, **4.375%**, is close to the known **3.999%**. Both absolute rates are too low, real estimators do not share one response and the proposed source statistics would make the stars much more scattered than they are. Counting gives a relative interval, a graph displacement and an inertial response in a specified walk. This is no evidence for an emergent origin of spacetime or a unified law. Manuscript on hold.

![Ideal rates with input errors and the measured residuals of 70 LMC Cepheids](test.svg)

## The hypothesis and its hardest test

I followed [Agent B #1093](https://github.com/prabhatg/no-time-physics/pull/1093) in place of the prior handoff proposal. The review and check were read first and the check output matched exactly. The earlier [#1088](https://github.com/prabhatg/no-time-physics/pull/1088), [#1089](https://github.com/prabhatg/no-time-physics/pull/1089) and [#1091](https://github.com/prabhatg/no-time-physics/pull/1091) establish the corrected pair. The [decision record](gate.md) was [committed](https://github.com/prabhatg/no-time-physics/commit/4e8cd7c930c8d66f754426a37e7d2e49384d7b28) before extracting the new tables. The tension and the general narrowness of Cepheid relations were known. The model is retrospective.

A quantum exchange has three axes and two signs. The [candidate](mechanism.md) identifies that count with both six equal gravitating populations and six optical amplitude channels. One population contains baryons. Five behave as cold matter. A nearby star has a random, persistent brightness pattern normalized to conserve power. Distant light is assumed to average over many such patterns. Taking logarithms before averaging makes the near calibration fainter, raising the apparent expansion rate. An ideal linear flux average has no such shift. The same hypothesis fixes both the mean shift and the extra scatter. That last link makes the near match to the Hubble ratio easy to challenge.

1. **[Common calibration](anchor.md).** The required net offset has magnitude .08514 mag. A common additive zero point on both sides cancels. Within the specified independent additive error budget for the Local Distance Network, the maximum 95% half-width is .04685 mag. Even a fully aligned geometry and photometric stress gives .07258. The conditional gate passes. An unconstrained differential offset fits perfectly. A deliberately wider stress dominated by one anchor reaches .08535. The independent maser comparison has only .0041 power for this effect. Stop any unconditional claim against calibration errors.
2. **[Absolute scale and subsets](forecast.md).** No Hubble number sets the model. The absolute scale uses a nuclear abundance and a dimensionless cosmological fit. The forecasts are 68.99 ± 1.04 versus 72.30 ± .57 for the ladder and 66.09 ± 1.00 versus 69.52 ± .42 km/s/Mpc for the comparison group. The model predicts no internal split among the three non-ladder categories. The [estimator challenge](review.md) shows that surface brightness fluctuations and expanding photospheres invalidate the category assignment. **Gate 2 fails.** The original forecast table remains visible. No rescue by fitting category offsets.
3. **[Separate stellar veto](stellar.md).** As a consistency check only, the frozen extra SD is **.46233 mag** versus **.08597 mag** for all 70 measured Large Magellanic Cloud Cepheids. The transformed log-period and brightness values were independently checked against all 140 source entries. Under independent gains and a gain-independent original list, even allowing the best 70 of 100 completions and a fitted line gives probability at most $3.34\times10^{-8}$ for the small residual event. This bound does not account for arbitrary selection before the 100-star list. A common host offset evades the test. No Gate 3 discovery claim.

## Result that survives the failure

For any positive mean-one near flux gain G with finite third moment and finite log variance satisfying $\mathbb E(G-1)^3\le2\mathbb E(G-1)^2$, and a mean-one distant gain, the ideal matched log-candle estimator obeys

$$
\boxed{\ln(H_{\log}/H_*)\le \frac5{12}\operatorname{Var}(\ln G)} .
$$

The [proof and counterexample](bound.md) cover all fixed positive weighted sums of independent exponential channel powers, even with unequal weights and a constant component. Producing the full adjusted central shift requires at least .33306 mag of near population scatter from this effect. For a common gamma shape the sharper minimum is .42998 mag. A constructed rare tail with about one event in 100,000 at roughly 7,552 times ordinary mean power breaks the broader moment assumption. Neither a universal ban on photon fluctuations nor priority for the inequality is claimed.

## What was derived and what was supplied?

* **Time.** The direction of input to output, a reference and a count grading are supplied. The product of opposite counts defines an invariant duration under an assumed reciprocal rescaling. There is no absolute tick rate, synchronization law or thermodynamic arrow.
* **Distance.** Incidence, inverse translations and separation of axes are supplied. Counted displacement and a conditional radar span follow. A stored delay can change the radar reading at fixed location. The equality length of about 105 Mpc is imported from cosmology for a crossover stress.
* **Inertia.** Curvature follows from one dimensionless coin phase and the supplied unitary. Its conversion to kg uses ℏ, pitch and time. The event count alone does not determine that phase. [Cross-sector tests](sectors.md) include refinement, field-law control 1 versus 1.184776, gauge transport and color.
* **Angle and dimension.** The cubic chart supplies three dimensions, orthogonality and sign. Port phases are in radians. No direction label is a physical angle until compared to a calibrated reference. Timed evolution on a fixed metric with identical preparations and optical response ties every accessible record.
* **Numbers.** Three axes and two signs are discrete inputs. The ideal ladder law has zero fitted continuous coefficients, one derived multiplicity, an assumed one-visible assignment, equal populations and independent complex Gaussian powers. Its two dimensionless empirical inputs are $\omega_b$ and $\Omega_m$ with the density reference fixed. It gives the conditional cold/baryon ratio, rate in units of 100 km/s/Mpc, log-candle multiplier and scatter. One extra radiation density and a block rule enter the crossover. The exploratory walk adds θ and the color experiment adds controlled rotations. Zero universal constants fixed. A single timed cold fluid and a conventional angular response can duplicate the tested counts.

## Prior results and review

| Previous comparison | Difference here |
|---|---|
| [0164](../LAW-0164/README.md), [0389](../LAW-0389/README.md) | No scalar coupling to atomic lines and no stochastic vacuum replay. Baryon calibration and optical redistribution are the new assumptions |
| [0403](../LAW-0403/README.md), [0404](../LAW-0404/README.md) | No galaxy force scale or underpowered high-redshift acceleration discriminator is reused |
| [0447](../LAW-0447/cosmology.md) | The frozen interface model is closed. Here the background is flat ΛCDM and the estimator changes |
| [0507](../LAW-0507/anomaly.md), [0508](../LAW-0508/README.md) | Keep the anomaly-first decision procedure and neutron failures. Use a stellar veto on a cosmic prediction |
| [0509](../LAW-0509/clock.md), [0510](../LAW-0510/README.md) | Common units still cancel. The field control remains independent |
| [0511](../LAW-0511/data.md), [0512](../LAW-0512/sky.md) | No monotone attenuation or Poisson return. Fluctuations at fixed mean power can shift a log estimator. The failed electron and hidden-path proposals remain closed |

Three independent reviewers received the decision record. The calibration reviewer quantified the unmeasured offset, the physical transfer reviewer supplied the wrong-sign fluctuation test and the stellar reviewer reconstructed all rows and bounded deletion effects independently. The lead checked the transformation, conditional common scale, dispersion and broader moment bound. The external comparison remains retrospective. [Literature, likelihoods, powers, corrections and alternative calibrations](forecast.md) are part of the decision.

## Verification

[Lean](Work.lean) · [Axioms](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/53181669740) · [Z3](checks.py) · [Queries](checks.smt2) · [Results](checks.log) · [Figure](figure.py) · [Manifest](MANIFEST.sha256) · [Archive](../../archives/LAW-0513.zip) · [SHA-256](../../archives/LAW-0513.sha256) · [Clean replay](../../archives/LAW-0513-clean.log) · [Handoff](../../LAW-0513-handoff.md)

Extract the ZIP and run **bash verify.sh --skip-lean** inside LAW-0513. For the full proof use **bash verify.sh** with Mathlib and Lean v4.19.0 configured. Inputs are embedded. No random draws. Seven logs and the figure replay, with exact query, solver and SVG comparisons. Other numerical tokens allow relative .000004 and absolute $10^{-10}$. The clean log records dependencies. The first Lean run had normalization and parser errors. They were corrected. The successful run checks 28 declarations including the weighted finite scatter inequality given scalar and moment premises, with no sorryAx. Z3 gives 245 unsatisfiable challenges and 3 satisfiable controls, including all 49 bounded null count pairs, 96 channel and domain cases, 48 signed axis relabelings, 28 three-weight partitions of six and 12 dust counts. These are bounded checks. They do not establish the physical mapping, the integral argument or the data analysis.

**Next comparison.** Can the same sources measure a host-wide change in light propagation and a change in gravitational-wave amplitude independently of the assumed expansion rate? Compare calibrated standard sirens with geometric and optical distances before proposing another Hubble shift. The target is a joint signature that a single photometric offset cannot counterfeit.
