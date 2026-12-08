# T06 · Two clock probes can use the same finite carrier as a phase reference

A particle with one internal excitation left a junction, propagated along two connected arms, and was collected wherever the arms rejoined. One fixed coupling exchanged the excitation with probe A at A sites. Another did the same for B at B sites. With one extra empty site on the lower arm, the collected ensemble gave signed phase readings **+0.181715 for A and +0.119791 for B**. Both were predicted before examining the held-out geometries to exceed 0.02 in magnitude. Neither reader had an arrival timestamp or received a prescribed sequence of pulses.

The two readings are measurable ensemble averages of the phase relationship between each probe and the finite source. They are dimensionless and range from −1 to +1. The probes share one excitation and their two readout operators are incompatible. The results therefore refer to two analyzer settings on repeated preparations. They are not two simultaneous tick counts or measurements of how many seconds the particle traveled.

| Upper / lower arm | Delivered fraction | Probe A excitation | Probe B excitation | A phase reading | B phase reading |
|---|---:|---:|---:|---:|---:|
| AB / BA, reference | 1.000 | 0.16890 | 0.20433 | +0.32108 | +0.32795 |
| AB / B.A, longer lower arm | 1.000 | 0.29105 | 0.25354 | +0.18172 | +0.11979 |
| BA / A.B, swapped | 1.000 | 0.22738 | 0.32433 | +0.09345 | +0.13103 |
| ABA / B.A, repeated contact | 1.000 | 0.26956 | 0.35931 | +0.15317 | +0.01919 |

A dot is a site with no exchange. The rule includes coherent propagation in both directions, reflections and revisits. Inserting the one blank site reduced A's phase reading by 0.13936 and B's by 0.20816. Repeated A gave a small B reading. The prespecified two-probe threshold applied to the longer-arm case only. The complete table includes the blank and single-contact controls. [Readings](readings.csv) · [Figure](T06_reunion.png)

## What the detector measures

Let R extract the three internal amplitudes at the common port, with indices S, A and B. The readout is Q_j = −2 Im ρ[j,S], where ρ is the density matrix of collected excitations. Exchanging the excitation between S and j with an analyzer of fixed coupling phase measures this coherence while conserving total excitation. The real orientation and sign of the couplings and the analyzer are assumed. Only relative phase is accessible. The localized launch is an energy eigenstate of the internal resonant units, but a superposition of energies of the full graph Hamiltonian.

In the generator, K = −iH − κ R†R/2 in the stated units. On the port-visible subspace the integrated density X solves KX + XK† = −|launch><launch| projected onto that subspace. The deposited matrix is κ RXR†. Projection onto the complement measures exactly trapped launch mass. The largest absolute residual in trapped mass across these launches was below 2×10⁻¹⁵. For the independent conventional calculation we propagated the full state with exp(Kt) and integrated the density reaching the port through t = 65,536 in units of ℏ/J. The largest absolute difference over six geometries and all nine unnormalized entries was 1.28×10⁻¹⁴. Both methods implement the same Hamiltonian and detector. This agreement verifies that using a balance equation to eliminate t from the final calculation leaves the measured predictions unchanged. [Raw density matrices](density.csv) · [Checks](checks.csv)

The clock control matters physically. On the longer arm, collecting only the first 7.37% of launches, through t = 2, gave A = +0.46554 and B = +0.63058. Complete collection gave the smaller values above. Forgetting timestamps after applying a time gate does not produce the timestamp-free ensemble. A separate material control copied whether the source still held the excitation into an unread marker after collection. That operation preserved the two excited fractions and erased both source-to-probe readings exactly. Energy populations alone therefore fail to identify the readings. [Collection windows](windows.csv)

## What has been supplied

T05 prescribed when to apply each contact in its event word. T06 supplies static contact zones, and ordinary hopping dynamics determines the amplitudes for reaching them and returning. The same finite carrier provides the phase reference for both probes. The arm geometry, launch state, real coupling signs, relative coupling strength, common internal resonance, ℏ, detector coupling and an ideal irreversible sink remain inputs. The underlying conventional generator uses time. The experiment does not derive a common elapsed interval, a clock rate, distance, relativistic time dilation, or a closed finite detector. G90's home and traveler clocks remain a separate, kinematic result. Neither G90's reunion counts nor T05's contact contrasts are numerical targets for this different apparatus.

The next time test is whether a single inferred interval predicts a second material probe after independent rest calibration on multiple held-out routes. A good discriminator is a pair of routes matched on probe A and separated on probe B. Keep the two excitation fractions and complete signed quadratures, and repeat with a finite reversible receiver to test the assumption of permanent collection. [Frozen protocol](T06_protocol.md) · [Replay](README.md)

For background on quantum relative phase and physical references, see Bartlett, Rudolph and Spekkens, Rev. Mod. Phys. 79, 555 (2007). [Review](https://doi.org/10.1103/RevModPhys.79.555)
