# Can one material supply two readings of distance?
 
**Checkpoint G18 · 7 December 2026.** A long-wavelength wave delay and a static extension gave matching ratios in 16 of 16 disordered chains even after the mass distribution was reversed relative to the spring distribution. Doubling the mass alone broke agreement in every case. The result identifies the material property that these probes jointly constrain when both are attached to the same external leads.
 
## What the instruments measure
 
Each bond is a linear spring. Half of its cell mass goes to each endpoint. One instrument clamps the left terminal and measures the displacement of the right terminal under unit static force. Its compliance is C. The other sends a harmonic displacement wave down a uniform lead. A second identical lead receives the transmitted wave. Its group delay D is the derivative of the transmitted phase with respect to angular frequency. The numerical reader solves the driven complex equations at adjacent frequencies. This is a transmission measurement of a narrowband packet. The first detectable arrival in G17 was a different observable.
 
Both instruments respond to the same masses and springs. Bond rest lengths and independent propagation delays are absent from their inputs. The calculation supplies a continuous evolution parameter, a displacement standard, a linear force law and the unit leads. An eight-cell sample calibrates each readout once at angular frequency 0.002. The ratio discrepancy is (D/Dref)/(C/Cref) − 1. A held-out specimen passes when its magnitude is at most 1%. The sixteen seeded case draws are repeated across all arrangements. The counts describe these paired cases.
 
## Results
 
| Arrangement | Within 1% at 0.002 | Delay-ratio excess over compliance ratio | Within 1% at 0.55 with original calibration |
|---|---:|---:|---:|
| Unit masses and springs | 16/16 | Below 0.000001% in magnitude | 0/16 |
| Double every mass | 0/16 | 49.92% to 49.99% | 0/16 |
| Double every stiffness | 0/16 | 49.98% to 50.00% | 0/16 |
| Vary stiffness, set local mass equal to inverse stiffness | 16/16 | Below 0.00005% | 0/16 |
| Reverse that mass list, preserving the total | 16/16 | Below 0.00156% | 2/16 |
| Two identical routes in parallel | 0/16 | 149.70% to 149.98% | 0/16 |
 
The high-frequency uniform-chain excess was 4.01%. A uniform calibration repeated at that higher frequency would cancel the same dispersion factor on every uniform specimen. The scored experiment retained the original calibration across frequency. In disordered material, reflections also contribute to the measured delay.
 
## Why total mass matters
 
Let M be the sum of the specimen's cell masses and Z the low-frequency lead impedance. With the time dependence exp(−iωt), write reflection R=iωr+O(ω²) and transmission T=1+iωd+O(ω²). The leading transmitted and reflected displacements differ across the sample by its static extension under the incident dynamic force, giving d−r=Z C. Summing the inertial balance across the sample gives d+r=M/Z. Thus the zero-frequency group delay is
 
$$D(0)=\frac{Z C+M/Z}{2}.$$
 
The leads here have Z=1. The chosen reference has M=C=8, so agreement with its calibrated compliance requires M=Z² C in the long-wave limit. Reversing the mass list preserves that equality on a serial route. Doubling either the masses or the stiffnesses alone exceeds the calibrated delay-to-compliance ratio by one half in the zero-frequency limit. Two equal routes double the mass and halve the compliance. They give 2.5 times the calibrated ratio. These conclusions depend on the common leads. No independent sound speed was supplied to the specimens.
 
For an unbounded uniform chain the standard dispersion relation is ω=2√(k/m) sin(q/2), where q here is phase per bond. At unit k and m the exact finite homogeneous transmission in the same leads is exp(iNq). It agreed with the computed complex amplitudes to 7.81×10⁻¹³. [Cambridge lecture notes on lattice dynamics, p. 11](https://www.sp.phy.cam.ac.uk/files/media/qcmp_lectures_5-8_2020-21.pdf#page=11)
 
The largest relative difference against D(0) fell from 0.001188 to 0.0002973 to 0.0000744 at successive frequency halvings. The flux residual was at most 1.12×10⁻¹⁵, the static force residual 1.07×10⁻¹⁴, and the phase-derivative step-halving discrepancy 3.06×10⁻⁸. All frozen numerical thresholds passed. The impedance-balanced material family is deliberately constructed. The other families identify where the same Hamiltonian and calibration allow the readouts to diverge. An unloaded endpoint separation remains undetermined by this harmonic model.
 
## Reproducibility map
 
PCG64 seed 181227 generates the 16 specimens. The archive contains the pre-score protocol and input hashes, generator, direct solvers, analytic checks, all 384 observations, summary and runtime versions. From the unpacked directory run the commands in README.md. The following checkpoint compares deliberately different equilibrium spans under identical linear dynamics.
