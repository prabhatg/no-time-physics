# LAW-0117 • How much can a clock learn from returning light?

**Two devices sent momentum in opposite directions while producing the same 46 digital records.** The observer kept both clock readings at launch and return, the arm, sequence number, packet energy, launch impulse and measured return energy. Even a decoder given the entire record must give the same answer in both runs.

This is a finite-resolution counterexample in a mechanical and wave simulation. It limits an inference from local records. It leaves open whether time is fundamental.

[Physical model and equations](theory.md) · [Formal results and replay](replay.md) · [Next test](next.md)

![The outer echoes agree. Two interior echoes distinguish a five-frequency grid, but a close pair has opposite momentum with no differing recorded fields.](summary.png)

## What changed since LAW-0116?

In [LAW-0116](../LAW-0116/README.md) the tips followed prescribed sinusoids. A loop of two echo delays distinguished opposite momentum even when two integrated clock totals agreed. Here the source starts at rest. A local release loads springs from a finite reservoir. Masses, an attached gauge, reflected packets and a delayed wave field then exchange momentum. Each return triggers its successor on that arm. There is no prescribed sinusoidal phase. The simulator still supplies an initial state, a time parameter, an arm geometry and a light speed.

Two pairs of internal masses provide the challenge. On each side the near and far mass receive opposite spring loads. Their forces can cancel at the hub even though their different positions matter to the outgoing wave. Changing the relative frequencies changes how these waves interfere.

## Three tests and a reversal

| Test | Result | What it establishes |
|---|---|---|
| Visible release on just one side | Each clock's echo polygon got 11/11 held-out signs right. The first round-trip difference also got 11/11. | The full loop offered no advantage over that simple baseline here. The threshold-crossing reader had zero calibration and abstained on all 11. |
| Internal modes active, same visible launch | Each duration reader got 4/8 right. Four swapped pairs had matching 44-return records and opposite signs. | Neither a more elaborate decoder nor a second clock can restore missing information from these records. |
| One extra probe on each side, five possible frequencies | A separate normal-mode calculation got 40/40 signs right across 20 ordered pairs and two launch orders. | The new readings constrain the two hidden frequencies on this grid. Withholding either interior return admits opposite-sign matches. |
| Two extra probes, ten much closer launches | The same estimator got 7/10 signs right. One pair matched across all 414 recorded integers. | The grid success does not extend to arbitrary frequencies. Two other errors occurred even though a field in the record differed. |

The first two rows follow the [primary design](protocol.md). A single right interior displacement reading separated each primary pair, but the threshold calibrated on .65 and .85 classified all four .55 and .95 runs backwards. This motivated a [separate 40-case test](extension.md), followed by a [close-frequency test](close.md) designed after inspecting the independent model. Both designs were saved before their coupled simulations. These are deterministic challenges, not statistical samples of nature.

### The strongest counterexample

Each run starts with the right arm and 0.000181740802 units of mechanical preparation work. A and B count at different rates. B is also sensitive to strain. At each first outer return the hub sends one extra packet to the nearer internal mass on that side. The receiver measures the following values.

| Observable | Right .9479, left .9481 | Right .9481, left .9479 |
|---|---:|---:|
| Right interior round trip, A ticks | 21,237 | 21,237 |
| Left interior round trip, A ticks | 21,408 | 21,408 |
| Right interior round trip, B ticks | 6,372 | 6,372 |
| Left interior round trip, B ticks | 6,424 | 6,424 |
| Return energies, right and left, in 10⁻¹¹ units | 984, 988 | 984, 988 |
| Outgoing axial impulse through the cuts by time 48 | +2.74207 × 10⁻¹³ | −2.74230 × 10⁻¹³ |
| Predicted impulse from the counts | −6.40277 × 10⁻¹³ | −6.40277 × 10⁻¹³ |

The impulse is a hidden evaluation target. It is measured by integrating the outgoing wave energy weighted by direction. The moving apparatus also balances momentum still in the lines. All times and momenta use model units. [All records](nearRecords.csv) · [Analog values](nearRaw.csv) · [Flux, energy and resolution](near.csv) · [All five comparisons](challenge.csv).

The match survives three numerical resolutions. The continuous readings differ. A −.1 count bias change separates this pair while a +.1 change preserves it. In a retrospective check doubling the clock rates in the recorded analog data separates this pair but produces a collision at .942. At four times the rates none of the ten runs with opposite signs share a record. This changes digitization with the same trajectories, without altering the trigger. Resolution is part of the instrument, and a finite grid never certifies all continuous inputs.

## What the proof adds

- **Identical readings.** Lean proves that any deterministic function of identical records must fail on one of two opposite labels. For equiprobable cases and independent randomness the mean success rate is at most one half, even with an arbitrarily long shared list of random choices.
- **A sharp error limit for the 40-case grid.** Given launch order and only the two interior round-trip counts from A, every opposite-sign pair differs by at least 153 ticks on some arm. Up to 76 integer ticks of error per duration preserve separability. At 77 ticks a common observation is possible. This guarantees existence of a decoder on that table. It does not guarantee that the normal-mode formula tolerates all such errors.
- **A restricted minimum.** Four fixed thresholds shared between the two arms suffice for a lookup on those exact durations. Z3 excludes zero through three in that class. Lean checks the four-threshold construction and both 100-pair separation tables. These thresholds were selected after the run. A comparator still requires a local duration reference.

## What this says about time and distance

All 20 frequency assignments with a given first arm produced the same sequence of return labels. Duration counts carried information that this sequence did not. A timed model given only the same digital readings shares the same ambiguity. This does not distinguish fundamental time from a richer event theory that also explains the clock counts.

The resting specimen gave mean half-round-trip length 1 for each clock. Individual A readings spanned .9999875 to 1.0000125. B always reported 1 on the resting specimen. This calibrates ranging against the supplied distance and propagation speed. B uses the same proper-time factor as A, so agreement at rest is partly imposed.

## Cross-sector assessment

| Area | Evidence or input | Next way to break the result |
|---|---|---|
| Mechanics, waves, condensed matter | Chains, hidden modes, gauge reaction and a finite work reservoir | Let stresses propagate through resolved elastic material |
| Optics, electromagnetism | Null packets with finite energy and Doppler recoil. Ideal reflection and tagging | Resolve bandwidth, mirror compliance and detector noise |
| Special relativity, atomic and molecular clocks | Kinematic proper time and an assumed strain-dependent frequency. Newtonian mechanics | Derive both gaps and recoil from a common relativistic action |
| Gravitation, general relativity, astrophysics | Linear stress-inspired angular weights and delayed passive lines | Include preparation stress, the field constraints and nonlinear momentum balance |
| Quantum information, statistical mechanics, thermodynamics | Finite classical records, reversible battery, conditional quantum noise estimate | Measure coherence, timing cost and memory reset with the same action scale |
| Fluids and plasmas | No hydrodynamic or magnetic dynamics | Test pressure or magnetic modes that leave both mirrors quiet |
| Particle, nuclear, strong and weak interactions | No microscopic binding model | Compare equal-work loads with different binding fractions |
| Cosmology | No expanding background | Test a varying propagation law with a second distance reference |

The strongest outstanding test is to let the hub decide when it has enough information using only local events. [LAW-0118](next.md) proposes an adaptive interrogation with a finite work budget, real missed packets and a stop rule that permits an explicit unknown result. No T/G numbers assigned. Manuscript on hold.
