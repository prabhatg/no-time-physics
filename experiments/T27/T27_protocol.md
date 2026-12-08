# T27 · Independent spin and irreversible capture clocks on finite packets

Frozen before computing held-out packet scores. T26's two weak readers were both spins. T27 tests transfer to a one-shot capture record using another mechanism on the same local material sites. The hypothesis is equality of the two **pooled zero-disturbance slopes** and the incident-flux-normalized occupation of the unclocked region. At a bright outgoing port there is a separate prediction for the spin slope and the change in that port's surviving probability. Captured runs have a third exit; their counterfactual transmitted/reflected labels are unobserved.

## Apparatus, packets and independent rest calibration

Use one excitation in infinite scalar leads with hopping −J=−1, zero lead potentials, ℏ=1 and lattice spacing 1. The finite specimen has real onsite energies V and a clock-region projector P selecting the listed sites. Unit plane-wave incidence at k has E=−2cos k and current v=2sin k. Each incident packet is prepared coherently from the right-moving incoming asymptotic states with amplitude sqrt(w(k)) and a common input phase at the left plane. For |k−k_c|≤d use w=[1+cos(π(k−k_c)/d)]/(2d), zero elsewhere. No discrete k sample is reused as an independent trial. For all-time outgoing records at a complete open lead, distinct energies are orthogonal, so probabilities and spin-fringe numerators integrate against w before division by an exit probability.

In the spin apparatus the two orientations see V±sP/2, initialized in +x. For an isolated occupied calibration site simulate the unitary two-state spin with dial one and underlying rate +2/3 J. Fit the signed rate from the phase of 2 rho[+,−] at known rest time 1/4 using the supplied unwrapped branch. In a separate device an irreversible Markov jump L_x=sqrt(s)|record,x〉〈x| at every marked site transfers the excitation to a permanent, orthogonal record; its no-click potential is V−i sP/2. At isolated dial one simulate occupied- and captured-state probabilities with a classical two-state generator of rate 5/4 J/ℏ. Infer the positive jump rate from the survival logarithm at rest time 1/4. Verify both recovered responses at 0, 1/2 and 1 in their respective preparations to 10⁻¹¹. Use their respective fitted coefficients to choose dials giving actual s=2^(−j), j=2,…,12. Equal numerical s rates here use the prescribed ℏ=1 unit convention. No packet datum calibrates a reader.

| Case | V | Clock P (zero-based) | k_c | d (radians/site) |
|---|---|---|---:|---:|
| clean | (0) | 0 | π/2 | 0.12 |
| resonant narrow | (3,3/5,3) | 1 | π/2 | 0.025 |
| resonant broad | (3,3/5,3) | 1 | π/2 | 0.12 |
| energy detuned | (3,3/5,3) | 1 | π/2−0.18 | 0.12 |
| well detuned | (3,6/5,3) | 1 | π/2 | 0.12 |
| asymmetric | (1.7,−0.35,0.6,1.3) | 1,2 | 1.15 | 0.12 |
| empty region | (3,3/5,3) | none | π/2 | 0.12 |

At the center of the resonant device the exact incoming solution is reflectionless, with center-site amplitude 3+i relative to a unit incident amplitude at the first site. Hence the resonant monochromatic occupation/current is 5 ℏ/J. Verify this separately at the central k; do not substitute it for a packet result.

## Locked unclocked predictions

Compute the unperturbed scattering amplitudes a_T,a_R and site fields. Freeze P_T0, P_R0, pooled dwell integral τ0=∫ w sum over P of |ψ_x(k)|²/v dk, and for each exit the raw weak weight h_c=−∫w Im[(∂_u a_c)conj(a_c)]dk at u=0 for a common offset uP. Use the analytic derivative of the outgoing linear system. Freeze the port prediction h_c/P_c0 only when P_c0>10⁻⁶; leave dark-port conditional quantities explicitly undefined. Predict h_T+h_R=τ0. The supported comparison requires τ0>0.1 in every nonempty case and zero at the empty-region null. Record all reference predictions and calibration in a SHA-256 manifest before running perturbed packet scores.

## Scoring both detectors

On the spin apparatus P_c^spin=∫w(|a_c⁺|²+|a_c⁻|²)/2 and N_c=∫w a_c⁺ conj(a_c⁻). Score raw h_c^spin(s)=−Im N_c/s and conditional h_c^spin(s)/P_c^spin. The pooled slope sums the two raw spin quantities. In the irreversible device record survival exits P_c^cap from the non-Hermitian scattering amplitudes. Independently count the captured fraction C=s∫w sum on P of |ψ_s|²/v. Test C+P_T^cap+P_R^cap=1; C is measured by jumps even when R rises. Define h_c^loss=(P_c0−P_c^cap)/s and its bright-port response h_c^loss/P_c0. This compares two scattering ensembles and is not a conditional dwell of captured excitations. Record the two raw exit changes separately from C. At every s, signed losses sum to C within 10⁻¹⁰ and all spin port probabilities sum to one to 10⁻¹⁰. Also compare unclocked and spin perturbed port probabilities.

Extrapolate spin raw/conditional slopes linearly in s² using 2^(−9),2^(−10) (coarse) and 2^(−11),2^(−12) (fine). Extrapolate jump and exit-loss slopes quadratically in s with the 2^(−8),2^(−9),2^(−10) triple and the 2^(−10),2^(−11),2^(−12) triple. No fit window is selected from its result. For each case require both fine pooled slopes to agree with τ0 and with each other to absolute 2×10⁻⁵ in ℏ/J. Require all fine raw, defined conditional port slopes and their respective coarse/fine differences to agree with the forecasts or each other, as appropriate, to 5×10⁻⁴. Empty-region readings must be zero within 10⁻⁸. On the two resonant packets require different τ0 by more than 0.1 to establish a bandwidth response; retain the result if smaller.

Use 192-point Gauss-Legendre integration per packet on its support; repeat unclocked predictions and all raw perturbed counts and fringe numerators with 96 points (differences ≤10⁻⁹). A full-site outgoing-boundary solve supplies unclocked reference fields and slopes. Independently compute the perturbed and unperturbed sites, reflected and transmitted amplitudes with a backward recurrence launched from a unit outgoing right plane wave. Cross-check all complex amplitudes and the direct jump counter versus the site solve (≤10⁻⁹) for all packets and strengths. For the broad resonant packet also form the coherent time-domain signal at the center from its energy components, use the Fourier norm to recover the unclocked residence and finite-s capture at s=1/16. Use an energy grid spanning [−3,3), 16384 points, and an 8192-point repeat. Require both time norms to agree with the spectral references to 10⁻⁴; report concentration inside |t|≤400. This check is a Fourier reconstruction of the same coherent packet.

The lattice metric, energy and action scales, continuous Schrödinger evolution, chosen spin/capture couplings, irreversible reservoir, incident packet phase and rest calibration times are model inputs. Statistical all-launch agreement does not establish a nonnegative individual traversal duration or emergent physical time. Preserve failures, full strengths, conditioned and unconditioned observables, and the distinct finite-probe backaction.
