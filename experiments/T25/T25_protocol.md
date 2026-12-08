# T25 · Two weak Larmor probes on one scattering site

Frozen before calculating the holdout forecasts or any finite-field scattering scores. Separate preparations expose probe A or probe B to the same central site of the same stationary one-dimensional scatterer. Test whether the two probes measure the local dwell on including both exits, and whether that number also predicts each exit separately.

## Apparatus, calibration and signs

An infinite, uniform 1D lead has nearest-neighbor hopping −J. Three device sites 0,1,2 carry the real onsite energies in the bank below; both leads connect with unchanged hopping. The Larmor interaction changes only site 1: its potential for spin ↑/↓ becomes V_1±λg_j/2, with all other matrix elements spin independent. Input spin is (↑+↓)/√2, in separate trials for each material. J=ℏ=lattice spacing=1, E=−2 cos k, incoming flux v=2 sin k for unit incident amplitude. Evaluator rates g_A=+2/3 and g_B=−5/3 have opposite analyzer responses. The orientation reversal is deliberate.

At a separate isolated resting spin subject to λ=1/4 for u=1/2, measure Q=2 Im ρ[↓,↑] and infer g=asin(Q)/(λu) on |λgu|<π/2. Verify the sign and independently predict calibration validation settings (u,λ)=(0,1/4),(1/2,−1/4),(1,1/2). The transfer uses the fitted rates. The evaluator independently supplies the physical g values, an ordinary Schrödinger law, the static field, the lattice, energies and flux. In physical units Q/(λg) measures time in ℏ/J for rates tabulated in units J.

For a channel c with spin-dependent amplitudes a+ and a− at the same energy, use P_c=(|a+|²+|a−|²)/2, raw signed response N_c=−Im(a+ conj(a−)), and conditional Q_c=N_c/P_c. Pool by adding the raw spin matrices of reflected and transmitted ensembles and dividing by their total trace. Also retain both transverse quadratures, the spin-population difference and all raw entries. The dwell benchmark τ_D=|ψ[1]|²/v describes the density on one site per unit incident flux at zero field. A conditional zero-field slope is undefined at a zero-probability exit. Preserve finite-field outputs there and exclude that exit from conditional derivative comparisons. The external lead phases used to define the complex amplitudes are independent of the clock potential.

## Deterministic held-out bank

| Case | (V₀,V₁,V₂)/J | k |
|---|---|---|
| free | (0,0,0) | π/2 |
| centered | (0,1,0) | π/3 |
| downstream | (0,0,1/2) | 3π/4 |
| upstream | (1/2,0,0) | 3π/4 |
| asymmetric | (4/5,−2/5,3/10) | 2π/5 |
| mixed | (−13/20,2/5,23/20) | π/2 |

The reference is the stationary retarded Green function of the finite device with outgoing lead self-energies −exp(ik) on the end sites. Differentiate analytically with respect to an additive site-1 potential to predict τ_c=−Im(conj(a_c) ∂a_c)/|a_c|², taking each field-free probability at the same k. Lock the expected dwell, both exit probabilities and each defined channel slope, plus both probes' separately fitted signed weak slopes g_j τ. The single-dwell competitor uses τ_D for every exit; the channel-resolved law predicts their separate values. Both methods can agree on a central symmetric barrier. Tests use fresh scattering cases whose outputs are absent from the four rest settings. Save the forecast and calibration hashes before independently evaluating any held-out spin amplitudes at finite coupling.

## Frozen score

Construct each spin branch by matching incoming, reflected and outgoing waves with scalar transfer matrices, independently of the retarded inverse. Use positive and negative λ with magnitudes (1/16,1/32,1/64,1/128,1/256), plus zero. For each non-dark channel estimate τ_c(h)=[Q_c(h)−Q_c(−h)]/(2h g_fit); the primary weak slope is [4τ_c(1/256)−τ_c(1/128)]/3. Compare the preceding extrapolation at 1/64 and 1/128, storing their difference. At zero field classify exits with P_c≤10⁻¹² as dark. Omit conditional time there; zero-probability exits contribute zero to the probability-weighted sum. No near-zero exit may silently be assigned τ=0.

Require for both species and all bank rows: (1) pooled weak slope agrees with density/flux dwell to 10⁻⁶; (2) every defined weak slope agrees with its analytically predicted channel delay to 2×10⁻⁵; (3) the two species' normalized slopes agree to 2×10⁻⁵; (4) the weighted sum of available conditional slopes, using zero-field probabilities, agrees with the pooled slope to 2×10⁻⁵; (5) the last two extrapolations differ by less than 10⁻⁴. In the free case require R<10⁻¹², T>1−10⁻¹², and pooled τ=1/2. In the centered case require both conditional slopes and τ_D mutually agree to 2×10⁻⁵. In the downstream case, prespecify a signed reflected slope below −0.1, both exit probabilities above 0.05, positive pooled dwell, and a reflected vs transmitted split above 0.25 in magnitude. A negative signed conditional slope would rule out interpreting each exit-conditioned reading as the same positive dwell time. Keep misses including wrong-sign predictions. Verify unitarity closure and conditional Bloch-vector norm for every nonempty pure exit to 10⁻¹⁰. Report sample-level weak-limit error and all numerical controls.

The preparations are monochromatic stationary scattering states. This test supplies no wavepacket, trajectory timing, independent time unit or relativistic dynamics. It concerns an operational signed weak slope at a common local interaction. It tests the postselected readout and a positive density-per-flux benchmark rather than a literal distribution of individual passage times.
