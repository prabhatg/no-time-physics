# T25 · Two weak clocks recover local dwell when both exits are counted

A spin clock coupled to one site in a scattering chain gave the same local dwell reading after calibration with either of two opposite response coefficients. For a weak scatterer placed one site downstream, the pooled reading was **+0.341230 ℏ/J**. Conditioning on the exit gave **+0.484885** in transmission and **−0.808009** in reflection. The transmitted and reflected fractions were 8/9 and 1/9. Weighting the two signed readings by those fractions recovers the positive dwell.

| Held-out device | Predicted density / incident flux | Both exits | Transmission | Reflection |
|---|---:|---:|---:|---:|
| Free | 0.500000 | 0.500000 | 0.500000 | Undefined |
| Centered barrier | 0.433013 | 0.433013 | 0.433013 | 0.433013 |
| Downstream obstacle | 0.341230 | 0.341230 | 0.484885 | −0.808009 |
| Upstream obstacle | 0.628539 | 0.628539 | 0.484885 | 1.777778 |
| Asymmetric | 0.439851 | 0.439851 | 0.587976 | 0.157403 |
| Mixed | 0.993030 | 0.993030 | 0.800624 | 2.128839 |

The table gives normalized weak slopes for probe A, in units ℏ/J. Probe B was tested on every row. Their largest discrepancy on any defined exit was 1.82×10⁻⁸. The field-free free chain has no reflected flux. Finite clock fields can produce a reflected wave there, and its data are retained. The limit conditioned on an existing exit at zero field remains undefined. [Complete results for both species](slopes.csv) · [Finite-field readings](fields.csv) · [Figure](T25_scattering.svg)

## A sign tested by reversing the field

Each isolated spin started along +x. The signed analyzer was Q=2 Im ρ[↓,↑]. Pulses of field λ=1/4 lasting half a unit calibrated g_A=+2/3 and g_B=−5/3. A quarter-unit field of the opposite sign, a zero-duration preparation and an independent longer pulse validated those fits. Each scattering preparation used only one probe species. At the downstream site, A's raw reflected slope in field was −0.538672 and B's was +1.346681. Dividing by their independently fitted coefficients gave the same negative value. The interaction was placed at the central device site for every specimen; moving the adjacent obstacle from downstream to upstream reversed the reflected reading while preserving the transmission probability and transmitted reading. [Calibration](calibration.csv) · [Six prespecified specimens](specimens.csv)

Both spin components scatter from the same device, with onsite potentials shifted by ±λg/2 at site 1. For exit c with field-free complex amplitude a and potential derivative a′, the derivative of the signed clock, divided by g, is

    τ_c = −Im(a* a′) / |a|² .

The expression uses the response phase of the entire coherent output after selecting an exit. Its sign can change as incident and reflected waves interfere. A negative conditional reading therefore cannot be assigned as a positive residence duration for every reflected particle. The marker causes back-action at finite field; all tabulated weak readings use symmetric field reversals and fourth-order extrapolation to zero.

## Why the unconditioned result is positive

At fixed wave number k, let v=2 sin k and let W select the two terminal device sites. With the retarded lead self-energies included, G is the three-site outgoing Green function and S=−I+i v W†GW. If P projects onto the clock site, differentiating in a local additive potential gives G′=GPG. The open-boundary identity G†−G=i v G†WW†G then gives

    S† S′ = −i v W† G† P G W .

For incidence from the left the local wave is ψ=i v G|0〉. The negative imaginary part of the left incident diagonal is ⟨ψ|P|ψ⟩/v. Summing over outgoing channels gives Tτ_T+Rτ_R=|ψ[1]|²/v, with the zero raw derivative retained for a dark exit. The identity assumes equal incoming and outgoing lead speeds, flux-normalized scattering, a real energy inside the open band, a common local potential derivative for both probes and the stated spin analyzer. The result is the conventional weak Larmor-clock benchmark in this lattice realization. [Büttiker, “Larmor precession and the traversal time for tunneling,” Phys. Rev. B 27, 6178 (1983)](https://doi.org/10.1103/PhysRevB.27.6178)

For the downstream witness, an independent symbolic derivation directly differentiated the transfer equations. It gives τ_R=√2−20/9, τ_T=√2/2−2/9 and τ_D=5√2/9−4/9. The sign and weighted sum survive exact arithmetic. The symbolic, Lean and Z3 checks and their scopes are recorded in the [formal supplement](formal/README.md).

## What was verified

The analytic amplitude derivatives, density, both exit probabilities and signed slopes were forecast before finite-field scoring. The independent evaluator matched incoming and outgoing waves with transfer matrices at both polarities and five strengths per probe. Across the six held-out specimens, the pooled slope differed from density/flux by at most **7.32×10⁻¹⁰**, any defined channel slope from the analytic prediction by at most **1.86×10⁻⁸**, and the extrapolated probability-weighted sum from the pooled slope by at most **2.12×10⁻⁹**. All **695 checks** passed. [Frozen protocol](T25_protocol.md) · [Forecast](forecast.csv) · [Resolution study](extrapolation.csv) · [Checks](checks.csv) · [Replay](README.md)

The input is a stationary monochromatic state. No arrival or traversal duration was measured on an individual wavepacket. The model supplies the lattice and lead dispersion, external calibration durations, ℏ/J, Schrödinger scattering dynamics and the same ideal spin-coupling law for both materials. Agreement tests transfer across two independently calibrated gains and signs within that law. It establishes a shared unconditioned observable in this apparatus and identifies the exit selection that changes its interpretation.
