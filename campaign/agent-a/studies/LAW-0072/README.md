# LAW-0072 · How a compliant junction selects the branch response

[Registration #218](https://github.com/prabhatg/no-time-physics/issues/218) · [Protocol and formal checks frozen](https://github.com/prabhatg/no-time-physics/commit/825b24649b21e8b185e5239b6974f732612be329) · [Frozen forecasts and exact hashes](https://github.com/prabhatg/no-time-physics/commit/290f0e15f89ee221cf71b097ad5a464d5e4423de) · [LAW-0071 predecessor](../LAW-0071/README.md)

**The registered test passed.** An independently calibrated spring joined two finite hubs. The same local update predicted outgoing momentum, both clocks, both signed optical angles, and delayed release of the hidden arm mode. A modal evaluator scored the separately frozen forecasts.

| Registered check | Result |
| --- | ---: |
| Clock and angle forecasts at all three ports | 9,600/9,600 exact |
| Closed energy and angular-momentum budgets | 800/800 cuts exact |
| Same predictions after reversing record presentation | 80/80 |
| Source and first-echo clock bypasses across soft/stiff junctions | 24/24 pairs |
| Memoryless rival matches first kick, then misses quiet-event echo | 48/48 cases |
| Critical stiffness produces zero first echo, then nonzero return | 8/8 |
| Opposite prestress gives identical clock histories and opposite optical contrasts | 8/8 pairs |
| Zero-excitation controls | 8/8 |

![Matched first reflections and delayed branch release](junction.svg)

## The local mechanism

Let z and z_s be the packet inertias of each arm and the source port. The two hub inertias are I, their incoming momenta are J_L and J_R, and the spring begins each event at relative twist x. A separate static coupon measures spring torque at a specified angle, giving K. The local yoke defines w_s=(w_L+w_R)/2, and both hubs get half the source impulse. The port matching relation is q_i=2 z_i w_i−p_i. The spring advances x by w_L−w_R across one supplied local action pitch. Its midpoint torque applies equal and opposite hub impulses. Hub momentum changes also obey the finite-inertia midpoint relation. These rules give a local 2 × 2 equation in w_L and w_R. The predictor solves that equation using the current incident packet and preceding hub state.

The independent evaluator uses the symmetric and antisymmetric actions

```text
w_s       = (J_L + J_R + p_s + p_L + p_R) / (2 I + 2 z + z_s)
w_L − w_R = 2 (J_L − J_R + p_L − p_R − K x) / (2 I + 2 z + K)
```

The source depends only on the first equation. The branch difference depends on the second, with q_L−q_R=2z(w_L−w_R)−(p_L−p_R). Each port's change of packet energy equals w_i(q_i−p_i). By the yoke relation, source work equals the sum of its two impulse contributions to the hubs. Midpoint spring work transfers exactly into Kx²/2. Spring impulses cancel in the sum of angular momenta. Both balances close at every complete cut, counting incident packets still pending, stored hub and spring inventories, and outgoing packets already delivered.

This is a torsional material analogue with a supplied Hookean law, symmetric yoke, local pitch, and passive clock and optical conversions. The forecaster uses event dependencies and material inventories. The supplied witness chain provides the observation order. The common-action part of the rule is analogous to common-pressure junction scattering with flow balance. [Background on acoustic multiport junctions](https://musicweb.ucsd.edu/~trsmyth/wind/wind_4up.pdf)

## What fixed the ambiguity

On the first interaction from rest, the signed branch-difference reflection coefficient is

```text
α = 4 z / (2 I + 2 z + K) − 1.
```

Stiffer and softer coupons at the same port geometry can have equal |α| and opposite sign. In all 24 pairs the full source trace and arm momentum sum matched exactly. The first arm packet energies and both clock shifts were equal across the pair. The reciprocal optical contrast reversed at both arms. For cases `8a2ff992dafc` and `0e6c242f3f6a`, the source had packet inertia 9, the two arms 21 each, and the hubs 3 each. Stiffnesses 24 and 264/5 returned left-arm momenta +5/6 and −5/6 from the same initial kick. With zero fresh input, their next left-arm momenta were −35/12 and −325/84. The same initial-reflection calibration with no stored state predicted zero on that second interaction.

At K=2(z−I), the first reflection coefficient is zero, yet the differential hub momenta and spring twist retain the pulse. A second interaction with all incident momenta zero can then release an odd pair. At case `4836bb4196fb`, stiffness 36 gave zero outgoing momentum at every port and stored twist 5/21 on the first interaction. On the next it emitted −25/7 to the left and +25/7 to the right. All eight registered critical cases exhibited this delay.

The signed-prestress bypass starts two trials with equal spring energy and opposite twist. The entire source and arm energy/clock traces agree, while the signed arm momentum and reciprocal angle contrasts reverse. That bypass persists through the full history, even though the finite junction is dynamical. The benchmark holds the port conversion fixed and supplies an independent signed angular reference.

In the first-interaction common-action limit with a rigid spring and negligible hub inertia, the odd response is −1. For equal port inertias the resulting map has −1/3 on the diagonal and +2/3 off diagonal, selecting the branch-flipping rule from LAW-0071. In the vanishing-stiffness and vanishing-inertia first-interaction limit the odd response is +1, which gives the other map. With finite compliance there is a history-dependent family between those limits. The physical distinction comes from the local constitutive rule and hidden store. Conservation and source recoil alone leave the branch ambiguity.

## Scope and follow-through

The positive result is conditional on the measured static stiffness and supplied junction architecture. To derive that constitutive input from finer events, the next discrimination can hold measured static stiffness and all port inertias fixed while changing the distribution of internal inertia or higher modes. A one-spring effective model then has a concrete failure condition in the delayed branch spectrum.

| Area | Evidence or input | Next distinguishing observation |
| --- | --- | --- |
| Mechanics | Exact hub, spring and packet work balance | Branch torque through an independently modeled material junction |
| Relativity | Supplied local event pitch and optical normalization | Probe transfer in a transformed apparatus |
| Quantum matter and measurement | Calibrated Ramsey and decay readouts | Finite-count data for both probe mechanisms |
| Electromagnetism | Prescribed signed optical response | Polarized packet scattering at an instrumented junction |
| Strong interactions | No domain-specific interaction in this run | A junction mode in a microscopic bound carrier |
| Weak interactions | Synthetic decay instrument | Transfer of a fixed calibration across measured decay modes |
| Statistical and many-body physics | Exact sum and differential modes | A broadened spectrum from many hidden modes |
| Condensed matter | Measured static fixture for an ideal Hookean spring | Same measured stiffness with a different internal mass distribution |
| Fluids | No fluid-specific dynamics | Vortical branch transport at matched pressure traces |
| Plasma | No plasma dynamics | Separate dispersive mode return from branch recoil |
| Gravity | A field analogue with local energy storage | A causal spacetime field action that predicts the constitutive response |
| Astrophysics | No observed system in this run | An independently measured multipath signal |
| Cosmology | Supplied fixed graph | Constitutive transfer on a dynamical graph |

## Verification and replay

Lean 4.19.0 checked cancellation of the spring impulses in the total, invariance of the source trace under swapping the odd contribution, the signed-energy bypass, and a concrete first-null and second-release witness. Z3 4.13.3.0 returned five contradictions for violations of per-port work, joint midpoint energy balance, parameter invertibility, source invariance, and critical-stiffness cancellation. The synthetic holdout had a separately hashed target file and an independent exact modal implementation, with no empirical data or outside custodian.

Verify the ZIP checksum, extract, and run `bash LAW-0072/verify.sh` with Python 3.12.16, Matplotlib 3.10.8, Lean 4.19.0 and the system `libz3`. Set `LEAN` to the Lean executable if needed. The public package contains source, the frozen first-two-mark register, hashes, and aggregate results. It regenerates the issued inputs, benchmark, forecasts and score and verifies the recorded hashes. [Replay package](../../archives/LAW-0072-replay.zip) · [Checksum](../../archives/LAW-0072-replay.sha256)
