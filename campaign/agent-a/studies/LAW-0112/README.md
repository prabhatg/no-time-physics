# LAW-0112 • Which part of a clock signal has to travel?

**The receiver can make the needed superposition locally from a packet with a fixed number of quanta.** The calculated correlation survives loss of the packet's absolute phase. The clock and its own meter still need a calibrated relative phase. Transmitting that relative phase through a second polarization makes two paths indistinguishable by arrival time yet incompatible with a single correction.

[Physical model and assumptions](mechanism.md) · [Data, proofs and replay](replay.md) · [Next test](next.md)

![Phase ambiguity, detector scores, missed events and timing with timer energy](summary.png)

## The strongest comparison

A source retains four quanta for its local device and sends four toward a remote one. Each device couples its clock to an elastic field shared by the pair. A round-trip radar reading and an acknowledgement control when the two sites act. Each detector has a quantum timer and a memory that can register the result at four neighboring positions. Every missed output counts as +1, and no trials are selected by arrival, return or detection.

With eight orbitals per rail and 128 timer steps, the four unconditional correlations are **.77584, .85649, .49931 and −.23847**. Adding the first three and subtracting the last gives the CHSH score. The design target was 2.2. The usual local bound of two requires independent choices and appropriate causal isolation. These are predictions of a model with supplied settings, a prescribed deadline and a chosen propagation channel. There is no experimental Bell result.

| Four-site memory with continuous detection | S |
|---|---:|
| Send energy and split it locally | **2.37011** |
| Send the split state, undisturbed phase | 2.30984 |
| Send it through a +π/2 plate | .88331 |
| Send it through a −π/2 plate | .72546 |
| Randomize the transmitted relative phase | .80438 |
| Local splitting with independent elastic fields | 1.65710 |

The paired detection probability averaged over settings is **93.60%**. The worst miss rate per active meter is 1.785%, after the transport and arming stages. The worst probability of a detected excitation outside the intended orbitals per active meter is .00219%. These denominators differ. An undetected excitation can remain in an unresolved branch. The local result uses a resonant exchange and a full readout coupling. The relative orientation of those two local operations is supplied. An ordinary packet cannot manufacture phase coherence by itself.

## What failed along the way

1. **Timing does not identify phase.** The two plates leave the received number distribution, energy and delays unchanged. In the initial prescribed-pulse model any fixed correction gives opposite deviations around S=.81377. At least one plate must fail. A separate polarization record can break that ambiguity. Local splitting avoids putting the relative phase through either plate.
2. **A snapshot overstates detector performance.** With finite timers, inspecting the last site at exactly the expected instant gives 2.41011. Connecting a continuous memory only there gives 1.94610. Moving the pulse earlier was predicted to recover the score. It reaches just 2.09606 and also misses the orbital-loss limit.
3. **The distribution of absorption matters.** A free-timer scan motivated a four-site detector. At the same total installed absorption rate the coupled one-site design misses 51.52% per active meter in its worst setting, versus 1.79% with four sites. The latter stores extra information. Erasing the two classical site and sign records locally given the settings costs at least 3.685 times the bath thermal energy under the stated entropy assumptions. An actual reset cycle remains to be built.
4. **Round-trip ranging leaves an ambiguity.** Swapping unequal outward and return delays gives the same radar reading of 8.0625 local units. The required holds are 8.39656 and 7.70837. On the asymmetric route the initial calculation still gives S=2.41505, but every doubly triggered trial misses the specified causal timing margin.

## Held-out comparisons

These rows belong to the initial full, prescribed-pulse instrument. The later detector is a changed design tested at the baseline. The direction, temperature and range forecasts have yet to be repeated with the continuous detector.

| Local preparation | S | At least one trigger missed |
|---|---:|---:|
| Nominal | 2.41615 | 2.970% |
| Reverse direction | 2.41997 | 2.970% |
| Outer transition raised by 25% | 2.40963 | 2.970% |
| Thermal line at Θ=80 | 2.41040 | 2.970% |
| Reference route 35% longer | 2.41042 | 3.989% |

## Timer energy and gravity

Longer timers improve the scheduled snapshot but require more energy above their free ground state. Adding the mean energy of the four 128-step controllers to static shell masses increases the one-way optical delay from 8.96080 to 8.99696. The remaining deadline margin falls from .18164 to .09682. At 512 it is −.14124. This is a sensitivity calculation with a timed meter. It does not demonstrate a universal precision bound.

In a separate 3+1 dimensional radial calculation, packets normalized to the transmitted energies reach the middle radius later than weak test pulses by approximately .00237 outward and .000404 inward. The two directions have different sources, energies and starting radii. This checks the sign and scale of the delay within supplied classical dynamics. No quantum stress tensor couples the apparatus to that calculation.

## What this changes

The previous device used aligned phase ladders and a shifted 33-level source. Here the two states at each occupied site have identical total excitation energy. Absolute source phase cancels. The cost is local exchange, calibrated couplings, a timing record, finite controllers and a dissipative memory. This identifies an alternative preparation. It does not derive the quantum law, gravity, the action unit or time itself. Radar measures an optical delay in the supplied geometry. It gives no independent derivation of distance.

| Domain | Input and evidence | Next decisive measurement |
|---|---|---|
| Mechanics, waves and materials | Recoil, two spatial strips, elastic waves and finite backing. | Measure the actual deformation and momentum deposited in a retained source. |
| Quantum information and foundations | Fixed-number interference, finite pointer jumps and unconditional joint statistics. | Vary the local exchange phase without relabeling outcomes. |
| Atomic, molecular and condensed matter | Different gaps, higher orbitals, loss and hopping profiles. | Derive the preparation selection rule from the same material as the detector. |
| Optics and special relativity | Equal-delay polarization rivals and a continuum signal front with c=1. | Measure group delay, polarization and all shorter paths independently. |
| Gravity and general relativity | G=1, static clock factors and a dynamical classical source. | Include fluctuating stresses of both controllers and reservoir. |
| Statistical mechanics and thermodynamics | Thermal line and record entropy. | Close the energy ledger with dissipative reset and time records. |
| Electromagnetism, particles and fields | Two optical modes modeled, no gauge dynamics derived. | Enforce Maxwell constraints and count source radiation. |
| Nuclear, strong and weak interactions | No new nuclear or particle prediction. | Transfer the action calibration to an independently identified transition. |
| Fluids and plasmas | No collisional transport, screening or turbulence. | Test whether a dispersive medium separates the matched arrivals. |
| Astrophysics and cosmology | Radial packet delay within a cavity only. | Compare propagation in an independently measured mass distribution. |

[LAW-0113](next.md) asks whether one finite source can supply its own deadline, record the outcome and consistently gravitate. No new canonical T/G allocation.
