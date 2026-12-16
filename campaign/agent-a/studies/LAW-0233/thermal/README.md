# How much does a temperature history buy?

[Protocol](plan.md) · [Adversarial follow-up](added.md) · [Test](test.py) · [Log](test.log) · [Agent B #500](https://github.com/prabhatg/no-time-physics/pull/500)

**A calibrated threshold is a serious rival. An unrestricted Einstein fluid can reproduce the entire homogeneous experiment.** This limits what an apparent curvature trace establishes even if the perturbation tests pass. All exposures here describe synthetic Gaussian blocks. Nobody observed seven independent radiation eras.

## Which temperature?

Take the exact [LAW-0232 witness](../../LAW-0232/nonlinear.md), with E/p=.0092407184 and right-side fraction .991396911. Use a free redshifting thermometer t=T_free/T★=1/(B y_L), with B=1 at the witness. This can be an energetically negligible collisionless spectrum. It requires an independent spectral standard at L. It need not be at the equilibrium temperature of the plasma. [The solver](background.py) is the parent's homogeneous system. The audit inverts B y_L at each tagged t, with both leaf loads varying as B⁻⁴. This analysis is conditional on viability over F=B⁻⁴=.24010 to 2.85611, including scales relevant to the probe. Its use of the homogeneous solution is independent of the numerical perturbation test.

The left ratio C=R/(3H²) grows from .005734 at t=.7 to .023486 at 1 to .064479 at 1.3. Near dilution C scales as t⁴ to leading order. At the different reference split f=.84375 the values for E/p=.01,.1,.3,1 are .01512,.12582,.27397,.45227. The corresponding local H/√s are .00536,.01653,.02740,.04493. A shift in C is not itself the fractional shift in H, an abundance or a matter trace measurement.

## Thermal competition

In flat single-metric Einstein cosmology at vanishing cosmological constant, C=(e−3P)/e for the **whole** stress. Use pressure P=T_b⁴ h(T_b) at zero chemical potential. Then (e−3P)/T_b⁴=d h/d ln T_b. Adiabatic expansion of an equilibrated component gives t proportional to T_b[(e+P)/T_b⁴]^(1/3). Equating the two thermometer readings throughout a crossover would change the template. The comparisons below are alternate thermal environments calibrated at their own midpoint. They are not simultaneous components at one known absolute temperature.

* **QED and perturbative QCD.** For h≈h₀−A g² with A positive, the first running correction is −2A g β(g), negative for weak massless QED and positive in asymptotically free QCD. See [thermal QED](https://arxiv.org/abs/hep-ph/9409269) and [hot QCD](https://arxiv.org/abs/hep-ph/0605057). The one-loop shape varies logarithmically, while the dilute gravity correction grows as a fourth power. We deliberately allow either fitted sign and more amplitude than a weak anomaly typically has. Illustratively, one massless unit-charge Dirac species and photons have A=5/288, β=e_el³/(12π²). With α≈1/137 the leading pure running fraction is about −1.4×10⁻⁶. The test uses stylized (1−.002 ln t)⁻² and (1+.2 ln t)⁻² shapes for QED and QCD. No perturbative QCD extrapolation into the crossover is justified.
* **QCD crossover.** [HotQCD, Table I](https://arxiv.org/abs/1407.6387) gives (e−3P)/T_b⁴=4.05 with errors −.16,+.14, and e/T_b⁴=8.89 with errors −.54,+.52 at 200 MeV. That gives a pure-QCD central C≈.456. With a fixed illustrative spectator e/T_b⁴=5.675 the combined C≈.278. Both can rival a large background effect. Use seven central rows, 140 through 260 MeV at 20 MeV intervals, and linear interpolation versus t with t=1 at 200 MeV. The resulting combined C rises then falls. No uncertainty on that ratio or evidential weight against real QCD follows without the lattice covariance, composition and thermometer errors. The crossover already includes interactions. Do not add the running-QCD proxy to it.
* **Particles crossing a mass threshold.** For one Maxwell–Boltzmann degree of freedom at u=m/T_b, P/T_b⁴=u²K₂(u)/(2π²) and (e−3P)/T_b⁴=u³K₁(u)/(2π²). The same spectator loading gives C=.00703 at u=4. A threshold has a peak tied to m and entropy redistribution. Its steep tail can match an apparent fourth power across a narrow temperature band. A relic that froze out requires separate number evolution.
* **Dark radiation in Einstein gravity.** A free extra conformal bath has zero trace whatever its density. It changes the expansion normalization and the fraction of free-streaming stress, and dilutes other trace contributions. Pure dark radiation cannot fit C>0. With fixed visible pressure, a joint measurement of the normalization H(T), radiative shear and temperature dependence tests this alternative. The extra radiation in the three-metric solution has a different transfer to local curvature. It does not become cold matter merely by occupying another leaf.

The ranking below addresses a stricter shape question after allowing an amplitude calibration. These rescaled shapes are regression models. A fitted normalization need not correspond to an equilibrium species abundance with the same entropy history.

## Joint Fisher information and exposure

In flat homogeneous geometry use two dimensionless readings per epoch,

    Y₁ = 4 − d ln H²/d ln t
    Y₂ = 4 − Ric(k,k)/H².

Both have mean C. Here k is a locally unit-energy null vector, Ric(k,k)=−2 dH/dτ, and t∝a_L⁻¹. The second reading is local optical Ricci focusing inferred from angular bundles. Ordinary projected lensing shear does not measure this quantity directly. Normalization, initial beam data, spatial curvature, finite differences and temperature standards have to be controlled. These two readings come from the same geometry and supply no second independent physical equation.

Assume direct Gaussian errors on the compressed slope and optical readouts, σ=.06,.08, correlation .25. This is a design covariance S which includes the H and temperature errors by stipulation, with no claim about surveys. Different epochs and attempts are assumed independent after calibration. One attempted block covers all seven epochs. Exactly four of each five attempts return complete records, with the fifth flagged missing and no revocations. For n retained blocks the Fisher information for the vector of seven C values is n G I₇ where G=1ᵀS⁻¹1=351.852. For model Jacobian J it is n G JᵀJ. The information for the leaf's midpoint amplitude is 5423.18 per retained block at fixed shape.

Project the leaf vector c onto the orthogonal complement of each null shape v. The projected vector d annihilates all null amplitudes. Combine each Gaussian pair with weights S⁻¹1/G, then project on d. A unit-variance one-sided test has null mean zero and mean √(n G dᵀd) at the stated leaf signal. At size Φ(−3) and 90% power the required attempted blocks are 5 ceil[(3+Φ⁻¹(.9))²/(4 G dᵀd)]. An extra constant column profiles common additive bias. Each row is a pointwise test, without any search guarantee.

| Rival | Attempted blocks | With free offset |
|---|---:|---:|
| Pure conformal bath | 10 | 25 |
| HotQCD crossover | 20 | 45 |
| Running QCD | 20 | 185 |
| Running QED with free sign | 25 | 250 |
| Threshold at u★=4 | 75 | 175 |
| Closest scanned u★≈6.925, then held fixed | 2825 | 3750 |

The scan minimizes residual over .2 to 30 on a logarithmic grid then refines the best interval. The last row is optimistic for a composite mass search. The −1 printed for an exactly fitting hypothesis denotes no finite discriminating exposure.

For 50 attempts (40 complete), use exact-mean synthetic c and midpoint-normalized shapes v with signed Gaussian amplitude prior of standard deviation τ=.05. Set W=nG and α=1+τ²W vᵀv. The natural log evidence relative to zero trace is

    [τ² W² (cᵀv)²/α − ln α]/2.

This follows by a one-dimensional Gaussian integral and agrees with the full covariance calculation. Against the equal-weight mixture of the four nonzero fixed thermal shapes, log₁₀ BF of the stipulated viable second-leaf shape is **3.313**. Varying τ from .02 to .1 gives 3.554 and 3.277. Against the threshold family alone with a log-uniform mass prior from .2 to 30 the result falls to **1.177**, agreeing for 201 and 401 quadrature points. Freezing the retrospectively best mass gives .0591, a sensitivity test using the same signal to select the rival. These odds condition on a fixed leaf shape and stability, not a prior over stable multimetric actions or physical thermal histories. No empirical posterior is claimed.

## A surviving rival with thermodynamics

Given the entire measured H(t), set e_eff=3M²H² and P_eff=e_eff(1−C)/3. The flat Einstein continuity equation holds identically. Wherever e_eff is monotonic this defines a barotrope with adiabatic sound speed

    dP_eff/de_eff = (1−C)/3 − (dC/d ln t)/[3(4−C)].

At the seven epochs the speed squared is .2913 to .3296, with positive pressure and energy. Two step sizes in log B agree within 10⁻⁷ at the samples. An equilibrium interpretation at zero chemical potential permits T_eff proportional to (e_eff+P_eff) a_L³ by choosing constant comoving entropy. Calibrated at t=1, the ratio T_eff/T_free ranges from 1.0090 at .7 to .9792 at 1.3. A thermometer coupled to that bath could detect the drift. A separately conserved ideal radiation tracer on the leaf would have constant ratio. The assumed shift-symmetric scalar does not supply a microscopic bath thermometer.

This effective rival spends a free equation of state, with no extra tuning of the two geometric readings once H is matched. The joint shape Fisher matrix becomes singular after unconstrained per-epoch nuisance functions. No finite number of these blocks can reject it. To distinguish known thermal rivals, measure total e and P independently, calibrate the mass spectrum and entropy steps, test C−(e−3P)/e and compare pressure perturbations with growth and lensing on the same modes. An unobserved component or free anisotropic stress can preserve that ambiguity. The homogeneous equations supply no lensing transfer prediction for the inhomogeneous test.

## Binding and scale

A nucleon's renormalized rest mass already includes its QCD trace contribution. Counting both as separate cold densities would double count it. See [Ji's nucleon mass analysis](https://arxiv.org/abs/hep-ph/9410274). For a deliberately simple post-annihilation example with baryon-to-photon ratio 6.1×10⁻¹⁰, m_b=939 MeV and g★=3.36, the nonrelativistic excess e_b/e_rad≈1.26×10⁻⁶ at T=.1 MeV. A 1% rest-mass deficit applied to every baryon changes the trace fraction by about 1.26×10⁻⁸ if the released energy becomes radiation at fixed total energy. Composition and binding history matter. This is below the present toy resolution and does not replace a nuclear reaction network. The 1 MeV control keeps the same assumed baryon-to-photon ratio while varying g★, omitting entropy release. Nuclear changes can still alter element yields.

Neither the anomaly cubic, generation count n=3, colour number, nor binding energies follow from this exercise. The kinetic shares and masses are supplied. Stability of a chosen perturbation model cannot determine internal gauge representations. Proper times, Fourier lengths, tracer calibration and temperature standards here use the background. A fundamental metric with the same records remains allowed.

Run `bash replay.sh` with the parent environment. Numerical likelihoods and thermal shapes are reproducible design checks. No trial used sky data.
