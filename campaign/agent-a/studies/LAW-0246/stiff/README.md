# Can quintessential inflation supply the pulse?

**The exit mechanism matters more than the temperature alone.** Free redshifting to equality cannot give the proposed short, nearly pure kinetic pulse. Forced conversion can fit the scalar but needs accurate control of the negative trace. A large blue gravitational-wave band would test a much longer era. No universal tuning probability follows.

[Protocol](plan.md) · [Tensor extension](append.md) · [Second test](decay-plan.md) · [Frozen inputs](protocol.sha256) · [Numerics](pulse.log) · [Decay](decay.log) · [Lean](Stiff.lean) · [Z3](algebra.py)

## 1. Test the necessary stress

Use the **LAW-0245 illustrative history**, unchanged for direct comparison with the review. This test does not substitute that profile for a new Standard Model fit. All numerical fits here use a prescribed flat expanding 3+1 metric, signature −+++, Jordan-frame cosmic time, c=ℏ=1, an independently supplied reduced Planck mass and thermal physics. Time and length remain background inputs. Tensor phase and the cold abundance are prospective records. Neither supplies a calibrated duration or arm length from order alone. A fundamental metric remains viable.

A free minimally coupled homogeneous scalar χ with Lagrangian −(∂χ)²/2 has kinetic density K and P=K. Combine it with ideal radiation R. In units 3M²m², the trace is F=−2K. If neither exchanges energy, K∝a⁻⁶, R∝a⁻⁴. Radiation catches up after L=−ln(Θ)/2 for initial Θ=R/K, assuming constant degrees of freedom. See [heating efficiency, Eq. 2.2](https://arxiv.org/abs/1810.11117).

* **Proved in Lean**. A ≥90% kinetic start reaching equality this way needs exp(2L)≥9, or L≥ln 3 by monotonicity. This is incompatible with exp(2L)<1.003. **Z3** independently excludes that conjunction. Relax dominance and K=401/400, R=1 works after expansion √(401/400), giving K/R=1 then. For L=.001278419 the required Θ=.997446 makes the initial total w≈.6671. Equality still leaves half the density kinetic and a long negative-trace tail. It does not implement the required prompt switch to a thermal bath.
* **Published benchmarks and numerical extrapolation**. In [Quintessential inflation in Palatini gravity, tables 1–2](https://arxiv.org/abs/2010.11201), N*=50 and ξ=.01 give Θ=2×10⁻¹⁶, reheating at 410 GeV and L≈18.07. For ξ=.05, the quoted maximum and reheating temperatures 2.3×10¹¹ and 9.6×10⁴ GeV give L≈14.69 with T∝1/a. They bracket 10 TeV but miss the short duration. These compare backgrounds only. Their inflationary gravity sector and tensor power cannot simply be grafted onto the candidate. At fixed exit density even a suddenly converted pure kinetic phase needs an entry density only exp(6L)≈1.0077 times the exit density. A high-scale kinetic reservoir cannot redshift that quickly. No established model matching both requirements was identified in this check. Late creation or engineered rapid decay remains possible.

### Numerical attack on uniqueness

Let ℓ count e-folds backwards from conversion at 10 TeV. With radiation fraction 1−b immediately before conversion, take K=b r_R exp(6ℓ), R=(1−b)r_R exp(4ℓ). The parent negative-trace integral is 4b r_R expm1(5L/2)/5. Integrate

    Y_ℓ = −V/h,   V_ℓ = 3V+(Y+2K)/h,
    (1+Y)h² + Vh = K+R+Y²/4

using h=H/m>0, Y=Φ−1 and V=dY/d(mt). Fit L at V=0 and read Y there. Reverse to verify the shared zero-angle 140 GeV cold target, assuming later adiabatic transfer. Total density, scale factor, h, Y and V are continuous at conversion. Entropy is produced. For fixed ideal degrees of freedom the ratio of radiation entropies across the surface is (1−b)⁻³ᐟ⁴ for b<1. No release mechanism is supplied in this first test.

| m (meV) | b | L | integral | Y at rest | cold ratio L×.999 | L×1.001 |
|---:|---:|---:|---:|---:|---:|---:|
|5.43157422|1|.00127842|1.68864|.00198131|10.10|11.11|
|5.43157422|.5|.00255520|1.69026|.00198295|10.14|11.15|
|5.43157422|.1|.01271107|1.70322|.00199603|10.45|11.47|
|20|1|.00050071|.048732|.00064952|.331|6.44|
|20|.5|.00100116|.048750|.00064977|.332|6.45|
|20|.1|.00499554|.048894|.00065177|.343|6.50|

All six unperturbed ratios recover unity within .001. All twelve perturbations miss by more than 1% at fixed displacement and exit density, changing starting energy. No b=0 rest solution exists on this branch by the parent barrier. There is no unique width. Accuracy of the impulse and displacement matters. The endpoint velocities with b=0, refined b=.5 runs and raw scores are in [pulse.log](pulse.log).

### Finite conversion, separately frozen follow-up

[Decay model](decay.py). With forward e-fold n from rest, transfer Q=γHK to a radiation fluid, γ>0. The solutions for zero initial radiation are

    K=K₀ exp[−(6+γ)n],
    R=K₀ exp(−4n) γ/(γ+2) [1−exp(−(γ+2)n)].

Total dilution is −6K−4R (Z3). Radiation comoving energy and equilibrium entropy increase monotonically for fixed degrees of freedom. Normalize K₀ to the same final density. Take γL=24 and convert the tiny remaining fraction at the surface. A first implementation stopped before scoring because it omitted the energy ledger when unpacking the state. The corrected run checks integrated work to 10⁻¹⁰ of final density.

**Numerical**. The light solution has γ=758.388, L=.0316461, Y=.00205842 and residual kinetic fraction 3.55×10⁻¹¹. Central score 1.000. Perturb L alone by ∓.1% and obtain 1.02093 and .97948. Perturb γ alone by ∓.1% and obtain 11.7407 and 10.6938. Both timing perturbations still fail the 1% target. Much of the sensitivity moved to the decay rate. This phenomenological coupling conserves total stress but gives no microscopic reason for the rate, entropy production history, onset, displacement or perturbation statistics. A realistic plasma has positive trace even during transfer. The ideal radiation approximation here can materially bias the fit. No claim of inevitable per-mille tuning in all microscopic models is justified.

## 2. Gravitational waves as a discriminator

**Conditional analytical prediction**. In GR a mode entering during a long constant-w era gains Ω relative to the total as a^(3w−1) once subhorizon. Since aH∝a^−((1+3w)/2), the extra slope is 2(3w−1)/(1+3w), hence +1 for w=1, on top of primordial tilt ([Eq. 63](https://arxiv.org/abs/2010.11201)). The logarithmic horizon span is 2L, only .002557 here. No mode both starts far outside and finishes far inside during this brief episode.

**Pulse-specific test**. For the metric R² branch the canonical tensor with zero anisotropic stress is u=z h_T, z=a√Φ. The conformal-time equation is u″+(k²−z″/z)u=0. Use conformal time in inverse-mass units. Substituting Ḣ/m²=Y/2−2h² and the scalar equation gives

    z′/z=a(h+V/(2Φ)),      z″/(a²z)=Y²/(2Φ)−K/Φ−V²/(4Φ²).

Lean proves the cleared algebra given these dynamics. To isolate the pulse, extend z linearly before and after, matching z,z′. These exterior conditions prescribe growing waves and an energy readout. They do not solve the exterior scalar and plasma history. Start with (ku,u′)=z′ᵢ(sin(k zᵢ/z′ᵢ),cos(k zᵢ/z′ᵢ)). Measure (k²u²+u′²)/z′𝒻² at exit. It remains constant in the final linear extension. The GR control uses z=a, z″/z=−(aH)² in the stiff segment.

**Numerical**. The light pulse gives Δln(z′/z)=.00255521 from entry to exit in absolute value. At k/(z′/z)exit=.01,1,2,10 the transfer is 1.00000017, 1.0013914, 1.0030409, 1.0024435. There is small ringing. The GR response agrees within .01% on all seven sampled modes. The zero-duration response is unity and L=2 gives 12.576 at k/(aH)exit=10. DOP853 refinement from 10⁻¹¹ to 10⁻¹³ relative tolerance changes sampled transfers by less than 10⁻⁷ fractionally. This tests propagation, with no independent source of gravitational waves in the conversion.

### Observational scales and budgets

**Numerical forecasts with external inputs**. For a radiation benchmark use T=10 TeV, gρ=gₛ=106.75, T₀=.2348 meV, gₛ₀=3.91 and M=2.435×10¹⁸ GeV. Entropy conservation gives f=(a_R/a₀)H_R/(2π)=.265 mHz in cycles per second. Take an illustrative constant Pₜ=.036×2.1×10⁻⁹ using [BK18's 95% ceiling](https://arxiv.org/abs/2110.00483). This extrapolation is an external envelope. No compatible inflation model generating that normalization is inferred. Oscillation averaging in radiation gives A=h₀²ΩGW≈4.18×10⁻⁵(gρ/3.38)(3.91/gₛ)^(4/3)Pₜ/24=5.06×10⁻¹⁷, neglecting free-streaming damping.

* [LISA forecast, Fig. 3 and Eq. 98](https://arxiv.org/abs/1908.00546). Ideal four-year SNR 5 for a flat h₀²Ω of 2.1×10⁻¹³ requires about 4,150 times A. Even the full benchmark plateau is too small. A short ripple needs a separate matched analysis including foregrounds.
* [NANOGrav 15 yr](https://arxiv.org/abs/2306.16213). The f^−²ᐟ³ strain fit gives (2.4⁺⁰·⁷₋₀·₆)×10⁻¹⁵ at one cycle per year, or h₀²Ω≈3.62×10⁻⁹ using 2π²f²h_c²/(3H₁₀₀²). This reference amplitude is 7.16×10⁷ times A and the turnover frequency lies 8,361 times higher. This is a measured background comparison, not a limit on a separate cosmological component. Changes in thermal degrees of freedom affect the low-frequency plateau.
* **BBN and CMB**. For adiabatic radiation [the conversion](https://arxiv.org/abs/2004.11396) is ∫ h₀²ΩGW dln f ≲5.6×10⁻⁶ ΔN_eff over modes well inside the horizon at the relevant epoch. Assign all extra radiation to freely propagating tensors, assume standard later entropy, use a flat prior on nonnegative excess and Gaussianize each published summary separately. [Yeh et al. BBN+CMB](https://arxiv.org/abs/2207.13133) give Nν=2.898±.141 (baseline 3, treating its excess as ΔN_eff to percent precision). [P-ACT-LB](https://arxiv.org/abs/2503.14454) gives 2.86±.13 (baseline 3.044). Our truncated 95% excesses .217 and .162 give integral budgets 1.22×10⁻⁶ and 9.05×10⁻⁷. These are approximate conditional conversions, not reported likelihood limits. The datasets overlap. The published untruncated joint BBN+CMB two-sigma upper Nν=3.180 would give ≈1.01×10⁻⁶.
* If the assumed long branch alone is A f/f_R up to exp(2L) f_R, its integral A[exp(2L)−1] gives L≲11.95 and 11.80 respectively, ignoring edges, other modes and backreaction. Inserting the brief L gives only 1.30×10⁻¹⁹ in that nominal interval. The formula is inaccurate as a shape there. Even 60 flat log intervals at A amount to 3.04×10⁻¹⁵, around 3×10⁸ below the ACT-based budget. [Eröncel et al.](https://doi.org/10.1103/k7ty-gwjg) find an additional order-ten e-fold restriction from scalar fluctuations for their assumptions. That is a separate effect.

## 3. Verification and scope

Run `bash replay.sh` with the parent requirements and MATHLIB_ROOT or `bash replay.sh --skip-lean` for numerical and solver checks. [Proof log](Stiff.log) covers trace, long, pump and budget (conditional rearrangement only). [Solver log](algebra.log) covers three exact algebraic exclusions and one equality example. Neither certifies evolution or data. Numeric replay tolerances are in [numeric.py](numeric.py). The plasma inputs and helper functions listed in protocol.sha256 come unchanged from LAW-0245. Only their imported functions are needed. This is an independent physical challenge using a shared evaluator. The decisive remaining test is a causal microscopic conversion model fixing the rate and initial displacement before fitting the cold abundance, with positive thermal trace, scalar perturbations and entropy transfer evolved together.
