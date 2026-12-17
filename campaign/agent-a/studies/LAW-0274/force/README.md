# Can the torsion data distinguish the fixed force from Newton?

**Only weakly.** The Lee summary gives a profile likelihood ratio of **0.772** for A relative to U or C. The sign reverses under all four of our simplified apparatus reconstructions. Each fails calibration, so none replaces the Lee summary. We could not recover a validated experimental likelihood at this precise wavelength. No significance or discovery follows.

[Design](design.md) · [Lee profile](score.log) · [Raw audit](raw.log) · [HUST and CP](cross.log)

## Primary comparison

Fix the additional attractive Yukawa term to α exp(−r/λ), relative to Newton's potential, with α=1/3 and λ=52.324661432 μm from LAW-0273. This assumes one unscreened mass eigenstate with universal trace coupling and no pole shift. The alternatives have α=0. There is no scan and no parameter estimated for A. Earlier data summaries were known when designing the test.

Use the [inherited table](lee.csv) from LAW-0244, cross-checked at the two relevant knots against LAW-0273. This is a transcription of [Lee, dissertation](https://hdl.handle.net/1773/45542), Table 11.4. I could not reopen the institutional PDF this pass. At 50 and 56 μm, use fitted strengths .179 and .124 with errors .142 and .104. At the fixed range log-interpolate each positive quantity against log range, then use a quadratic profile with fitted mean h and width s. Both points reference the same Newtonian fit, so the unknown additive minimum cancels.

    log[L(α)/L(0)] = α(h−α/2)/s² = −0.25825
    h = .15450, s = .12533, conditional Gaussian 95% interval [−.09114, .40014]

The sign would reverse if h increased by only .097 standard errors. Interpolating the two tabulated minima of 273.30 and 273.49 against log range implies a Newton χ² of 274.896, compared with 275.0 in [Lee et al., p. 4](https://arxiv.org/pdf/2002.11761#page=4). This discrepancy indicates the precision one cannot assume. Linear interpolation gives LR .831. Rounding both strengths and widths by ±.0005 and both knot coordinates by ±.5 μm gives corner log ratios from −.392 to −.135. Deleting each of 45, 50, 56 and 63 μm and predicting it from its neighbors misses by at most .015 quoted standard errors in h and 1.9% in width. This tests smoothness locally. It cannot validate the Gaussian model. The conditional interval differs from the absolute limit and two-parameter contour. These are alternatives for summarizing the same data. There is no nuisance integration or posterior odds calculation.

## Independent response calculation on the same measurements

[Raw amplitudes](runs.csv) and [Fourier mask](torque.py) are unchanged from LAW-0244. The former transcribes Appendix A.1, including the nine gaps below 52 μm. [The new fit](raw.py) compares the measured 120, 18 and 54 harmonics at all 95 settings to N+αY for coaxial patterned annuli. Refit three independent gains by weighted least squares at each strength. All fitted gains are positive. The local width comes from profile curvature at the optimum. In the gap variants, freeze the template derivative D at the fitted Newton response, use the recorded per-run gap errors, and include a separate common offset with a trial .7 μm Gaussian constraint. That last constraint is a stress assumption and may overlap the recorded errors.

For measurement variances S and a run with gap uncertainty g, the covariance is S+diag(g²D²) in the diagonal variant or S+g²DDᵀ in the shared variant. The latter is exactly the profiled quadratic cost for a shared Gaussian gap shift. Check it against 95 explicit shift parameters. The free variant adds an unconstrained second gap derivative per harmonic to probe curvature errors. Check both noiseless injections and repeat with a finer midpoint mesh and larger cutoff.

| Nuisance treatment | Newton χ² | Best strength | Width | log LR |
|---|---:|---:|---:|---:|
| Gains | 282.47 | .233 | .129 | +1.363 |
| Diagonal gaps | 278.93 | .221 | .136 | +1.004 |
| Shared gaps | 278.52 | .213 | .136 | +.858 |
| Shared plus free curvature | 276.67 | .310 | .196 | +.616 |

Each misses Newton χ² by over one and both neighboring strengths by over .25 quoted errors. The published fit uses constrained transverse offsets, common separation, roughness and autocollimator scale with the prediction's own gap slope. The simplified annuli and trial freedoms do not reconstruct those calibrations. To settle the difference we need the signed torque response and nuisance constraints at each setting or the collaboration's fixed-range profile with the Newton point. Never multiply these ratios by the primary one.

## Independent tungsten test

[Tan et al., PRL 124, 051301](https://doi.org/10.1103/PhysRevLett.124.051301), Eq. 3 and Figs. 4–6, combine four residual in-phase measurements at 210, 230, 295 and 1095 μm. Their unit-strength crossing is at 48 μm. [The 2026 review, Fig. 2](https://arxiv.org/pdf/2605.18212#page=9) places both UW and HUST in this range. Its plot provides no signed likelihood. [The CP review, Table 8](https://arxiv.org/pdf/2203.11230#page=24) tabulates tungsten 95% absolute endpoints .70 and .026 at 50 and 100 μm. Tan's own 100 μm example gives .027. Interpolation in log-log, log versus inverse range and linear coordinates gives .564, .522 and .669 respectively at the locked range. All accommodate A. Monotonicity by itself does not settle this.

An exploratory check gives a concrete condition for a preference. Assume fixed Gaussian errors independent of strength. Let y be the four whitened residuals and w the normalized whitened unit signal. Then z=w·y is the fitted strength in standard errors. Tan reports consistency within one error at each gap. Taking that literally gives ‖y‖≤2. Fig. 5 gives a 100 μm fit −.004 with 95% half-width .023, hence z≈−.341, or z≤−.28 allowing printed rounding. If the normalized response changes by at most .4 in Euclidean norm between 100 and 52.325 μm, Cauchy–Schwarz gives z≤.52 at the target.

For an absolute endpoint B=(1.96+|z|)s and u=1/(3s), Z3 verifies that z≤.52 and 0<B≤.70 imply uz−u²/2<0. With only B=.56 either sign is possible. An equal-error response proportional to exp(−gap/λ) moves by .179. This illustration omits the compensating masses and full geometry. The actual displacement, error dependence and exact endpoint remain unverified. No numerical HUST score enters the competition.

## Is this an ordinary QCD axion force?

A pseudoscalar a coupled linearly to the scalar mass density breaks CP. The universal trace vertex predicts |g_N^S|=m_N/(√6 M)=1.5731×10⁻¹⁹ for m_N=.938272 GeV and M=2.435×10¹⁸ GeV. With f²=m_N M this gives |g_N^S| f=2.378×10⁻⁷ MeV, about 2.4×10¹¹ times the CKM estimate in [Eq. 37](https://arxiv.org/pdf/2203.11230#page=17). That estimate is order of magnitude only.

If a remnant angle alone generated the coupling, [PRD 102, 115026, Eq. 7](https://doi.org/10.1103/PhysRevD.102.115026) gives |g_N^S| f≈8.32 MeV |θ|. This requires |θ|≈2.86×10⁻⁸. Even replacing the coefficient by its two-flavor leading-order maximum σπN/4 for positive quark masses, using the central σπN=59.1 MeV in [Eq. 26](https://arxiv.org/pdf/2203.11230#page=14), requires ≥1.61×10⁻⁸. Both exceed the usual single-source neutron EDM scale of 10⁻¹⁰. At that scale the 8.32 MeV formula produces a nucleon strength of only 4.08×10⁻⁶.

The direct trace vertex instead supplies a separate CP-odd interaction. A small vacuum offset can suppress the angle contribution while this vertex survives. Its radiative effects and other EDM operators must be matched before claiming compatibility or exclusion. A monopole–dipole search also requires the spin coupling. This calculation neither derives the vertex from QCD nor bounds all CP violation.

## Replay and emergence

Run `bash replay.sh` using the study requirements. The frozen data hashes, numerical tests, Z3 checks and printed logs replay offline. Time from calibrated rotations and lengths from measured gaps and ℏc are background inputs. No order-based duration or length is recovered here. A fundamental metric with the same records remains allowed.
