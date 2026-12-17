# From Planck marks to a changing vacuum

[Protocol](plan.md) · [DESI inputs](desi.txt) · [Generator](history.py) · [Outcomes](history.log) · [Follow-up](follow.md) · [Controls](checks.py) · [Checks](checks.log)

**The near match in LAW-0167 is a conditional normalization.** Smoothing the mark history while preserving its fixed-volume variance did not recover the observed distance shape in this trial. A fading response to new marks permits rare joint passes. It costs an extra memory scale, and its rise from zero is inconsistent with a positive heat reservoir as the only compensator. There is no joint derivation of the observed density, the evolution and a conserved local measurement from one Planck input.

## Source and scale audit

[Ahmed, Dodelson, Greene and Sorkin](https://arxiv.org/abs/astro-ph/0209274) introduced the fluctuating action model of everpresent Λ. See [Zwane, Afshordi and Sorkin](https://arxiv.org/abs/1703.06265) for tests including a different, bounded stochastic model. [Das, Nasiri and Yazdi I](https://arxiv.org/abs/2304.03819) examine the dynamics, and [Part II](https://arxiv.org/abs/2307.13743) reports successful but rare supernova histories and serious CMB challenges for the examined models. [LAW-0167](../../LAW-0167/mechanism.md) already cites the proposal and its [data note](../../LAW-0167/data.md) discusses later tests. The lag and fading kernels below are new controls in this campaign. No literature priority is claimed.

Use c=ℏ=1, reduced mass M_P, a supplied Hubble unit H*, x=H*⁴ V for past-cone four-volume V. Independent, centered unit-action marks at density M_P⁴ give D=ρ/(3 M_P² H*²)=B(x)/(3x) in the large-count Gaussian limit, with B a standard Brownian motion. Hence rms D=1/(3√x) at **fixed** x. Separate histories anchored to a prescribed x from feedback stopping at a prescribed a.

Numerical integration with a flat reference E²=(H/H*)²=.3/a³+.00009/a⁴+.69991 gives x=.12910967 today. The critical unit in the original calculation was 2.50×10⁻¹¹/.69991 eV⁴. This gives 3.31358×10⁻¹¹ eV⁴ rms, a factor 1.32543 against the original 2.50. Dividing by the separately rounded 2.52 gives Agent B's 1.315. Holding x fixed but consistently using 67.4 km/s/Mpc and 2.435×10²⁷ eV gives rms 3.41090×10⁻¹¹ eV⁴. Removing the constant from the reference cone at the same H* gives x=.37571139, rms 1.99950×10⁻¹¹ eV⁴. This last geometry has H(today)≠H*. The result has the right order given a late expansion scale. Both H* and the first reference cone already contain cosmological information.

For any deterministic fixed-cone linear estimate ∫k(u)dB(u) preserving the response to a uniform action drift, ∫k=1/3. Cauchy gives ∫k²≥1/(9x), saturated only by the uniform kernel. Smoothing cannot lower this variance at unchanged drift sensitivity. A different temporal covariance, saturation, attenuation, nonuniform prior or extra observations can change the question.

## Causal homogeneous feedback

Prescribe the matter-plus-radiation term above and evolve E²=.3/a³+.00009/a⁴+D. Start at a=1/1100 with earlier matter and radiation only. In each arm draw the prehistory marks on this geometry. Every realization retains its own H(today). Use three candidate response laws.

* **Raw.** D=B(x)/(3x). Brownian pressure is only distributional under separate conservation.
* **Lag.** D=∫₀ˣ B(u)du/(√3 x²). The equivalent kernel is (x−u)/(√3 x²). It has the same fixed-x variance as raw, with drift response √3/2 times the original. D is differentiable away from x=0.
* **Freeze.** D=∫₀ˣ exp(−u/b) B(u)du/(3b²). The equivalent kernel is [exp(−u/b)−exp(−x/b)]/(3b). Its fixed-x variance grows from x³/(27b⁴) at small x to 1/(18b) as x grows. The density need not vanish at late times. The response to a uniform drift tends to 1/3. The physical crossover b/H*⁴ is a new input. The two choices b=.001 and .03 are illustrative. Neither is calibrated per history.

For deterministic volumes the variance claims follow from the Itô isometry and [symbolic integration](checks.py). The simulation draws each step causally. With conformal moments m_j=∫a⁴(η′)(η−η′)^j dη′, x=4πm₃/3. Prehistory has a=√.00009 η+.3η²/4, so eight Gauss nodes suffice for these polynomials. At each forward step translate the moments by the binomial theorem with h=|Δz|/E_left, adding a_mid⁴ h^(j+1)/(j+1) using geometric midpoint a. This gives a strictly positive shell Δx while the sampled expansion is positive.

Draw ΔB=√Δx ξ. In the lag arm the area increment is Δx[B_left+√Δx(ξ/2+ζ/√12)]. For freeze write t=Δx/b, J=1−exp(−t), m=J/t. The increment in 3b²D is

    b exp(−x_left/b) {B_left J + √Δx [(m−exp(−t))ξ + √(m[(1+exp(−t))/2−m]) ζ]}.

These are the Gaussian conditional moments from projecting each shell kernel onto the constant function and its orthogonal complement. ξ and ζ are fresh independent standard normals. Common draws across arms reduce some comparison noise without specifying a joint physical evolution. The shell distribution is exact given the explicit step, up to arithmetic and a small-t series. The geometric evolution has discretization error. It does not account for intra-step turnarounds or backreaction within the shell.

## What the observations test

The [six anisotropic bins](https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf#page=15) from [DESI DR2 II](https://arxiv.org/abs/2503.14738) Table IV are LRG1, LRG2, LRG3+ELG1, ELG2, QSO and Lyα. Use the two correlated ratios M=D_M/r_d and R=D_H/r_d per bin, with uncertainties and correlation r in the supplied transcription. Compare F=E∫₀ᶻ dz/E by trapezoidal quadrature against M/R using

    C = Σ (M−FR)²/(σ_M²+F²σ_R²−2Frσ_Mσ_R).

This shape screen cancels r_d. Require C≤C_flat using .69991 and the identical mesh. Additionally require .6≤D_today≤.8 and compare 67.4 E(.12) to [H(.12)=71.33±4.20 km/s/Mpc](https://doi.org/10.3847/1538-4357/ae610a) within twice that quoted error. The 2026 chronometer point uses stellar aging and a separate clock calibration. We use a point approximation to each observational redshift window. Constant Λ gives H(.12)=71.3782 and C≈6.21656. Cross-bin correlations, shared survey selection, window effects, chronometer population errors outside the quoted uncertainty, spatial variations and perturbations are unmodeled. These retrospective filters do not give a joint likelihood or Bayes factor.

## Numerical results

The previous **0/32,768** was the unit, present-anchored *fixed-cone* shape experiment in [LAW-0167](../../LAW-0167/data.md). Its separate unit feedback trial had four expanding paths out of 32,768 at the primary resolution. This new experiment integrates feedback throughout and includes a chronometer comparison. It uses the same BAO data, so it is not an independent data replication.

All counts below have denominator 16,384 per row. Failed paths stay in the denominator. Band, shape and clock columns each require expansion and the named single screen. Grid k subdivides each late interval down from z=2.33, including a new node at .12, with 32k steps at earlier times. The [full log](history.log) retains early and late failure counts and joint pass draw IDs. Seeds PCG64 240000+k, no path optimization.

| Arm, k=32 | Expanding | Band | Shape | Clock | Joint | Joint k=8,64,128 |
|---|---:|---:|---:|---:|---:|---|
| Raw | 1 | 0 | 0 | 0 | 0 | 0,0,0 |
| Lag | 65 | 0 | 0 | 0 | 0 | 0,0,0 |
| Freeze .001 | 8529 | 192 | 2 | 497 | 2 | 1,2,1 |
| Freeze .03 | 9648 | 833 | 11 | 2335 | 1 | 0,2,1 |

For a single fixed row under independent draws, two-sided exact binomial 95% intervals for 0,1,2 hits have upper endpoints .000225, .000340, .000441. They do not incorporate model choice or mesh bias. The k=64 and 128 runs and enthalpy test were added after seeing k=8 and 32. Grids use independent seeds, so variation includes both sampling and integration effects. Expansion survival near zero is particularly fragile. There is no precision continuum frequency here.

## Evolution, conservation and heat

For the lag law sign(dD/dx)=sign(xB−2∫B). For freeze, dD/dx=exp(−x/b)B(x)/(3b²). At D>0 an effective separately conserved fluid has w=−1−(dD/d ln a)/(3D). The sign can reverse, and for freeze the drift becomes exponentially small at large x for polynomially growing dx/d ln a. In the two k=32 early-freeze passes |D(.51)−D(0)|<1.5×10⁻⁸. The one late-freeze pass has D(.934)=.291, D(.51)=.748, D(.12)=.626 and D(0)=.790. These are conditional examples. No universal direction of evolution is inferred.

**Conservation obstruction.** An exactly vacuum stress with separately conserved matter requires D constant. An effective residual with density J and positive radiation R supplied by loss of vacuum instead satisfies 3J(1+w)=4R, so dJ/d ln a=−4R≤0. A freeze history rising from zero at x=0 to positive density cannot have that interpretation through its whole history. If started at recombination with a nonzero seed, a positive increase subsequently still demands negative effective enthalpy somewhere. No surviving lag or freeze path passed nonnegative residual enthalpy at all sampled nodes in these runs. The effective pressure is an imposed background closure, not a derived covariant completion. Null energy here refers to the extra residual separately. The total stress can have a different sign.

[LAW-0168](../../LAW-0168/README.md) found a factor ≈3453 excess of its historical white collapse rate over the adopted [XENONnT](https://arxiv.org/abs/2506.05507) limit in the specified normalization and spectral band. Reducing that rate can leave a constant-dominated control but cannot produce the rising residual by positive heating. These stochastic histories assume neither that collapse channel nor [LAW-0239's local Hermitian record generator](../../LAW-0239/quantum.md). No bound on one apparatus transfers automatically to unmeasured classical action marks. If the same events must be local measurements, one must include their energy exchange and the scalar heating limit before claiming viability. Thus some fading histories survive the geometric cuts, **none provides the demonstrated combined heat and geometry mechanism**.

The relevant unit transformation sends H* to H*/s, V to s⁴V, leaving x, D, F and the normalized histories unchanged for co-scaled physical densities. A common origin shift cancels. The shape likelihood therefore supplies zero Fisher information on this scale and shift. A fixed external H(.12) clock supplies conditional Gaussian scale information [H(.12)/4.20]² for log s, and zero information on the origin. H* and the metric establish duration and length throughout. A fundamental metric with identical statistics survives.

Run **bash replay.sh** with the parent Python dependencies. Floats use 5×10⁻⁵ relative and 10⁻¹² absolute tolerance. Draw IDs, decision counts and solver flags are exact. Five Z3 exclusions and one witness check reduced algebra. The witness corresponds, for example, to D=B=q=1, dD/d ln a=1 and pressure −4/3. Kernel identities and series are symbolic. Every integration result is numerical.
