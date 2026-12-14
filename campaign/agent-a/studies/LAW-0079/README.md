# LAW-0079 · Does a finite battery force a common clock phase?

[Issue #232](https://github.com/prabhatg/no-time-physics/issues/232) · [Previous detector study](../LAW-0078/README.md) · [Replay archive](../../archives/LAW-0079-replay.zip) · [Checksum](../../archives/LAW-0079-replay.sha256) · [Next proposal and physics review](next.md)

**No, within this event model.** On 24 matched pairs, a finite battery had identical final charge probabilities, identical energy and recoil distributions and identical unit-gap clock A readings. The double-gap clock B distinguished all 24. Knowing both individual scattering records recovered B. Keeping only their accumulated phase lost information.

A second test found a condition that does force agreement. Two coherent order comparisons can certify that a converter sees no difference between carrying two small excitations and one large one, even if the device has inaccessible memory. To transfer that equality to *separately operated* clocks, the two small excitations must also propagate independently. A joint phase can defeat that inference.

These are synthetic finite quantum calculations. The readings are relational interference observables after reunion. The individual memories have no absolute phase signal. The experiment supplies the local scattering and charge rules. It derives neither a universal clock law nor a unit of time.

![Matched clock separation and bounds on channel disturbance](battery.svg)

The left panel groups the six load pairs by magnitude. Each point represents two signs and two materials. The right panel compares the interval inferred from two coherent tests with the independently calculated loss. The last two channels attain opposite endpoints for the same two records.

## What was frozen

| Stage | Before scoring | Outcome |
| --- | --- | --- |
| [Battery and field protocol](protocol.md) | [Registration](https://github.com/prabhatg/no-time-physics/commit/0828a65cc927ec08d3c64b10dd89c35e06907351) · [Prediction and benchmark hashes](https://github.com/prabhatg/no-time-physics/commit/269d6512380411a0bbaa50a3952700a801fa00e2) | [Score](score.json). 48 primary routes, 48 reciprocal controls and 6 cancellations passed the local forecast. The universal phase relation passed 0/48 primary routes. |
| [Conversion protocol](conversion.md) | [Registration after primary score](https://github.com/prabhatg/no-time-physics/commit/c57b74d895f64f5ceccb4b6571a405b58bfe3659) · [Frozen bounds and predictions](https://github.com/prabhatg/no-time-physics/commit/82eed9daa08b2d5c4108acc6d1c235174c84726a) | [Score](conversion.json). 20/20 channels inside the bounds. Six factorized transfers succeeded, six context-dependent transfers failed as predicted. |

Both sets are enumerated without random sampling. They use separate synthetic forecast and evaluation code. They have no independent human custodian or real detector data. Related variants are correlated. No significance is assigned to the number of program rows.

## A definite-energy source, carrier and memory

In units of 1/8 a battery starts at 40 with five available levels. Two unit rails and one double rail launch coherently. A launch of size n transfers 10n from the source into a 9n carrier and n of source recoil. The carrier's port controls the next allowed local event. The source rotates between energy-matched alternatives and the two contacts scatter elastically. A splitter sends it to a matched memory or back to a return port. There is no continuous free advance between events. Angular phases are in radians with ℏ=1.

| Terminal alternative | Source recoil | Receiver or reflector recoil | Return recoil | Stored internal energy | Net momentum |
| --- | ---: | ---: | ---: | ---: | ---: |
| No launch | 0 | 0 | 0 | 0 | 0 |
| Success | n | n | 0 | 8n | 0 |
| Reflection | n | 4n | n | 4n | 0 |

Each recoil mass is 4n. An impulse of magnitude n costs n ledger units and 2n costs 4n. The incoming and reflected carrier modes with different energies are part of the apparatus. The [event evaluator](issuer.py) checks branch energy, momentum, allowed battery levels, kinetic costs and normalization at each cut in two legal orders of disjoint operations. The zero-launch control stays at full charge with no deposited energy. Latches are carried port labels. Gates are given energy-conserving scattering maps, with no independent pulse generator, reset, heat loss or transient gate Hamiltonian modeled. No microscopic construction of these maps is claimed.

The final probabilities for increasing battery charge from 0 to 40 are (0.262144, 0.294912, 0.230400, 0.165888, 0.046656). The mean debit is 25.6. Unconditional reflection probabilities per rail are 0.094675 and 0.2304 in the two materials. There is also a 0.36 no-launch probability per rail. In the two materials the mean successful internal energies are 17.45041 and 13.10720, with the remainder in return memory and recoil.

Charge is initially sharp. A gap in one isolated clock requires distinct energy records in the complementary system. The orthogonal supports and memories erase all off-diagonal terms in the local reduced clock and battery states. The complex signal C_j=2 Σ_o ψ(S,o)ψ(N,o)* instead compares branches while jointly recombining the complementary charge and recoil records. Each comparison acts within the fixed total energy and momentum sector. It requires a coherent apparatus with access to the returned records. The clock contrast is at least 0.768. The ideal joint analyzer, splitter phases, support return and state preparation are assumed resources. The calculated readout uses ensemble expectations.

## Why identical A can hide different B

The evaluator solves out−in=i n u(out+in) directly as two real equations. The [predictor](forecast.py) sees only local unit-line records z and the splitter amplitudes. It recovers u=Im(z)/(1+Re(z)) and forms the transfer

~~~
z(n,u) = (1+i n u)/(1−i n u).
~~~

The unit example u=1/8 sets the declared sign and scale convention, with no fitted parameter. It is a shared input, not an independent calibration experiment. The linear dependence of the boundary load on n is a supplied constitutive assumption. At n=1 a single load (a+b)/(1−ab) exactly reproduces the two loads a,b in sequence. At n=2 the corresponding denominator becomes 1−4ab. The two routes therefore split. A rival that transports the double excitation as two independent unit loads has exactly the same unit calibration and energy balance.

| Observable | Result |
| --- | ---: |
| Max error of complex clock forecasts | 4.97 × 10⁻¹⁶ |
| Largest primary energy or momentum mean error | 1.43 × 10⁻¹⁴ |
| B separation at matched A and charge, unit-phasor distance | 0.047859–0.292592 |
| Error of the universal product Z_B=Z_A₁ Z_A₂ | 0.018451–0.453289 |
| Dark probability on balanced equal-cost alternatives | 0.0000851–0.051368 |
| Minimum change to C_B under an extra 1/8-rad terminal phase | 0.09594 |

The equality tolerance was 0.001 on the unit circle. Reciprocal records conjugated both phasors. Opposite contact pairs canceled exactly. Both SSN and NNS leave charge 20. The dark probability refers to balanced interference after matching their amplitudes, with support recombination. It is conditional, not a raw rate per launch. A common addition s to both small phases and 2s to the large phase cancels from this comparison. It cannot identify an absolute origin. The experiment predicts scattering records without durations or a scheduler index. The supplied sequence and contact phases can encode physical history. A clock period, unwrapping rule and independent distance have not been obtained.

## Which energy does the battery select?

On four fresh LAW-0077 arrays, a separate three-level absorber was assigned the corrected energies f=sin θ/δ at the lowest and highest visible electric lines. The calibrated phase-generator rival matches the low line, then exceeds the upper battery level by 0.0008404–0.0009301. The maximum discrepancy between independent calculations was 3.22 × 10⁻¹¹ against 10⁻¹⁰. The equal-weight two-line packet swaps completely into the matched bank. For the rival a cyclic controller cannot hide the high-line mismatch. A controller retaining the excess must store half the detuning on average, conditional energy changes being 0 or the full detuning.

This is a global mode-selective control with stipulated levels. It illustrates how an independently known spectrum could discriminate energy laws. It does not pick a physical law empirically or turn the transport rails into a derivation from the Maxwell field.

## What can force a common phase?

At reunion label the energy-degenerate alternatives SSN and NNS by a qubit. Write the transport isometry into that qubit and any memory as V=Σ_P P⊗|e_P⟩ for P in I,X,Y,Z. The squared norms w,x,y,z sum to one by Pauli orthogonality and isometry. No orthogonality of the memory vectors is required. Use a maximally entangled reference and coherently compare a converter before and after V. The antisymmetric flag amplitude is half the difference of the two orders. The same environmental realization and phase convention must be available on both paths.

The Pauli terms anticommuting with the chosen converter survive at the dark output. Orthogonality on the reference gives

~~~
p_X = y + z,    p_Z = x + y,    p_Y = x + z
loss = 1 − entanglement fidelity = x + y + z
max(p_X,p_Z) ≤ loss ≤ min(1,p_X+p_Z)
loss = (p_X+p_Y+p_Z)/2 .
~~~

Every permitted loss L in the interval is attained by a Pauli mixture with weights (1−L,L−p_X,p_X+p_Z−L,L−p_Z). Two exact zeros force V=I⊗|e_I⟩. Equivalently, commuting coherently with Z eliminates the two off-diagonal environment blocks and commuting with X equates the two diagonal ones. In the pure diagonal case a swap test gives the squared pair-to-B phasor distance divided by four.

The [network simulation](conversion.py) and [inference](infer.py) agreed on all 20 channels. The third test recovered the loss within 6.67 × 10⁻¹⁶. Merely comparing output channels after discarding order information accepted eight devices, seven with nonzero loss. Uniform Pauli scrambling passed that ordinary test with loss 0.75. Two devices had p_X=p_Z=0.25 and losses 0.25 and 0.50, establishing sharpness at both ends.

**The missing assumption is independent propagation.** If the pair response factors, exact coherent order agreement implies Z_B=Z_A₁ Z_A₂. With the same property on successive charge sectors, induction gives Z_n=Z₁ⁿ. The exponent labels conserved charge, with no tick count. In six counterexamples an extra pair phase z(1,1/5) occurs only when the two small excitations are present together. Both order tests still vanish, while the isolated-clock forecast misses by 0.392232. These examples were constructed to test logical sufficiency. They do not establish that nature selects a converter symmetry. A useful error budget for unit-modulus diagonal responses is

~~~
|Z_B−Z_A₁ Z_A₂| ≤ 2√p_X + |Z_pair−Z_A₁ Z_A₂|.
~~~

The second term needs an independent intervention. See the [next proposal](next.md).

## Verification and reproduction

[Lean](Battery.lean) checks 23 theorems including the finite ledger, complementary-state distinction, exact rational matched routes and cancellations by kernel reduction, conditional isometry rigidity, the charge ladder, sharp bounds and contextual failure. Integer and natural-number statements clear denominators where applicable. [Z3](battery.smt2) returns 13 unsatisfiable real counterexample queries and three satisfiable ambiguity controls. An initial incremental solver run stalled. The replay uses the nonlinear real tactic explicitly. The isometry expansion and translation from physical observables to algebraic hypotheses are analytical. Numerical field and channel calculations are floating point. The proof scripts do not certify the whole simulator or the physical assumptions.

Extract [the archive](../../archives/LAW-0079-replay.zip), enter LAW-0079, run `sha256sum -c MANIFEST.sha256` and `bash verify.sh`. Reference environment is Python 3.12.16, NumPy 2.3.5, OpenBLAS 0.3.30 single thread, Matplotlib 3.10.8, Lean 4.19.0 and libz3 4.13.3.0. Floating byte hashes can depend on platform. The replay regenerates both registered datasets. In routes.csv four rows per pair give the two primary and two reciprocal paths, followed by six cancellations. The three real and three imaginary columns are the relational signals in A₁,A₂,B order. NPZ branch order is lexicographic N,S,R on each rail. The ledger columns follow the port table in issuer.py. channels.csv follows the device order of conversion.md, with measured flag probabilities, inferred bounds, predicted and actual loss and ordinary order residuals.
