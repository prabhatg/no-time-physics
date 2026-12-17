# One visible anomaly and two sources of curvature

[Protocol](plan.md) · [Added tests](extra.md) · [Algebra](Axion.lean) · [Calculations](emission.py) · [Results](emission.log)

**The tight stellar comparison is in the decay constant.** A cold duplicate with no extra emission changes the mass used in propagation. It leaves the visible color anomaly per canonical field unchanged. Take the KSVZ benchmark of one visible color anomaly, no tree light-quark derivative couplings and zero visible electromagnetic anomaly. The duplicate has no visible photon coupling. Hold f=√(M mₚ)=1.51152×10⁹ GeV. With χ^(1/4)=75.5±.5 MeV the usual one-sector mass is about 3.77 meV at this coupling. The physical pole in this study is 5.33 meV with range 37.0 μm. Neither mass is competitive with keV or MeV plasma energies. The stellar translation presumes visible production and escape as in the comparison models. Perturbations of the background, a populated duplicate, other couplings or a change of phase at high density can invalidate it.

## What can be tested

- [Lella et al., Eq. 11](https://arxiv.org/pdf/2306.01048) give a supernova 1987A cooling limit in the 8–19 meV range across progenitors for an ordinary KSVZ axion. Compare a factor 2.1–5.0 in coupling. The stricter [finite-density calculation, Eqs. 1.1, 3.23 and 4.7](https://doi.org/10.1007/JHEP02(2025)138) gives f at least (1.0 +.5/−.2)×10⁹ GeV. Our margin over the central requirement is 51%, falling to **0.77%** at the stronger end. Density-dependent couplings, incomplete production diagrams and the cooling criterion matter. A factor 2.28 increase in emissivity at fixed f relative to that central estimate would consume the central margin, assuming emissivity proportional to 1/f². This is a sensitivity calculation. These published estimates share events, so no combined confidence level is assigned.
- [Isolated neutron stars](https://arxiv.org/abs/2111.09892) give 16 meV at 95% in their model, a coupling gap of 4.24. The finite-density study above reports a much weaker central 60 meV comparison using only its controlled density range. Different inputs and confidence conventions prevent a single sharp threshold. Neither is a fit to a star containing the new field.
- [Visible matching](https://arxiv.org/pdf/1511.02867) gives gᵧ=α(E/N−1.92±.04)/(2πf) in the −gᵧ a F F̃/4 convention. At E/N=0 the magnitude is 1.444–1.507×10⁻¹² GeV⁻¹, compared with the [CAST](https://arxiv.org/abs/2406.16840) 95% limit 5.8×10⁻¹¹ GeV⁻¹ below 20 meV. Test 5.26–5.41 meV with a solar helioscope aiming at about **39 times** better coupling sensitivity. At E/N=8/3 the magnitude drops to .542–.605×10⁻¹², a central gap of about 101. The arbitrary anomaly ratio used in the Z3 cancellation test represents an effective parameter. A quantized charge spectrum requires a UV model.
- Visible pseudoscalar nucleon couplings Cᵢ mᵢ/f with Cₚ=−.47±.03, Cₙ=−.02±.03 give central −2.92×10⁻¹⁰ and −1.24×10⁻¹¹. The finite-density paper's *vacuum* alternative is −.423±.054 and +.020±.054 for the coefficients. With gₛ=mₚ/(√6 M) the latter box widens the predicted neutron monopole–dipole product |gₛgₙ|λ² up to 1.018×10⁻³⁸ m². The [PSI ultracold-neutron test](https://arxiv.org/abs/2303.18081) gives 8.3×10⁻²⁸ m² at 95%, leaving at least 8.15×10¹⁰ in product sensitivity. The neutron coupling can vanish.
- **Propagation check.** Following the [progenitor conversion proposal](https://arxiv.org/abs/2405.19393), take a transparent edge with transverse field B decreasing exponentially on length L. In weak mixing and negligible plasma mass the conversion amplitude is the integral of gᵧ B exp(−r/L+iqr)/2, q=m²/(2E). Hence P=(gᵧ B L/2)²/[1+(qL)²]. The two-copy to one-copy photon ratio for equal incident axion flux is (1+x²)/(1+4x²) with x=q₁L. It tends to **1/4** at large x and one at small x. At 100 MeV the two-copy phase slips by one radian over about 1,390 km (1/q). A factor two field uncertainty hides the high-x ratio. A measured field profile and an independent axion flux or calibrated production model are prerequisites. This is an ideal geometry, with no detected signal.

## Dense CP angle

At fixed inflaton phase ϕ=0, in a region much larger than the local range, linear response in the dilute nucleon approximation gives

    (2χ − n D_N) θ = −ε (ρ−3P),    D_N=σ_N z/(1+z)².

The second term follows by expanding a nucleon mass mₚ−D_N θ²/2 once. Use σ_N=.05 GeV, z=.48 and ε=f/(√6 M). At n=.16 fm⁻³ and ρ=n mₚ the pressureless shift is about −4.5×10⁻⁹ without this correction, and in [−5.88,−5.48]×10⁻⁹ with it. P=.1ρ reduces the latter by 30%. A conformal fluid gives zero in this source approximation. The pole in the extrapolated response near .77 fm⁻³ signals failure of linear reasoning. See [dense matter limitations](https://arxiv.org/abs/2410.21590). The other phase may itself move. This fixed-phase value is a conditional diagnostic.

The [vacuum neutron EDM bound](https://www.psi.ch/en/nedm) does not measure a bulk stellar angle. Even an isolated ball of nuclear density and radius R has central Yukawa response relative to infinite matter 1−(1+w)exp(−w) ≤ w²/2 for w=R/λ and uniform restoring curvature, by integrating r exp(−r/λ). At 6 fm this ratio is below 1.36×10⁻²⁰. The continuum ball illustrates finite size. A neutron self-energy requires QCD matching. An independent residual offset between the two vacuum anomalies still threatens strong CP.

## Pion production resolved by energy

Take a zero incoming axion population, a Maxwell–Boltzmann pion bath and the [leading chiral amplitudes, Eqs. 5–6](https://arxiv.org/pdf/2101.10330). Use mπ=.138 and fπ=.092 GeV, C=(1−z)/[3(1+z)]. Define x=√s/T, r=mπ²/s, b=√(1−4r), and A=9 C²/[1024 π⁵ (f fπ)²]. The three channels have squared amplitude sum proportional to (s−mπ²)²[3/2+b² cos²α/2] at center-of-mass scattering angle α. Average over α and include final to initial momentum ratio (1−r)/b. In the invariant collision integral T∫ds s^(3/2)b²σ K₁(x)/(32π⁴) this gives

    dR/dx = A T⁸ x⁶ b (1−r)³(3/2+b²/6) K₁(x),
    dQ/dx = (dR/dx) T x (1−r) K₂(x)/(2 K₁(x)).

R counts production per physical volume per time. Q measures energy injection. The extra factor follows from the axion share (1−r)/2 of pair energy averaged over boosts. The thermal integral of total pair energy follows by differentiating T K₁(√s/T) with respect to −1/T. Use the inherited EOS, H²=ρ/(3M²) and dN=−d ln(T gₛₜₐᵣ^(1/3)) with entropy degrees of freedom gₛₜₐᵣ. Integrate Q/(H T⁴) (10.75/gₛₜₐᵣ)^(4/3) ×120/(7π²) over expansion down to 5 MeV. Use free redshifting after emission, instantaneous neutrino decoupling and relativistic axions.

| Start | Max sampled R/(H T³/π²) | Mean emission energy at start | ΔN_eff | Using 2.701 T per particle |
|---|---:|---:|---:|---:|
| 60 MeV | 2.08×10⁻⁵ | 4.49 T | 3.28×10⁻⁶ | 1.88×10⁻⁶ |
| 150 MeV stress | 5.34×10⁻⁴ | 4.08 T | 7.62×10⁻⁵ | 4.92×10⁻⁵ |

Numerical Gauss–Legendre integration uses x=2mπ/T+50u² on [0,1] and Simpson in log T. Orders 64/128 with 256/512 temperature intervals agree to .1% relative, including correlated EOS shifts. The cutoff tail is exponentially suppressed. The 150 MeV extrapolation exceeds the [chiral convergence regime](https://arxiv.org/abs/2312.15240). A real prediction should use [scattering data and momentum-dependent transport](https://arxiv.org/abs/2211.03799).

**Conditional upper test.** At the same LO, net gain per mode cannot exceed spontaneous production by detailed balance for any nonnegative occupancy. Bose statistics for the three pions multiply the classical source by at most [1−exp(−mπ/Tmax)]⁻³. Bound b and 1−r by one, extend x to zero and integrate x⁶ K₁ and x⁷ K₂ to obtain 384 and 3072. Assume monotone entropy degrees in [10.75,60] and energy degrees ≥10.75. Then ∫T³ dN ≤ Tmax³[1+ln(60/10.75)]/3. Arb gives positive ΔN_eff gain ceilings 5.47×10⁻⁵ and .00286 for the two windows. The corresponding rate ceilings in the table's normalization are .000086 and .00448. **Pion scattering alone does not establish a thermal relic here.** An early thermal .0268 contribution requires separate production and decoupling. Adding these zero-occupancy numbers to such a relic would omit absorption. High-temperature scattering, resonance physics, inverse reactions, paired-sector heat flow and reheating remain open.

## Can a spin experiment fix the pion emissivity?

[Additional protocol](transfer.md). Apply the [earlier matched spatial and time kernels](../../LAW-0258/cp/README.md) to proton and neutron probes of the same scalar gradient. Assume their signed splittings and the extra acceleration are separately isolated. In the two-flavor isospin limit the quark axial shifts after the mass rotation are u−1/(1+z), v−z/(1+z). Taking the proton minus neutron matrix element cancels the isoscalar contribution and leaves g_A times the difference. The [pion vertex, Eq. 4](https://arxiv.org/pdf/2101.10330) uses that same difference with coefficient −1/3. Thus

    R = c_light (Ωₚ−Ωₙ)/g_extra = (Cₚ−Cₙ)/ε,
    C/f = −β R/(3 g_A M).

The leading freeze-in kernel scales as R² at fixed β, g_A and plasma inputs. Varying f or the number of cold sectors cannot undo this inference if the same field gradient causes both laboratory responses. The rounded KSVZ coefficients give R=−1.776×10⁹ and C/f=7.814×10⁻¹¹ GeV⁻¹ for g_A=1.27. Squared, this predicts 1.017 times the direct LO pion calculation. The discrepancy illustrates the sensitivity to using rounded coefficients from distinct matching orders. A 10% energy test would require about 5% ratio precision even with perfect theory. The algebra is a conditional transfer law. R itself has no measurement here.

Spin cancellation is delicate. Solving the rounded axial system for UV derivative coefficients u,v gives u−v=45/127, close to the pion cancellation value 13/37 in C→C−(u−v)/3. Shifting one input by under .01 restores exact cancellation. No positive production floor follows from this mismatch. Other [supernova channels](https://arxiv.org/abs/2410.19902) survive even without derivative couplings.

Run bash axion/replay.sh from the study, optionally with --skip-lean. Fourteen Lean implications, five Z3 exclusions and five witnesses check finite statements. Arb evaluates algebraic bounds at 144 and 224 bits. Collision integrals and source translations are separate analytical and numerical steps. These comparisons are conditional on the matching specified above. No data likelihood was re-evaluated. Durations and lengths use background expansion, propagation, and apparatus calibration. A metric twin remains possible.
