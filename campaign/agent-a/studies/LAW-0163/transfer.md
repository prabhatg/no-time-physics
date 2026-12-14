# From a drift in field space to spectra, free fall and cosmology

**VERIFIED provenance.** [LAW-0157](https://github.com/prabhatg/no-time-physics/blob/55f7d3262c4a0775cb4f5bbe6a92e706cbd78c0a/campaign/agent-a/studies/LAW-0157/flavor.md) computed holomorphic couplings on a bicubic. [LAW-0158](https://github.com/prabhatg/no-time-physics/blob/6020e5c4a122720a799f16750d3e3af18dc14afc/campaign/agent-a/studies/LAW-0158/physics/review.md) gave an illustrative two-triplet step, explicitly leaving normalization and thresholds open. The five extensions of LAW-0162 are on a tetraquadric. They have no derived Standard Model sector. There is no common microscopic function of the 236 first-order coordinates giving these laboratory readings.

## What is computable without a physical normalization?

**VERIFIED.** [flavor.py](flavor.py) imports the archived character algebra of LAW-0157. Keep a=b=c₄=1, c₁=0 by source, row and shear choices. Fix w₁₁, eliminate w₀ by the weak equation. Columns of the light family quotient at the benchmark are continued as fixed monomial representatives on the open basis patch. In the two weak sectors take the normalized covector q with relation matrix R. Solve R δq=−δR q with the original normalizing component held fixed, checking *all* rows. Retune the hypersurface by differentiating its pairing with q. The two weak characters give the same δw₀. All 36 input entries are recovered exactly. [jets.csv](jets.csv) records all 720 derivatives in Q[ζ₃], as a+bζ₃, plus d log det Y, δw₀ and δΔ. The ten w₁ through w₁₀ motions on the weak divisor have zero derivative in this frame. The other ten directions c₂,c₃,c₅,c₆,d₁,…,d₆ give a stacked derivative of rank ten. The d₁ column changes Δ by −1, leaving nineteen tangents preserving both loci. [Log](flavor.log). These are frame-dependent holomorphic data.

**VERIFIED non-identifiability.** For matter frames Cᵢ with Cᵢ† Zᵢ Cᵢ=1 in a supersymmetric effective description, a mass matrix has the schematic form
$$
\mathcal M_f=v_f e^{K/2} C_L^t Y_f C_R C_H .
$$
For a simple nonzero singular value m, the logarithmic differential is Re(u†d𝓜 v)/m with u,v its normalized singular vectors. The physical derivative needs dZ, the Higgs VEV response, running and mixing, as well as dY. For any real parameter ξ let the electron singlet metric be multiplied by exp(2λξ) in a fixed holomorphic frame while holding the other inputs fixed. At ξ=0 the entire reference spectrum and all holomorphic matrices agree, but d ln mₑ shifts by −λdξ. Even the same optical calibration leaves this ambiguity. This is an effective-theory counterexample, not two constructed string vacua. See also [physical Yukawa calculations](https://arxiv.org/abs/2401.15078).

## Direction-by-direction transfer

**CONDITIONAL.** Let ξ be any real branch motion, canonically specified by G(∂ξ,∂ξ)=2. Use inverse fine-structure constants Iᵢ, canonical hypercharge, U=4π Re fᵤ, and
$$
\tau=\frac{1}{2\pi}\log\frac{M_X^2}{6M_*^2},\qquad
I_i=U+(2/5,0,1)_i\tau+\Delta_i .
$$
Δᵢ here denotes all other gauge thresholds and running, distinct from the proton shear Δ. I₃ is evaluated at a fixed scale above the top and below the heavy states with three heavy quarks decoupled subsequently. Absorb electromagnetic matching to the experimental limit into Δ₁,₂. At one loop write primes for ∂ξ and define
$$
a=-\alpha[(8U'+2\tau')/3+5\Delta_1'/3+\Delta_2'],\quad
g=-\frac{2\pi}{9}(U'+\tau'+\Delta_3')+
\frac{2}{27}\sum_{c,b,t}(\ln m_j)' .
$$
Here a is the electromagnetic slope and g is the three-flavor Λ slope. The strong formula follows by continuity of the one-loop inverse coupling across each heavy quark, with beta coefficient 11−2n_f/3. This step model neglects higher orders and further moving thresholds unless explicitly included. See [QCD review](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf) and [unification and varying thresholds](https://arxiv.org/abs/hep-ph/0305026).

**CONDITIONAL nuclear response.** Let h,δ,l denote the logarithmic slopes of the mean light quark mass, the quark mass difference and mₑ respectively, unrelated to the Higgs determinant in this subsection. Use [the charge approximation](data/README.md), cₚ=0.63/938=9/13400. Then the requested three responses per unit ξ and the signed correlation are
$$
(d\ln\alpha,d\ln\mu,d\ln X_q)/d\xi =
(a,\; g-l+0.048(h-g)-0.0017(\delta-g)+c_p a,\;h-g),
\qquad R_\mu=\frac{(\ln\mu)'}a .
$$
For multiple simultaneous motions first contract each differential with the velocity, then take the ratio only when its denominator is nonzero. Treating the light masses as fixed is an assumption even for a nominally pure electromagnetic perturbation. Radiative mass shifts can spoil it.

| CONDITIONAL motion basis | Computable response under declared closure |
|---|---|
| Re S at tree level, fixed other masses, scales and thresholds | With χ=ln(Re S)/2, U′=8π Re S, a=−8αU′/3, g=−2πU′/9 |
| Im S and four Kähler axions | Zero in the perturbative, CP-even, shift-symmetric truncation, with the strong θ dependence neglected or at a stationary point |
| Each real Kähler variation with fᵤ=S+εβᵢTⁱ | U′=4πεβᵢ(vⁱ)′ summed over i. Substitute the actual τ′ and remaining threshold slopes. The model below selects one aligned direction |
| 23 even shapes, four line angles, eight graph entries and four reverse fields | On allowed tangent combinations use the same covectors. At tree level with completely frozen masses, S,T and thresholds, all three responses vanish. The kinetic and mass derivatives are otherwise missing |
| Additional 144 charged and 48 singlet bundle tangents | Not independent flat clocks. An unbroken gauge symmetry forbids a singlet coupling linear in a nonsinglet at the symmetric point. Other derivatives need the actual vacuum and physical matter sector |
| Thirteen odd slots of the tetraquadric | Induced motions from [the graph equations](geometry.md). Zero to first order at the sharp point on the filtered branch. Nonzero derivatives away from it must be pulled back together with the other fields |
| Bicubic w and f variations | [Exact holomorphic table](jets.csv) on the selected weak locus. Directional masses require the displayed kinetic and VEV derivatives |

**UNRESOLVED.** No per-coordinate numerical physical slope follows for the tetraquadric. Setting all unknown derivatives to zero would itself be a new model. In particular there is no demonstrated t-to-α map. The following test supplies a specific mechanism and a competitor so that this ambiguity can be measured.

## One calibration with cosmological evolution

**CONDITIONAL model B.** Take a single light real coordinate χ with the normalization in [the action](dynamics.md). A candidate is a mostly sterile Kähler combination with a small projection on a gauge-sensitive direction. Impose a displacement satisfying
$$
U'=-\tau'=-I_h',\qquad \Delta_i'=0,
\qquad h=\delta=l=(\ln m_{c,b,t})'=0 .
$$
Opposite gauge slopes are motivated by [heterotic M-theory, Eqs. 6.16a,b](https://arxiv.org/pdf/hep-th/9806051). The cancellation against the visible triplet step is additional. For instance at fixed S and fixed M_X the local mass law M_*∝exp(πU) gives this τ′. It is not calculated in the visible bundle. This gives d=∂χ ln α=−2αU′, g=0, Rμ=cₚ and Xq′=0. The same alignment can fail through other charged thresholds. The benchmark uses α=1/137 and freezes low energy matching beyond the displayed steps.

**CONDITIONAL cosmological closure.** Set Λₕ=M_X exp(−2π Iₕ/bₕ), bₕ=9, as for a pure supersymmetric SU(3) beta coefficient. Postulate a *positive* component V proportional to Λₕ⁴ with its present value fixed by the background. A pure supersymmetric condensate alone does not derive this positive energy. The assumed scaling gives
$$
V'/V=-N d,\qquad N=4\pi/(9\alpha).
$$
Use a flat reference expansion H²/H₀²=m a⁻³+L with (m,L)=(0.3,0.7), Ωb=0.05 and H₀=7×10⁻¹¹ per year. These are round illustrative background inputs, not additional fits to the clock or free-fall data. Dark matter is neutral. Approximate homogeneous baryon sensitivity by cₚd. Set comoving scalar momentum zero at aᵢ=0.01. To first order in d, integrate the field equation using a=1 today:
$$
\dot\chi_0/H_0=d G_0,\quad
G_0=\tfrac32(N L K-c_p\Omega_b J),\quad
J=H_0\int_{i}^{0}dt,\quad K=H_0\int_{i}^{0} a^3dt.
$$
The primitive of J is 2 atanh√[L a³/(m+La³)]/(3√L). The primitive of K is [√(a³(m+La³))−3m J(a)/2]/(3L). Take endpoint differences. The result G₀≈54.1493 fixes the **sign** of the optical drift. Reversing the hidden slope or dropping the vacuum source gives the opposite sign for this initial state. With free initial momentum the sign test is lost.

**VERIFIED transfer algebra within these assumptions.** Let A be the measured rate of ln α per year. Then
$$
d^2=A/(H_0G_0),\qquad
\Omega_{kin,0}=G_0 A/(3H_0),\quad
1+w_{\chi,0}\simeq 2\Omega_{kin,0}/L,\quad
\eta_{Ti,Pt}=\frac{Q^E_e(Q^{Ti}_e-Q^{Pt}_e) A}{H_0 G_0+Q^E_e(Q^{Ti}_e+Q^{Pt}_e)A/2}.
$$
Thus η needs no second fitted coupling after the optical rate *within this closure*. The external inputs include a direction, its mass and threshold laws, a cosmological source and an initial state. The optical measurement fixes only |d|. Choose d≥0 by field orientation. Hubble evolution here uses Einstein proper time and assumes no local screening or difference in rate between the lab and the cosmological mode. To leading nonvanishing order the small local clock recalibration does not affect the stated instantaneous derivative.

## Retrospective results

**VERIFIED arithmetic.** [Exact interval calculation](cosmic.log) uses rational enclosures for π by Machin's formula and atanh by a bounded positive series. [Independent data review](data/README.md) derives the instrument equations and nuclear charges. Denote rates below in 10⁻¹⁸ yr⁻¹. Fit the central optical E3/E2 drift once, giving A=136/139. Compare against the E3/Cs raw interval [−99,37] and the conservative Ti−Pt envelope [−7.6,4.6]×10⁻¹⁵. The quoted μ estimate already uses α and a separate nuclear prior. It is not scored again.

| CONDITIONAL central transfer | Universal U only | Two-triplet step only | Compensated light direction |
|---|---:|---:|---:|
| g/a before proton corrections | π/(12α) | π/(3α) | 0 |
| Rμ with proton corrections | 34.207 | 136.824 | 9/13400 |
| d ln Xq / d ln α | −35.867 | −143.466 | 0 |
| E3/Cs slope | +24.95 | +125.56 | −8.590 |
| Maximum absolute electromagnetic charge from free fall alone | 3.73×10⁻⁸ | 9.26×10⁻⁹ | 4.50×10⁻⁵ |
| Minimum kinetic fraction at this A and H₀ | 0.04675 | 0.75892 | 3.22×10⁻¹¹ |

**REFUTED at the plug-in value only.** The pure triplet central transfer misses the E3/Cs screen. An initial estimate that its minimum kinetic fraction would exceed one was also wrong. It is about 0.759. The wide optical interval includes zero, so the central comparison is not a statistical rejection of that whole model. These ratios are benchmarks, not universal predictions of grand unification.

**CONDITIONAL one-calibration output.** The compensated model gives d≈1.607×10⁻⁵, χ̇≈6.09×10⁻¹⁴ yr⁻¹, μ drift ≈6.57×10⁻²² yr⁻¹, η≈−9.70×10⁻¹⁶, Ωkin≈2.52×10⁻⁷ and 1+wχ≈7.21×10⁻⁷. With linear Iₕ the vacuum curvature is mχ²/H₀²≈9.92×10⁻⁶. This is a very light field. Pure Fe versus silica Earth models give −1.29×10⁻¹⁵ and −8.08×10⁻¹⁶. Starting at a=0.1 gives −9.696×10⁻¹⁶. The small kinetic fraction supports the background approximation today. In the reference history the source bound |χ̇|/H ≤ (3|d|/2)[N L K(a)+cₚ Ωb J(a)]/(a³ H/H₀) is small throughout. Indeed K≤a³J and J≤2a^(3/2)/(3√m), hence |χ̇|/H≤|d|(NL+cₚΩb)/m for a≤1. This also bounds the integrated logarithmic change of V by N|d| times this speed bound times ln 100.

**CONDITIONAL allowed envelope.** Intersect the optical interval with A≥0. Throughout 0≤A≤436/139 in the stated rate units the other two marginal screens hold. Thus 0≤|d|≤2.88×10⁻⁵ and 0≤|χ̇|≤1.10×10⁻¹³ per year in this retarded model. This is an envelope, not a joint confidence interval. A significantly negative optical drift would falsify this source and initial state. At fixed positive drift a positive η or the wrong raw Cs slope would also challenge it.

**UNRESOLVED robustness.** The [sensitivity tests](cosmic.py) at fixed fitted |d| pass with residual g/a=±0.01 but fail for ±1. They vary the force response only. A new global fit would require changing the cosmological source as well. At fixed τ′=−(1+ε)U′ the strong ratio is −πε/[9α(1−ε/3)], showing how accurate the alignment must be. QED running of lepton and quark masses, hidden matter, kinetic mixing, fifth-force screening, the vacuum energy sign, radiative stability and higher loops are unresolved. No claimed cancellation of large vacuum contributions or microscopic selection of Δ,h follows. A light direction is allowed, not required. The zero response remains viable.

**CONDITIONAL normalization cost.** The rolling example requires V/Λₕ⁴=3LM²H₀² exp(8π Iₕ/9)/M_X⁴ today to leading order. It does not predict the vacuum energy. The quoted tiny mass squared is the curvature of that assumed potential for a locally constant metric. Mixing with other fields can change the eigenvalues.
