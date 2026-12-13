# LAW-0111 • Can a clock keep its force and still be read?

**One material coupling fails.** In this model, making the clock exert almost its full force leaves very little ability to turn the clock state for measurement. A second coupling can recover the signal. It needs a phase reference, and one small error in that reference defeats our accuracy target.

[Mechanism and bounds](mechanism.md) · [Reproduction and proofs](replay.md) · [Next test](next.md)

![Force and transition ceilings, correlation controls, pulse timing and orbital loss, gravity comparison](summary.png)

## What the calculation predicts

Two spatially extended quantum clocks sit on a line with spring-loaded end masses. Their states exert forces on the line. Each meter uses a finite ladder of energy levels to exchange excitations with its clock. We compare four combinations of local settings. The score S adds the first three correlations and subtracts the fourth. We require S above 2.2, an advantage of .2 over rival channels and fewer than 10 unwanted orbital excitations per 100,000 trials in expectation. The 2.2 target is a design choice. The familiar local bound of two requires conditions including independent settings. These simulations supply no experimental Bell test.

At the reduced gap, a single calibration predicts both forces to within the design tolerance. The two materials have different orbital overlaps, .99838 and .97354. A force that distinguishes the two rails produces transition elements only .00000998 and .00000974 in units of the bare coupling. Even for an arbitrary initial state the ideal single-port exchange under the action cap has S below 2.0047 for diagonal fraction at least .9999. The simulated value is near zero. This rules out a class of readouts under a specified budget. It does not rule out all single-material devices.

The extra coupling changes the hopping between rails. With it, a resonant, energy-conserving idealization gives **2.23040**. The finite ladders matter. One level gives zero, five give 1.86563, and seventeen give 2.37652. With nine levels and the hot line the resonant prediction is 2.22428. The result depends on preparing coherent local ladders. A complete loss of their relative phases removes the useful signal.

## A harder test of the detector

The next calculation lets the detector drive unwanted transitions. Every trial contributes, including excited orbitals and imperfect returns. At equal proper pulse lengths of 5.2 a smooth pulse missed the leakage limit. Only the second outer setting failed. We then supplied a common exterior duration of 7.5 and used the ground-state metric to prescribe two different local durations, 5.19415 and 6.45174. The absolute pulse area stayed fixed. The outer clock had longer to complete its rotation.

| Full readout | S | Worst orbital loss per 100,000 | Latest finish in exterior units |
|---|---:|---:|---:|
| Square, equal proper 4 | 2.16164 | 52.96 | 5.78 at baseline |
| Square, equal proper 5.2 | 2.21047 | 61.04 | 7.51 at baseline |
| Smooth, equal proper 5.2 | 2.20775 | 21.02 | 7.521 |
| Smooth, metric timing | **2.20944** | **1.82** | **7.512** |
| Smooth, timing factors swapped | 2.21365 | 21.19 | 9.331 |

The swapped schedule gives the highest score of these three smooth pulses. A score alone would pick the wrong schedule. Its loss and duration both fail. The reference continuum signal arrives no earlier than 7.829 over the modeled sectors. This comparison assumes simultaneous starts in exterior time and a specified signal path. Causal isolation, setting selection and detector extraction have yet to be demonstrated.

The metric schedule gives the four unconditional correlations **.68552, .78452, .45870, −.28071**. At 128 time slices the same schedule gives 1.47483 with independent lines, 1.03639 with a mixture of fixed outer forces, and 1.48140 with gap-scaled coupling. The mixture matches the initial force variance in the diagonal propagation model. The split vacuum uses two copies of the medium. The common projection of the source and field before readout is .995630 at 512 intervals. This conditional free-evolution comparison is not a physical reset of the apparatus.

**A robustness forecast failed.** A +.10 radian phase change on the B ladder gives 2.21269. A −.10 change gives **2.19146**, below target. With −.70 the score is 1.79452. The common phase preparation remains an independent resource. The timing prescription was devised after the equal-duration failure. Its success is evidence for a possible design within these equations, with limited tolerance to preparation error.

## Which physical inputs did the work?

The geometry, time evolution, action unit, finite reference preparation and two drive operators were supplied. The clock gap, spatial overlaps, force derivatives, timing comparison and detector signals follow from them. A shared energy shift cancels between clock and analyzer inside equal-energy blocks. The exterior calculation agrees with that cancellation to better than 10⁻¹⁰ in the resonant score. The unfiltered detector can see coherence across those blocks. At square duration 4, discarding it gives 2.20243 instead of 2.16164. The block description alone can therefore give a false pass.

A separate 3+1 dimensional classical gravity calculation assigns the mean hot line energy .0190494 to an inward or outward scalar packet. Both have the same exterior mass. Over three exterior units the outer clock reads 2.574071 in both cases, while the inner reads 2.063921 outward and 2.056977 inward. Energy alone misses the inner difference .006944. This comparison tests a coarse substitution. We have yet to source the metric with the actual quantum field, meter and controls.

## Physics checkpoint

| Sector | Evidence and scales supplied | Next discriminator |
|---|---|---|
| Mechanics and waves | Compact elastic contacts, .05 end masses and stiffness 1000. | Measure recoil and escaped energy of the outer anchors. |
| Quantum foundations and information | Number-sector phase cancellation, fixed-setting correlations, finite readout. | Randomize the two preparations independently and count every detector result. |
| Atomic, molecular and condensed matter | Two prescribed confining strips produce different transition strengths. | Derive both ports and orbital losses from an independently measured spectrum. |
| Statistical mechanics and thermodynamics | Thermal trace at Θ=80 and memory entropy. | Close a reset cycle and count work and exported heat. |
| Special relativity and optics | Continuum front and proper window test use c=1 and a static metric. | Trigger on recorded local signals with no scheduled simultaneous start. |
| Gravity and general relativity | G=1, static shell matching and separate nonlinear radial evolution. | Compare joint propagation with a distributed source and independent clocks. |
| Electromagnetism and particles | No Maxwell constraints or microscopic origin of the two fields. | Derive gauge-invariant currents and measure radiated energy. |
| Nuclear, strong and weak interactions | No scattering, confinement or decay calculation. | Transfer the same action scale to a specified transition and decay rate. |
| Fluids and plasmas | No collision dynamics or collective screening. | Test pulses at equal energy in a dispersive charged medium. |
| Astrophysics and cosmology | Spherical local clock shift only. | Seek independent redshift and transport predictions before extrapolation. |

The strongest open issue is whether the two meters can establish their phases and triggers using the same physical exchanges that generate the correlations. Time evolution and optical distance are still inputs. No fundamental necessity of time, emergence of distance, laboratory result or unification claim follows. No canonical T/G allocation. [LAW-0112 proposal](next.md).
