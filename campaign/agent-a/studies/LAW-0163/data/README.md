# Clock and free-fall audit

**VERIFIED data.** [Lange et al., pp. 1, 4 and Table II](https://arxiv.org/pdf/2010.06620) use μ = mₚ/mₑ. Let A, U, X be present logarithmic rates of α, μ and the mean light quark mass relative to ΛQCD in units of 10⁻¹⁸ per year. For a steady local drift the published summaries are A=1.0±1.1 and U=−8±36. Both include zero within two quoted standard uncertainties. The underlying ratios have measured slopes Y = −6.8±7.5 for Yb⁺ E3/E2 and C = −31±34 for E3/Cs. The μ estimate uses the optical α determination **and** an external hyperfine constraint κq(Cs) X = 14±9. It is inappropriate to score the reported μ as an independent additional clock when modeling X.

**CONDITIONAL clock transfer.** Use the published Y sensitivity and the [optical/Cs formula, Eq. (3)](https://arxiv.org/pdf/1407.4408) with K(Cs)=0.83, κq(Cs)=0.002 and [K(E3)=−5.95, Table 1](https://doi.org/10.3389/fphy.2023.1104848). Nuclear and atomic sensitivities are inputs. The ratios eliminate a common dimensional frequency scale. They retain the laboratory sampling interval and phase standards.

$$ Y=-6.95A,\qquad C=-8.78A+U-0.002X . $$

**VERIFIED arithmetic.** Calibrate A once from Y, obtaining 136/139. With the external hyperfine estimate the central U becomes −29223/3475, consistent with −8 after rounding. Use only Y to fit velocity given the response, then check C. The marginal two-error interval for A from raw Y is [−164/139,436/139]. C must fall in [−99,37]. The external quark term also admits [−4,32] as a consistency check. The interval intersection below avoids an assumption of independent Gaussian clock errors. It is a deterministic envelope, with no assigned joint coverage. Since A=0 is admitted, division of the observed U by observed A does not give a finite constraint on the drift ratio. A very rapid oscillator requires a different time-series likelihood.

**VERIFIED free-fall inputs.** [Touboul et al., Eqs. (3), (5) and systematic discussion](https://arxiv.org/pdf/2209.15487) report η(Ti,Pt) = [−1.5±2.3(stat)±1.5(syst)] × 10⁻¹⁵. They quote a systematic upper bound. We allow two statistical errors plus this full bound, giving [−7.6,4.6] × 10⁻¹⁵, oriented Ti minus Pt. Treating the bound as a second Gaussian would be an extra assumption.

## Scalar coupling model

**CONDITIONAL.** Take canonical scalar φ, fixed Einstein-frame G and dimensionless χ = √(4πG)φ = φ/(√2 M̄ₚₗ). Denote χ derivatives of ln(ΛQCD, m̂, δm, mₑ, α) by (d_g,d_h,d_δ,d_l,d_e). Here m̂ is the average and δm the difference of the two light quark masses. For a scalar with a range much larger than Earth's radius and the satellite orbit, use [Damour and Donoghue, Eqs. (2)–(4), (63)–(76)](https://arxiv.org/pdf/1007.2792) to model an unscreened fifth force. For body i,

$$
b_i=d_g+(d_h-d_g)Q^i_{\hat m}+(d_\delta-d_g)Q^i_{\delta m}+(d_l-d_g)Q^i_{m_e}+d_eQ^i_e,\qquad
\eta=\frac{b_E(b_{Ti}-b_{Pt})}{1+b_E(b_{Ti}+b_{Pt})/2}.
$$

The denominator retains the average scalar acceleration in this two-body model. For multiple canonically orthogonal scalars replace products by dot products in this same normalization. Free fall bounds one projection of a coupling product. It cannot bound every component. Finite range requires a source form factor and a Yukawa acceleration factor. Screening or environmental variation would also change the transfer.

**CONDITIONAL composition.** The [code](audit.py) uses the four full charge formulas with Fₐ=1 and mass-weighted test mixtures Ti-48/Al-27/V-51 = 90/6/4 and Pt-195/Rh-103 = 90/10, taking one representative nuclide per element. The [MICROSCOPE dilaton study, p. 3](https://arxiv.org/pdf/1712.00483) motivates Fe and silica end members. Our illustrative Earth is one third Fe-56 and two thirds Si-28 O-16₂ by mass. We vary it to pure endpoints as a sensitivity check. This simplified composition, approximate nuclear sensitivities and the absence of isotope averaging limit physical accuracy. Rational interval precision measures arithmetic error only. In particular, the reduced charges of that paper's Table I differ from the full formulas used here.

**VERIFIED conditional arithmetic.** In the order (m̂, δm, mₑ, α), the model gives ΔQ = Q(Ti alloy)−Q(Pt alloy) ≈ (−0.002689,−0.000190,0.0000307,−0.001944) and Q(Earth) ≈ (0.08076,0.0000405,0.000268,0.001932). The first nonzero force signal is quadratic in the response. In a fixed response direction bᵢ=Bᵢ d_e put N=B_E(B_Ti−B_Pt), D=B_E(B_Ti+B_Pt)/2. With positive denominator, D≥0 and L the magnitude of the allowed endpoint having the sign of N, the exact limit in this model is

$$
|d_e|\le\sqrt{L/(|N|-LD)}
$$

when |N|>LD. The replay encloses every inverse cube root and positive square root between rational bounds by integer powers. Decimal coefficients are exact inputs to an approximate nuclear model.

## Rival predictions after a single calibration

**CONDITIONAL response.** For both closures fix d_h=d_δ=d_l=0 and vary r=d_g/d_e. The proton response uses the free nucleon terms, with isoscalar sensitivity 0.048, splitting sensitivity −0.0017 and EM self-energy 0.63 MeV divided by the adopted 938 MeV mass. Ignore additional heavy flavor responses and running of these sensitivities. With d_e nonzero the exact slopes in this approximation are

$$
U/A=(1-0.048+0.0017)r+9/13400,\qquad X/A=-r.
$$

The electromagnetic-only closure means the low-energy strong and fermion mass parameters have zero derivatives. The second closure with r=36 is a conventional large-amplification comparator. The numbers r and d_e are supplied independently of the one velocity calibration. Neither is derived from the string geometry. The two predictions differ even though the same optical slope calibrates each.

| CONDITIONAL quantity | Electromagnetic only | Strong response |
|---|---:|---:|
| r, d_e | 0, 10⁻⁵ | 36, 10⁻⁸ |
| U/A | 9/13400 | 11501847/335000 |
| U at raw Y central | +0.000657 | +33.59 |
| X at raw Y central | 0 | −35.22 |
| C at raw Y central | −8.59 | +25.07 |
| χ̇ plug-in per year | 9.78 × 10⁻¹⁴ | 9.78 × 10⁻¹¹ |
| χ̇ envelope per year | [−1.18,3.14] × 10⁻¹³ | [−1.18,1.45] × 10⁻¹⁰ |
| η | −3.76 × 10⁻¹⁶ | +3.33 × 10⁻¹⁶ |
| free-fall cap on abs(d_e) | 4.50 × 10⁻⁵ | 3.72 × 10⁻⁸ |

**VERIFIED within these assumptions.** Both plug-in cases pass the requested clock and free-fall envelopes. Varying the Earth between silica and iron moves the first cap through roughly (3.90–4.93) × 10⁻⁵ and the second through (3.71–3.73) × 10⁻⁸. The unit-coupling controls fail within the ideal force model. For any specified r and positive d_e, the allowed χ̇ is 10⁻¹⁸/yr divided by d_e times the intersection of the optical A interval with the two intervals imposed by C and κq X. Reverse endpoints for negative d_e. If a response vanishes, its null-compatible channel imposes no velocity restriction.

**CONDITIONAL additional consistency check.** For an independently assumed round H=7×10⁻¹¹ per year, the instantaneous kinetic energy fraction χ̇²/(3H²) of the two central calibrations is approximately 6.51×10⁻⁷ and 0.651. The latter would use much of the critical density and is a poor candidate for a freely rolling subdominant field at that velocity. No cosmological likelihood has been applied. For a free canonical field the kinetic energy scales as a⁻⁶, so running the local fit backward over cosmic times without source or initial-state tests is unwarranted. If masses are χ dependent, the matter contribution to the homogeneous scalar equation also depends on χ. A small or vanishing vacuum mass does not ensure an eternally free clock.

**REFUTED** The inference that the data require a positive lower bound on every modulus mass. A decoupled massless scalar admits nonzero monotone momentum and produces zero in all three tests. Even imposing the optical central value, the first conditional example is compatible with a locally rolling light field. One can also choose d_h=d_δ=d_g, d_l=d_g+(9/13400)d_e and d_g=−[Qᵉ_E+(9/13400)Qᵐᵉ_E]d_e. This adjusted response kills the Earth charge, X and U while retaining a nonzero optical signal and nonzero test-body charge difference. The cancellation exploits extra assumptions and depends on source composition. It would generally fail for another source. Radiative naturalness and a compactification realizing any particular response remain unresolved.

**CONDITIONAL discriminator.** Once A is significantly nonzero, the closures predict opposite signs of C/A and opposite signed Ti−Pt contrasts. The null control remains allowed. No outcome here distinguishes a fundamental time coordinate from an internal clock generating the same frequency and acceleration ratios.

**VERIFIED replay.** Run `bash replay.sh` from this directory with the parent Python and Z3 versions. [Design](design.md) was locally hashed before arithmetic, after the data were known. [Log](audit.log) includes five Z3 checks on the scalar projection and its degeneracies. The last section's tuned source and kinetic fractions are post-score robustness tests. No fitted nuisance parameters, instrument simulation or timestamp reconstruction enter the calculation.
