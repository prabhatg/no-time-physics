# Can a low-scale exit generate the CMB perturbations?

**Conditional result.** A light spectator can control when the same smooth release occurs in each patch. Fitting the scalar amplitude and tilt gives local f_NL=+0.01458, a primordial vacuum tensor ratio of 4.62×10⁻⁵⁴ and zero cold isocurvature from timing alone. The scalaron is too heavy to be the usual light curvaton. A simple unprotected coupling to the release field fails the naturalness test below. This leaves a mechanism at the level of evolution and matching, with its microscopic trigger unresolved.

[Design](design.md) · [Frozen hash](freeze.sha256) · [Calculation](trigger.py) · [Ball enclosures and Z3](trigger.log) · [Lean](Trigger.lean) · [Axioms](Trigger.log) · [Exit](../exit/gate.py) · [Earlier gravity audit](../../LAW-0246/inflation/README.md)

## Mechanism and calibration

**Analytic under stated assumptions.** Work on the initial flat de Sitter solution of the same quadratic gravity, u=H_J/m=.1, Φ=1+4u²=1.04, H_E=H_J/√Φ, m=5.43157422 meV. Neglect the tiny vacuum offset of the bath and clock stress. Use Jordan proper time, signature −+++ and a minimally coupled canonical spectator s with potential V₀−λ(3+λ)H_J²s²/2 over the relevant field range. H_J in this coefficient denotes the initial constant value. The potential needs stabilization outside this range. The growing solution satisfies ds/dN=λs for N=ln a_J. The second mode falls as exp[−(3+λ)N]. Assume the growing attractor, Bunch-Davies initial modes, negligible mixing and an initially positive s.

