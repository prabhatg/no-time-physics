# T26 · Does the finite Larmor fringe describe a positive duration distribution?

Frozen before numerical scattering or scoring. T25's collocated probes compare infinitesimal slopes. T26 tests the full finite-strength transverse spin signal against two stronger laws, using the same onsite Zeeman convention. No scattering measurement is used to calibrate either material. This is a stationary, monoenergetic lattice scattering simulation, separate from T11's exchange/first-click model.

## Independent rest scales and sign

Set hopping magnitude J=1, ℏ=1 and lattice spacing 1. In a rest specimen initialized in +x, use H_spin=λγ_j σ_z/2. Define F=2ρ[+,−]=⟨σ_x⟩−i⟨σ_y⟩ and positive signed Y=−Im F. For a rest duration u in ℏ/J, F=exp(−iλγ_j u). In separate specimens fit γ_A=+2/3 and γ_B=−5/3 from the full F at λ=1,u=1/4 on the supplied |γ|u<π branch. Check u=0 and 1/2. The rate signs are part of the operational calibration.

## Scattering, channels and candidates

A unit right-moving wave at k∈(0,π) enters a finite real onsite profile V in an otherwise uniform infinite lead, E=−2 cos k, incident current 2 sin k. Both spin components have the same incident spatial amplitude and equal populations. A common region P is a diagonal projector onto the specified sites. The two potential profiles are V±gP/2, g=λγ_j (energy in J). Both spin species use exactly the same P. For port c∈{T,R} let a_c^± be the corresponding scattering amplitudes. The probability per launch is P_c=(|a_c^+|²+|a_c^-|²)/2. Its raw fringe numerator is N_c=a_c^+ conj(a_c^-). The conditional fringe F_c=N_c/P_c is defined only for P_c>1e−14. Also record the conditional longitudinal polarization (|a_c^+|²−|a_c^-|²)/(2P_c). The unconditional fringe is F=N_T+N_R since P_T+P_R=1. Ordinarily one scattering outcome is recorded per launch; ensemble preparations measure both transverse quadratures. A dark baseline port has no F_c(0) and no postselected Toeplitz test. Preserve the nulls explicitly. Raw products, not conditional coherences, add across ports.

Candidate 1 uses the unperturbed pooled dwell τ₀=Σ_{x∈P}|ψ₀(x)|²/(2 sin k). It forecasts F(g)=exp(−igτ₀), unit visibility, and no change to the unperturbed port probabilities if a passive spin indicator is the only additional degree of freedom. Record port probability change separately. On a bright port also give the finite single-interval forecast using that port's g→0 phase slope; a conditional slope may be signed. Strong failure on C0 below is prespecified. Candidate 2 allows any one normalized positive distribution μ on τ≥0 independent of g for this fixed apparatus, with F(g)=∫exp(−igτ)dμ(τ). This candidate allows dephasing. It need not predict separate port probabilities. A corresponding *conditional* law uses a fixed positive distribution for a specified port. Clock-dependent postselection and changes in the scattering can invalidate that interpretation.

For q>0 evaluate a Hermitian Toeplitz matrix T[j,k]=F((j−k)q), j,k=0,1,2, with F(0)=1, F(−q)=conj(F(q)). Any positive law on the whole real line requires T positive semidefinite by its Gram representation. For conditional tests use F_c(0)=1 only when the unperturbed port is populated. A violation rules out every coupling-independent positive distribution of real durations under that fringe law. A pass establishes only this finite necessary condition. Harmonics q,2q cannot distinguish shifts by 2π/q. Finite wrapped phase / g alone does not estimate a unique duration.

## Frozen cases, strengths and predictions

| Case | k | V from left to right | Common region |
|---|---|---|---|
| C0 primary, one clean site | π/2 | (0) | sole site |
| C1 padded clean site | π/2 | (0,0,0) | center |
| C2 central barrier | π/2 | (0,1,0) | center |
| C3 downstream scatterer | 3π/4 | (0,0,0.4) | center |
| C4 asymmetric region | 2π/5 | (0.65,−0.30,0.90) | all three |
| C5 empty clock | π/2 | (0,1,0) | no sites |

C1–C4 are transport and sensitivity checks. All geometry, energy, incoming state, unitary Schrödinger dynamics, real lattice, spatial clock profile, rest pulse durations, action scale and independent rates are supplied. For each species measure |g|=0,0.0001,0.0002,0.25,0.5,1,2,4,8,16, and its own |γ| at common dial λ=1. Choose λ=|g|/|γ_j| with positive λ. Preserve the raw fringe at the actual sign and orient B to positive g by conjugation when comparing species or forming Toeplitz matrices. Evaluate each distinct q∈{0.25,0.5,1,2,4,8} with its available second harmonic. Primary witness uses C0, q=8,2q=16 for pooled A, checked independently with B. These correspond to strong local offsets ±4J and ±8J. Large offsets are an intentional finite-response stress test.

For C0 use b=2 sin k and x=g/(2b). The exact onsite scattering solution gives pooled F=(1−x²)/(1+ix)², T-port F_T=(1−ix)/(1+ix), and P_T=1/(1+x²). Freeze exact complex harmonics and an exact rational Gram witness before full numerical propagation. On C0 at q=8 require |F−exp(−iqτ₀)|>.1 and 1−|F|>.1. The C0 pooled Toeplitz minimum eigenvalue must be below −.02; an exact strictly negative rational quadratic form is required as an independent proof. No choice of witness from the held-out numerical samples. Predict the C0 conditional T-port also fails PSD, despite unit conditional visibility, and the zero-field reflected port has no conditional witness. The analytic C5 signal is F=1 at all strengths (transparent clock), with PSD minimum >=−1e−10. The necessary PSD test on other cases may pass or fail; retain all.

## Independent checks and interpretation

Compute all scattering amplitudes from site matching to outgoing waves; independently implement transfer recurrences including both spin signs, reflected and transmitted amplitudes. Require every complex amplitude to agree within 1e−9, current conservation to 1e−10, positive spin density, correct pooling/conditioning and sign-reversal consistency to 1e−9. At |g|=1e−4 test every pooled slope −Im F(g)/g against the unperturbed dwell integral to 1e−6. Record |g|=2e−4 as refinement. Isolated rest recovery/held-out calibration tolerance 1e−11. On C0/C1 compare both real and imaginary pooled signals, conditional transmitted fringe and acceptance to exact formulas to 1e−10. Use an independently checkable exact matrix or polynomial certificate for the primary PSD failure, with an explicit tolerance on complex fringe errors. No random inputs. Keep all failed checks. The experiment challenges converting finite-strength spin signals to a preexisting distribution. It cannot rule out unperturbed residence times defined by a different operation or models with coupling-dependent dynamics.
