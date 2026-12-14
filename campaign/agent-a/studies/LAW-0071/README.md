# LAW-0071 · A field that recoils against its source

[Registration #216](https://github.com/prabhatg/no-time-physics/issues/216) · [Protocol and equations frozen](https://github.com/prabhatg/no-time-physics/commit/542607a0679f9f58bd4d174b20f2922b7f4fd142) · [First-signal forecasts and full forecast hashes](https://github.com/prabhatg/no-time-physics/commit/9536e9e6cbac1540f540fbc477b5549f4e96e1b7) · [LAW-0070 predecessor](../LAW-0070/README.md)

**The registered test passed.** Propagating packets carried energy and signed angular momentum away from a rotating source, interacted with a free terminal rotor, and recoiled against the source when they returned. The forecast used local event dependencies and exact rational arithmetic. A separately indexed evaluator reflected velocities about the center of inertia. The public first-signal predictions and the full forecast hash preceded the target reveal.

| Registered check | Result |
| --- | ---: |
| Both clocks and signed reciprocal angles through every recorded tap sample | 20,224/20,224 exact |
| Complete cuts conserving energy and angular momentum | 1,264/1,264 exact |
| Causal onsets, first load responses and source recoil | 64/64 exact |
| Identical outcomes under reversed record order | 64/64 |
| Equal-energy, opposite-momentum echoes and opposite extra recoil | 24/24 load pairs |
| Current polarity mirrors and zero-source controls | 8/8 each |
| Identity and open-guide rivals rejected on source launch or return | 56/56 nonzero cases each |

All 64 early source histories agreed with the open-guide expression until the first return. In all 24 load pairs, both near-tap clocks, the first echo's packet energy, and the even optical angle were exactly matched. The reciprocal optical contrast and the source correction around the open-guide forecast reversed sign.

![Matched reflection and delayed source recoil](echo.svg)

## The local scattering rule and its independent check

Let rotor `I` carry angular momentum `J` and the incoming guide cell `z` carry momentum `p`. Both inertias are positive. The update `(J,p) → (J−d,p+d)` conserves angular momentum by construction. Multiply the change of `J²/(2I)+p²/(2z)` by `2Iz` to obtain

```text
d [(I+z)d − 2(zJ−Ip)].
```

The branch `d=0` admits an identity interaction, even for mismatched incoming velocities. The supplied elastic rule reverses the relative velocity and selects `d=2(zJ−Ip)/(I+z)`. The exact predictor uses the impulse. The separate reference computes the weighted center `(J+p)/(I+z)` and reflects the two velocities about it. Guide relays forward the outgoing packet to the next link with its existing momentum and energy. They consume their predecessors within a closed prepare/scatter/relay apparatus. A complete cut includes every packet and both rotors.

For source momentum `J0`, the first launched packet carries `Q=2zJ0/(I+z)`. A resting terminal with inertia `M` reflects `R=(z−M)Q/(z+M)`. Reciprocal loads `M` and `z²/M` give opposite `R` and equal kinetic energy `R²/(2z)`. After the initial launch, the first load reaction occurs at witness rank `L+1` and the first source reaction to that reflection at `2L+1`. Only the ordinal witness graph supplies these ranks. The open-guide continuation leaves the incident echo at zero, so the extra source momentum at first return is `2IR/(I+z)`.

For the pair `954110ded8b2` and `d7d15c443348`, both sources started at −11 with source inertia 8, cell inertia 5, and a guide of three cells. Loads 20 and 5/4 returned momenta +66/13 and −66/13 with the same energy 2178/845. The first source recoil, at rank 7, shifted the two source momenta by +1056/169 and −1056/169 around the open-guide value. The signed difference came from the same field inventory that entered the rotor update.

## Clock and angle identification

The meter model reuses the fixed normalization and gains from LAW-0070. The two clock deltas depend on packet energy in this fixture. The signed angle pair has a common energy term and opposite terms linear in the packet momentum. For the matched loads, either clock alone, both clocks together, and the energy-only angular combination give identical first-echo observations. The reciprocal half-difference separates every pair. Records from a source-side monitor before the echo could arrive were also exactly matched. The polarity controls reverse every linear momentum while preserving the quadratic energy and both clock traces.

The field here is a supported torsional graph with a supplied length, cell inertia, elastic scattering premise, and passive meters. The outgoing wave carries its own dynamical budget and transfers it back through the identical local update. The graph geometry and the meter conversion remain inputs. For physical context on a material torsional guide, see [A Vibrational Black Hole for Torsional Waves Propagating through a Rod with a Variable Cross Section](https://doi.org/10.1134/S1063771025600317).

## Post-score constraint on a branched field

A separate exact check asks what the same conservation laws determine once a rotor can couple to two equal-inertia arms. Both maps below preserve the sum and sum of squares of the three momenta. Both are time-reversible involutions and commute with relabeling the two arms.

```text
              [−1   2   2]                      [−1   2   2]
    Tkeep =   [ 2   2  −1] / 3        Tflip =   [ 2  −1   2] / 3
              [ 2  −1   2]                      [ 2   2  −1]
```

For input (9,3,0) the source recoils to −1 in both. The two arms carry (8,5) or (5,8). The maps differ on the arm-antisymmetric mode. Thus a complete ledger, recoil measurement, and reversal symmetry still leave a physical ambiguity in how an interacting field distributes angular momentum across branches. A stronger next test needs a microscopic interaction or an explicit field action whose local conditions fix that mode, then uses an independently instrumented fork to try to falsify the prediction.

| Area | Evidence or premise in this checkpoint | Open discriminating measurement |
| --- | --- | --- |
| Mechanics | Exact angular-momentum and energy exchange with finite rotors | Structural recoil and losses in a material apparatus |
| Relativity | Graph dependency order and a supplied optical coupling | Invariance of the recoil and propagation predictions across frames |
| Quantum matter and measurement | Legacy calibrated Ramsey and decay maps | Predict finite trial data from probe dynamics |
| Electromagnetism | Prescribed reciprocal optical readout | Polarized wave scattering with a momentum ledger |
| Strong interactions | No domain-specific coupling in this run | Identify a conserved carrier in a model of a bound system |
| Weak interactions | Synthetic decay used as an energy readout | Transfer the calibration across independently modeled decay channels |
| Statistical and many-body physics | Deterministic field and rotor trajectories | Forecast fluctuations through a many-mode junction |
| Condensed matter | Supported torsional guide as the material analogue | Independent measurement of arm-resolved reflection and transmission |
| Fluids | Closed-passive field analogy only | Torque and energy transport when pressure is dynamical |
| Plasma | No charge or plasma dynamics in this run | Separate dispersion from an independent momentum measurement |
| Gravity | Local joint field/source bookkeeping | Derive the interaction and probe coupling from a dynamical spacetime model |
| Astrophysics | No measured source in this run | An independently specified source and a field-sensitive observable |
| Cosmology | Fixed finite graph | Conservation and probe transfer as the graph changes |

## Formal checks and replay

Lean 4.19.0 checked momentum conservation, the equal-inertia swap, sign-even energy, reciprocal optical separation, opposite recoil and graph-delay lemmas. Z3 4.13.3.0 checked the energy identity, uniqueness of the nonzero impulse, the conservation-compatible identity branch, and reciprocal-load reflection. The post-score fork obstruction has a concrete Lean witness and general conservation and reversibility checks in Z3. The holdout used synthetic generated targets and process separation with no outside custodian.

Verify the replay package checksum, extract, and run `bash LAW-0071/verify.sh` with Python 3.12.16, Matplotlib 3.10.8, Lean 4.19.0 and the system `libz3`. Set `LEAN` to the Lean executable if needed. The public package contains source, hashes, a first-signal register and aggregate results. Replay regenerates the exact issued apparatus, target data, full predictions and score and checks all committed hashes. [Replay package](../../archives/LAW-0071-replay.zip) · [Checksum](../../archives/LAW-0071-replay.sha256)