At the first crossing s=s_c start the same conversion program in **elapsed local proper time** in every patch, including identical scalar phase-space coordinates and decay rate. Since ds/dN at crossing is fixed, the entire state after crossing is a time translation if the other fields were stationary. This is a one-source separate-universe construction following [Lyth](https://arxiv.org/abs/astro-ph/0510443) and the [δN method](https://arxiv.org/abs/astro-ph/0504045). It permits a finite common exit duration. Superhorizon gradients, residual clock relics and random nucleation delays are excluded by assumption.

The integrated expansion to a final uniform-radiation surface is ln(s_c/s*)/λ plus a common constant. For the linear Gaussian curvature variable z=−δs*/(λs*), the perturbation is

    ζ=−ln(1−λz)/λ=z+(λ/2)z²+(λ²/3)z³+… .

Subtract the homogeneous mean. For the growing mode of index ν=3/2+λ the superhorizon asymptote extrapolated to pivot horizon crossing gives

    A_s = [Cν H_J/(2π λ s*)]²,   Cν = 2^λ Γ(ν)/Γ(3/2),   n_s−1 = −2λ.

The factor follows from the growing small-argument term of the normalized Hankel mode. Both background and perturbation grow with the same exponent. Use [Planck](https://arxiv.org/abs/1807.06209) rounded inputs A_s=2.10×10⁻⁹ and n_s=.965 at .05 Mpc⁻¹. This fits λ=.0175 and s*=109.2 eV. The clock drift per e-fold exceeds its vacuum fluctuation by roughly 2×10⁴. These inputs do not predict the observed scalar amplitude or tilt. Even the canonical single-field estimate A_s=H_E²/(8π²M²ε_E) could fit with ε_E≈2.89×10⁻⁵⁵ if a suitable slow-roll action existed. Low energy alone gives no general impossibility theorem.

**Matching estimate, numerical inputs with Arb arithmetic.** Take the Gaussian example u=.1, Γ/m=.4 and rms width 10 in mt_J in the [exit audit](../exit/vary.log). Trigger at x=−100, ten widths before the center. Treat the negligible earlier Gaussian tail as absent. The audit's N to 140 GeV is 11.9512206 e-folds from that section. Assuming entropy conservation afterwards, the pivot precedes 140 GeV by ln[(T₀/T140)(g_s0/g_s140)^(1/3) H_J/k*]≈27.60 e-folds, hence precedes the trigger by 15.65. This gives s_c≈143.6 eV. The clock kinetic plus absolute quadratic potential energy is below 3.1×10⁻⁵³ of the vacuum density through the trigger. The constant V₀ already belongs to that vacuum. Its fourth-root energy scale is 1.51 TeV. A different common release profile changes the threshold required for this calibration. No new abundance fit is made here.

## Observable consequences and adversaries

**Analytic predictions with certified arithmetic.** With ζ=z+(3/5)f_NL z²+(9/25)g_NL z³+… the tree values are

| Observable | Timing prediction | Comparison |
|---|---:|---|
| Local f_NL | 5λ/6 = +.0145833 | [Planck bispectrum](https://arxiv.org/abs/1905.05697) −.9±5.1, about 350 times the predicted signal in one standard deviation |
| τ_NL and local g_NL | λ²=.00030625 and 25λ²/27=.00028356 | [Planck trispectrum](https://arxiv.org/abs/1905.05697) local g_NL=(−5.8±6.5)×10⁴ |
| r=2H_E²/(π²M²A_s) | 4.62×10⁻⁵⁴ | [Joint CMB limit](https://arxiv.org/abs/2612.16093) .033, a gap of 7.15×10⁵¹ under nearly flat vacuum tensors |
| S_cγ=δ ln(ρ_c/s_entropy) | 0 from the common shift | [Planck X, Eqs. 90–91](https://www.aanda.org/articles/aa/pdf/2020/09/aa33887-18.pdf#page=47) β<.00095 fully correlated and .00107 fully anticorrelated |

The bispectrum equals 5(1−n_s)/12, which is also the usual squeezed consistency value. It does not uniquely identify this mechanism. Intrinsic non-Gaussianity or a different trigger law could change it. Thermal entropy, dark density and any baryons made by the same history agree on the same final temperature slice. At fixed later expansion the relative dilution also cancels between dust and radiation. An independent baryon source may introduce entropy perturbations.

**Numerical adversary.** Replace part of the delay by a spatially varying dust decay rate. From the inherited ±.0005 log-rate rows of [vary.log](../exit/vary.log), the ratio Q=Δ ln R/ΔN≈−.661 for the projected 140 GeV yield. The two larger-step rows give a similar result. If a fraction t of the curvature amplitude comes from this rate response to the same random field, S/ζ=tQ. Then β=(tQ)²/[1+(tQ)²] is about .304 for pure rate modulation and .00435 even for t=.1. Requiring the stricter of the two correlated screens implies |t|<.0467 locally. Both limits reject .1. This uses one thermal model and its finite-difference sensitivities. It does not constrain every modulated reheating model. The .038 Planck screen applies to a different, uncorrelated spectrum.

**Conditional naturalness failure.** Suppose a portal of magnitude g²s²χ²/2 must change the trigger mass squared by at least H_J² by crossing. This requires g≥H_J/s_c≈3.78×10⁻⁶. With a hard 1 TeV cutoff Λ, demand the unprotected estimate g²Λ²/(16π²)≤λ(3+λ)H_J². It requires g≤1.57×10⁻¹⁵. The mass-squared mismatch exceeds 5.8×10¹⁸. This cutoff diagnostic depends on the assumed threshold and lack of protection. A symmetry or much lighter intermediary needs its own calculation including timing jitter and reheating. It would be premature to claim a natural exit.

## Can scalaron vacuum fluctuations spoil the preparation?

**Analytic bound and Arb checks.** In the Einstein frame of the stationary vacuum the canonical fluctuation q has mass m/√Φ, hence mass over H_E equals 10. Its index is iμ with μ=√(u⁻²−9/4). For x=k/(a_E H_E), the free Bunch-Davies equal-time rms per log k is

    Δq = H_E/(2π) √[(π/2) exp(−πμ) x³] |H^(1)_(iμ)(x)|.

This is the positive-frequency solution of the canonical mode equation with conformal-time frequency squared k²+(u⁻²−2)/η². In each J_(±iμ) series, the product of j denominator factors |l±iμ| is at least (1+μ²)^(j/2). Set b=x²/(4√(1+μ²)). Summing magnitudes gives exp(b)/|Γ(1+iμ)|. Using |Γ(1+iμ)|²=πμ/sinh(πμ) and the J representation of H gives

    Δq ≤ L = H_E/(2π) √[x³ coth(πμ/2)/μ] exp(b),
    Δ(q_N) ≤ (1/u+2b)L.

The second line follows by differentiating each term in x^(3/2)J under −x d/dx. The exponent magnitude is at most 1/u+2j. At the stationary point δY=Φ δq/(√(3/2)M), δV=u δY_N with V=dY/d(mt_J). Direct complex-ball values and the independent triangle bounds agree with Δq<2.77×10⁻⁵ eV at crossing and <4.57×10⁻¹⁵ eV after 15 e-folds. At the latter time ΔY and ΔV are each below 1.60×10⁻⁴². The envelopes continue decreasing. The vacuum power is blue on long wavelengths and the modes oscillate and decay. The scalaron cannot play the conventional light, nearly scale-invariant curvaton role here. A stable cold relic also lacks the usual curvaton decay into radiation.

**Transfer caveat.** If both absolute derivatives of ln R with respect to Y,V at the trigger are ≤10, the CMB pivot rms cold entropy sourced by these modes is below 3.2×10⁻⁴¹. The ±10⁻⁵ offset tests at x=−100 in [vary.log](../exit/vary.log) motivate this allowance, with slopes of order 1.5 and .12. They do not certify the infinitesimal derivatives or coupled metric perturbations. The vacuum spectrum is an equal-time two-point function. Real production during transition, renormalized short-scale stress, threshold fluctuations and nonlinear rescattering are open. The older [light-field isocurvature estimate](../../LAW-0246/inflation/README.md) cannot simply be applied to this heavy field.

**Emergence and replay.** Observers measure angular power and higher correlations. This model supplies a metric duration for the release, a physical Hubble length, thermal history and a pivot ruler. Neither duration nor length follows from order counts. A fundamental metric remains allowed. Run `bash replay.sh` or `bash replay.sh --skip-lean`. Lean 4.19 proves the log shift, derivative, polynomial identities, dilution cancellation and mass inequality. Z3 checks the stated algebraic incompatibilities. python-flint repeats the numerical evaluations at 128 and 192 bits. Decimal enclosures certify arithmetic on specified inputs, without certifying the empirical calibration, inherited simulations or the physical matching assumptions.
