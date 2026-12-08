# T31 · Two rest-calibrated Ramsey tags read different moving quantities

**At 0.8 of the blank propagation speed, an occupation tag and a collision-angle tag returned different spin readings on the same incoming packet.** On the material with rest collision angle 0.2 rad, the readings per front were **0.999989** and **0.577659**, respectively. The continuum proper-time comparator at this speed is 0.600000. For the same momentum, G93's comoving *carrier phase* ratio was 0.592692. T31 reads an auxiliary spin via analyzer populations, so it directly distinguishes the material-response reading from the earlier carrier-phase observable.

| Broad uniform packet | Measured speed | Visit tag | Mass tag | Predicted mass rate | Lorentz rate at target speed |
|---|---:|---:|---:|---:|---:|
| θ=0.1, rest | 0.000000 | 0.999989 | 0.999880 | 1.000000 | 1.000000 |
| θ=0.2, rest | 0.000000 | 0.999989 | 0.999881 | 1.000000 | 1.000000 |
| θ=0.1, v=0.8 | 0.799979 | 0.999989 | 0.594612 | 0.594607 | 0.600000 |
| θ=0.2, v=0.8 | 0.799987 | 0.999989 | 0.577659 | 0.577669 | 0.600000 |
| θ=0.0125, v=0.8 | 0.799987 | 0.999989 | 0.599905 | 0.599917 | 0.600000 |
| θ=0.025, v=0.8 | 0.799969 | 0.999989 | 0.599683 | 0.599666 | 0.600000 |

The measured entries are Y/(gN) at g=0.0001 and N=80, with Y measured from the difference of the two spin-y analyzer probabilities. At this finite dose even an ideal unit-rate tag reads sin(0.008)/0.008=0.999989. A positive-band plane wave at rest has identical limiting rates for both tags. The finite rest packets retain a small bandwidth correction in the mass channel. The last two rows scale the parent angles by 1/8. The mass reading approaches the Lorentz comparator, but the tag mechanisms still disagree by about 0.4. [All primary and bandwidth comparisons](comparison.csv) · [Figure](T31_tags.svg)

## Which interaction the spin measures

Each preparation starts with a fresh spin in +x. A **visit** couples its phase to occupation of a chosen set of collision sites. A **mass tag** gives the two spin orientations slightly different local collision angles θ±g/2, with σ_x acting on the two *rail* states. Two isolated Ramsey calibrations, using the resting +1 rail eigenpolarization, recovered positive dial gains 2/3 and 5/4. The scattering coin of each material was separately reconstructed in T28; G93 supplied the matched momentum/speed configurations. Neither tag was refitted using moving packets. All 80-front launches contribute to both analyzer averages. The uniform occupation tag receives one dose at every front, so its reading of one per front is built into that monitored interaction. The experiment supplies the count of fronts and takes no arrival-conditioned sample. [Tag calibrations](tag_calibration.csv) · [Preserved material calibrations](T28_calibration.csv) · [G93 parent settings](G93_predictions.csv)

For the uniform mass tag on a positive plane band, U(k)=diag(e^(−ik),e^(ik))Cθ. Differentiation of an eigenphase at *fixed k* gives ⟨σ_x⟩=∂ω/∂θ because iU†∂θU=σ_x. The calibrated tag changes θ without reselecting the incoming momentum. Using cos ω=cos θ cos k and v=cos θ sin k/sin ω gives

$$
\frac{\partial\omega}{\partial\theta}
=\frac{\sin\theta\cos k}{\sin\omega}
=\cos k\sqrt{1-v^2}.
$$

At rest this angle sensitivity is one. At finite k, the extra factor cos k distinguishes it from the Lorentz ratio. G93 used the carrier phase (ω−kv)/θ; varying a material parameter and reading a carrier phase along its trajectory are different operations on this lattice. The formal supplement checks the algebraic band-rate identity and its hypotheses. [Formal proof and replay](formal/README.md) · [G93 carrier comparison](../G93/G93_result.md)

## Finite dose and a strictly local control

For the broad θ=0.2, v=0.8 packet at g=0.03, the uniform visit tag gave F=−0.737394−0.675463i and unit visibility. The mass tag gave F=+0.182858−0.982132i and visibility 0.999010. Its spin-conditioned centroids differed by −3.571 sites (centroid for +z minus centroid for −z), whereas those of the uniform visit tag coincided to numerical precision. The independent per-momentum prediction agreed with every finite uniform complex fringe within 9.55×10⁻¹⁵. It propagates both spin-dependent branches before tracing over the packet. The local scorer instead evolved all four spin and rail components on sites. [Frozen finite-dose forecasts](predictions.csv) · [Finite-dose analyzer probabilities, coherences and conditional centroids](readings.csv)

The local control placed both tags only on sites 8 through 24. The θ=0.2 packet started near site zero with a narrower width of 10 sites and had free centroid speed 0.787191. From the untagged evolution, the integrated occupation in the patch was **20.052192 site encounters** per launch over 80 fronts. The same patch's summed signed rail σ_x expectation was **11.806416**. Their measured weak rates per front were 0.250652 and 0.147580. Thus even an identical local support does not force a material-response tag to measure the local occupancy. Removing the patch gave zero response for both mechanisms. [T27 occupancy-clock context](../T27/T27_result.md)

The patch forecast expands the fringe to second order: F₂=1−igκ₁−g²κ₂/2, with κ₁=Σ⟨A_n⟩ and κ₂=||ΣA_nψ₀||² for the interaction-picture insertion A_n. In the overlap of the two spin branches, the two ordered products contain 2N factors with generators of norm at most 1/2. Differentiating distributes three derivatives among those factors; unitarity bounds the third derivative by N³. This gives a finite remainder (N|g|)³/6. At g=0.0001 the two observed complex residuals were 1.61×10⁻⁹ and 4.65×10⁻¹⁰ against a bound of 8.54×10⁻⁸. At g=0.03 the bound is 2.304 and gives little constraint; the actual complex residuals were 0.04263 and 0.01209. The strong patch check is not evidence of a precise quadratic approximation.

All **407 checks** passed. The result concerns which Hamiltonian term a rest-calibrated spin samples in this static homogeneous lattice model. A spin-coupled phase readout is operational here, but neither tag is a self-contained moving clock. The decoder uses separate preparation, phase reference, calibrated dose, supplied front count and a joint ensemble measurement. No gravitational coupling or observer-independent interval is derived. [Checks](checks.csv) · [Frozen protocol](T31_protocol.md) · [Replay](README.md)
