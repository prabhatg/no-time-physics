# T27 · A weak spin clock and a destructive capture counter agree on packet residence

Two independently calibrated detectors gave the same pooled weak reading in seven finite-packet cases. One measures a transverse spin phase on exiting particles. The other removes the excitation and leaves an irreversible capture record. On the narrowly resonant packet their extrapolated readings were **4.953607317** and **4.953607282 ℏ/J**. Independently integrating the occupation of the unclocked cavity gave **4.953607317 ℏ/J**.

At finite strength the two devices changed the exit ensemble. On the same packet at capture rate 1/4, **47.168%** were captured. Transmission decreased by **61.335 percentage points**, while reflection increased by **14.167 points**. A captured launch supplied no observation of which exit it would otherwise have reached. [All strengths and three-exit probability balances](strengths.csv)

| Incident packet and region | Unclocked transmission | Pooled dwell (ℏ/J) | Bright transmitted response | Bright reflected response |
|---|---:|---:|---:|---:|
| Clean site | 1.00000 | 0.50047 | 0.50047 | Undefined |
| Resonant well, narrow | 0.99068 | 4.95361 | 4.95420 | 4.89082 |
| Same well, broad | 0.84968 | 4.25037 | 4.37115 | 3.56768 |
| Incident energy detuned | 0.19998 | 1.11126 | 1.34172 | 1.05365 |
| Well detuned | 0.10736 | 0.53269 | 0.59107 | 0.52567 |
| Asymmetric two-site clock region | 0.17354 | 0.71994 | 0.63161 | 0.73849 |
| Empty clock region | 0.84968 | 0 | 0 | 0 |

Both port columns are zero-strength responses in ℏ/J. For spin they come from a signed quadrature conditional on the measured exit. For the capture apparatus they are changes in surviving exit probability per unit rate divided by that unperturbed exit probability. The clean reflected port is dark without the clock and has no conditional comparison. The largest discrepancy from a defined conditional target was 1.44×10⁻⁶ ℏ/J. [Unclocked forecast](predictions.csv) · [Both instruments' coarse and fine extrapolations](weak_limits.csv)

## What the two operations measure

For a spin prepared in +x, the two spin components see opposite real shifts ±sP/2 on the measured region P. The measured transverse numerator in exit channel c is the packet integral of a_c(+) conjugate(a_c(−)). Its negative imaginary part divided by s tends to the unnormalized weight h_c. For capture each monitored site x has a one-shot jump from the carrier to a permanent distinguishable record at rate s. The surviving wave sees an imaginary offset −isP/2. The counted capture fraction equals s times the actual local occupation divided by incident current, integrated across the incident packet. The isolated spin's coherent calibration and the isolated counter's survival calibration used separate known rest intervals and required no transport fit. [Rest calibration](calibration.csv) · [Protocol](T27_protocol.md)

Let a′_c be the derivative of the unperturbed outgoing amplitude with respect to a real common potential offset on P. Expanding the spin numerator to first order gives h_c=−∫w Im(a′_c conjugate(a_c))dk. Analytic continuation of the same amplitude to an imaginary offset gives P_c0−P_c(s)=s h_c+O(s²) for surviving particles. Summing over exits then gives the unclocked dwell ∫w Σ|ψ_x|²/(2sin k) dk. This common derivative explains the agreement in the stated weak limit. The equality rests on calibrated couplings to the same occupation operator. The spin and capture do not have equal finite-strength reading functions. For example at s=1/16, the narrow resonant packet gave 4.61197 from spin and 3.71383 from capture after dividing the outputs by s.

## Bandwidth and independent checks

The packet is a coherent superposition of right-moving scattering states with a specified finite momentum support. Asymptotic all-time exit probabilities combine the spectral contributions before conditioning. The exact monochromatic resonant dwell is 5. Widening the half-width from 0.025 to 0.12 radians/site lowered the unclocked packet dwell from 4.95361 to 4.25037. A separate coherent time reconstruction on the broader packet gave 4.250369313, with more than 99.99997% of the reconstructed local occupation inside |t|≤400. At capture rate 1/16 the same reconstruction gave jump probability 0.205440226804 against spectral 0.205440226775. [Time-domain reconstruction](time_packet.csv)

Eleven positive coupling strengths, two fixed extrapolation windows and both 96- and 192-node momentum quadratures were retained. The largest pooled spin error was 1.28×10⁻¹¹ ℏ/J; the largest pooled capture error was 3.46×10⁻⁸ ℏ/J. An independent backward-wave recurrence agreed with the full outgoing-boundary solver on all tested complex fields to 2.73×10⁻¹⁵. All **590 checks** passed. [Validation checks](checks.csv) · [Replay](README.md)

The experiment assumes the one-dimensional lattice, common spatial region, Hamiltonian, calibrated reservoirs and reference times, signed spin convention, open leads and coherent packet spectrum. It establishes an operational equality of ensemble slopes for the same region in the model. It supplies no positive duration distribution per particle, and it neither eliminates evaluator time nor derives the shared coupling to occupation.

![Weak spin and capture readings and how the capture device redistributes the three exits](T27.svg)
