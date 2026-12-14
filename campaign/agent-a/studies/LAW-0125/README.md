# LAW-0125 · Can a forecast drive a motor before the forecast is erased?

**Yes, in a finite reversible model.** A local prediction sets a switch. A later comparison can release a quantum from a charged load. A separate receiver turns that excitation into opposite angular momenta. The motor has no access to the prediction, the target or a clock. It must give the energy back before the returning carrier can undo the switch.

**The stake supplies the energy.** Prediction changes the chance that a surplus is available to the motor. It creates no energy and guarantees no permanent record. The strongest result is a reversible action before reset. The model has zero mean power in a stationary state.

[Protocol](protocol.md) · [Hamiltonian and ordering proof](theory.md) · [Calibration theorem](calibration.md) · [Finite-window bounds](transport.md) · [Physical scope](physics.md) · [Reviews](review.md) · [Replay](replay.md) · [Next experiment](next.md)

## What changes with the forecast?

The load and stake each start with four energy units. Four sign comparisons move one unit each way depending on whether a switch was correct. The load can give one unit to the motor only when it finishes above its starting level. That requires three or four correct signs. A mobile carrier delivers the energy to the receiver, which spins a pair of rotors in opposite directions. The entire device evolves under one static Hamiltonian with finite reflecting ends.

| Four independent forecasts | Surplus available | Motor energized, dephased ensemble |
|---|---:|---:|
| Copy the calibrated sign | 55.522% | **27.761%** |
| Constant or independent random direction | 31.250% | **15.625%** |
| Reverse the calibrated sign | 13.070% | 6.535% |

The increase is **12.136 percentage points** over blind operation. Every launch counts. These are theoretical ensemble weights, not measured firing frequencies. Energy dephasing retains all coherences within each energy level and averages over distinct energies. At every parameter where motor occupancy is positive, the copy-to-blind ratio is 1.777 under the matched transport assumptions. The calculation never selects a time of peak performance.

![Calibration and rail delay in the closed motor](motor.png)

The left panel uses [count distributions](counts.csv). The right panel uses a 50-site rail and [diagnostic evolution](motion.csv). All three connected mirrors have exactly one-half long-run motor occupation among eligible inputs, yet the waiting behavior differs substantially.

## What can make the answer fail?

- **Hidden correlations.** At four forecasts a source matching every pair of sign records can lower motor occupation to 15.122%, below blind guessing. With independent comparator noise and the original single-word calibration the stricter floor is 21.948%. For every even count from six onward, pairwise independent successes at the specified accuracy alone suffice to beat an independent fair blind control on the ideal rail.
- **A slow or asymmetric receiver.** On a uniform rail, every sufficiently long interval has a nonvanishing mean opportunity. Alternating links can delay appreciable action exponentially. A tiny end perturbation can suppress even the limiting response.
- **An unmeasured extra channel.** A receiver sensitive to a hidden carrier polarization can reject an energetic carrier. A second battery can power the same rotor without drawing the claimed unit from the load. Verify both stores, carrier state and signed rotor motion together.

## Accounting for failures

For a three-link charged flight the dephased status probabilities per 100 preparations are below. The error case uses 10% failed launch and independent 5% selector errors. The final read can then miss or misreport an energized rotor.

| Mutually exclusive status | Ideal | Error case |
|---|---:|---:|
| Failed preparation | 0 | 10.000 |
| In the comparison region | 63.763 | 58.615 |
| At a blocked end | 3.033 | 2.887 |
| Surplus at the emitter | 1.089 | 0.934 |
| Excitation in transit | 4.355 | 3.737 |
| Rotors energized | 27.761 | 23.826 |

Of the 23.826 energized error-case preparations, the expected sign is reported on 18.108, the opposite on 0.953 and nothing on 4.765. [Full ledger](ledger.csv). Region counts include returning amplitude. Individual first arrivals, missed earlier passages, repeated emissions and revocations are not independently recorded. Resolving them would change the apparatus.

## Why this matters for unification

The proposed mechanism connects quantum phase calibration, stored energy, causal order, transport and a signed mechanical action. The same transfer can source independently calibrated magnetic and weak-gravity probes under additional field laws. The mirror and programmed order are physical assumptions. A spatial program replaces a runtime clock input, while the standard dynamical description still uses time. This establishes neither a universal interaction law nor emergent time.

The next test removes the protected return path by letting an independent load change the rotor state. Can a physical operation leave a useful trace before the resulting backreaction destroys the forecast advantage? No T/G reassignment, observations or manuscript changes.
