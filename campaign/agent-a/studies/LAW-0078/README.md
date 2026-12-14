# LAW-0078 · What pays for a quantum clock reading?

[Issue #230](https://github.com/prabhatg/no-time-physics/issues/230) · [Predecessor](../LAW-0077/README.md) · [Replay](../../archives/LAW-0078-replay.zip) · [Checksum](../../archives/LAW-0078-replay.sha256)

**The local records were sufficient for conditional clock transfer. Energy conservation alone did not fix the phase scale.** In 36 synthetic histories, a predictor with no time or step-count input recovered both final quantum coherences from reset-clock readings and local field correlations. Doubling clock A's final phase failed on all 36. The correlations, orientation of phase, gap ratio, and contact law are supplied. The underlying simulator uses an ordered lattice and calibrated rotations.

Closing the work supply produced a second result. A sharp-energy apparatus with just two available terminal energy levels cannot fully absorb a one-quantum local excitation on any of four new strips. The best possible probabilities range from 27.36% to 41.31%, even allowing spatially global operations. One forecast of the required number of levels was wrong. A dark mode gives the exact correction.

![Clock inference and closed absorption](detector.svg)

| Stage | Registration | Frozen forecasts | Result |
| --- | --- | --- | --- |
| [Switched detector](protocol.md) | [Protocol](https://github.com/prabhatg/no-time-physics/commit/2bbb67b268b13e2f06d3ab860508e4804b547d05) | [Code and SHA-256](https://github.com/prabhatg/no-time-physics/commit/4f85d82244efda48c03e9bd25c63297c18c97489) | 216/216 runs passed, 36/36 paired clock predictions passed |
| [Closed absorption](absorption.md) | [Follow-up after primary scoring](https://github.com/prabhatg/no-time-physics/commit/3488c6aec02d7da82109be6c2886ce050b11ffd4) | [Four predictions](https://github.com/prabhatg/no-time-physics/commit/e5f55491c84583631f9748f0c22b2ebb65ba1de6) | 4/4 probability ceilings matched, 3/4 exact counts matched |

The cases are deterministic, correlated synthetic comparisons with separate forecast and benchmark programs. The freezes precede the corresponding comparisons. There was no independent human custodian or laboratory measurement.

## Detector dynamics

Use the repaired planar field from LAW-0077. Write S for a complete local gate cycle, δ=1/64, F=(S−Sᵀ)/(2δ). On the Gauss-reduced space label a positive mode by its principal phase θ and corrected energy f=sin(θ)/δ. The measured electric coordinate is unchanged by the local repair. In units ℏ=1 its annihilation coefficient is √f times the electric component of the positive eigenvector of iF. The vacuum has only the positive branch. A local E contact preserves Gauss's law because its bracket vector lies in the constraint kernel.

A qubit (gap 1 or 2), trapped support (mass 2, angular frequency 1), and field interact through exp(−iλσx(E+X/2)) at three contacts. The full ordered apparatus and preparations are in the [protocol](protocol.md). The support receives a conditional momentum impulse −λσx/2. The switch supplies reaction momentum and energy. This models recoil from the imposed force. It does not derive radiation pressure or a freely moving atom's momentum balance. The qubit is finite. The support and field oscillators have untruncated bosonic state spaces.

[Forecast](forecast.py) splits the qubit at each contact into its two σx projections. For displacement d in branch s=±1 the incoming coherent amplitude α becomes α+s d with multiplier exp(i s Im(α†d)). The three kicks produce eight interfering paths. For a field mode d=−iλ√f V_E* exp(i rθ), with r the simulated cycle index, and for the mount d=−iλ exp(i rδ)/4. The initial coherent pulse acts on the field alone. Trace all pairs with their exact coherent overlaps. Only the gate model is local. The normal-mode calculation evaluates its correlations globally.

[Evaluator](issuer.py) independently constructs the lattice using nodal differences and a singular-value decomposition of the continuous-parameter Maxwell–oscillator generator. It contracts the ordered vacuum Weyl strings on both branches. For displacements v₁,…,vₙ, the vacuum factor is exp(−Σ‖vᵢ‖²/2−Σᵢ<ⱼ vᵢ†vⱼ). The reference uses the original field energy and computes work by differences between contacts. The evaluator supplies geometry, oscillator physics, ℏ, the time parameter, wave coefficient and contact placement. There is no rotating-wave expansion, bosonic cutoff or fitted clock offset.

| Largest absolute discrepancy | δ=1/64 | δ=1/128 | Frozen limit |
| --- | ---: | ---: | ---: |
| Excited probability | 0.00003051 | 0.00000763 | 0.002 |
| Complex Ramsey coherence | 0.00008367 | 0.00002092 | 0.002 |
| Field energy | 0.00105963 | 0.00026496 | 0.003 |
| Support energy | 0.00000080 | 0.00000020 | 0.003 |
| Individual switch work | 0.00025172 | 0.00006294 | 0.003 |

There are 36 histories × 2 transitions × 3 qubit initial states. All 72 transition/history pairs passed the signal floors. The coherent pulse changed the ground-state excitation probability by up to 0.02574 and 0.06466 for the two transitions. Zero-area controls preserved populations and free coherences. In the switched vacuum runs ground-state excitation ranged from 2.75% to 16.23% and excited-state loss from 1.02% to 4.45%. Both include the switching operation. Neither establishes spontaneous emission in a closed apparatus.

## Work and the common action scale

For diagonal oscillator energy matrix ε, the conditional displacement changes its energy by

~~~
2 Re ⟨σx d† ε a⟩ + d† ε d .
~~~

The first term uses the incoming correlated state. Add the qubit energy change. At primary pitch the summed work matched the joint energy change to 1.43×10⁻¹⁵ or better. Individual work ranged from −0.70540 to +1.04205. For every vacuum, ground-qubit run the total was positive, at least 0.08565. An apparent click without a field quantum can be paid for by the switch. No net vacuum energy extraction was observed. Costs to reset the apparatus or prepare the field ground state are outside this ledger.

Two conserved quantities coexist in the free calculation. The corrected local field energy assigns f to a quantum. A principal generator of the sampled evolution assigns θ/δ. Keeping the corrected meter while replacing its field energy with the phase generator broke exact balance on 216/216 runs, with residuals from 2.10×10⁻⁶ to 0.00021037. Replacing both restored balance. This is a calculated work meter, so the result cannot independently establish which energy an actual battery delivers.

**Exact obstruction under a specified resonance assumption.** Suppose energy-conserving one-quantum exchange matches a detector gap to f, and phase resonance without aliases requires a single conversion k with k f=θ/δ. This requires k=θ/sin θ. It increases strictly for 0<θ<π because sin θ−θ cos θ vanishes at zero and has derivative θ sin θ>0. Calibrating the lowest visible line on each array missed the highest by 0.0005854–0.0009487 in phase per unit comparison parameter. Half pitch reduced the maximum to 0.0002373. A constant conversion cannot be exact across distinct modes at finite pitch. This is a property of the chosen discretization and energy law, with no claim that physical Planck's constant varies.

## What the clock inference actually uses

For each segment, start a reset copy of A in +x. The first kick leaves its spin unentangled. The last kick commutes with σx. Reading σx therefore gives c=cos φ even with the contacts present. Under the chosen positive branch the free rotation is z=c+i√(1−c²). Use z for the support and A and z² for B, with the ratio calibrated on the quiet apparatus. The port's complex two-point kernel gives a Gram matrix of displacements. Factor it locally in record space, then apply the spin-conditioned path rule to the entire non-reset history. The [transfer function](forecast.py) receives only these real reset readings, the area sequence, pulse amplitude and complex port kernel. No timestamps, array size, material tag or step count enter the function.

The maximum complex error for either prediction was 2.37×10⁻¹⁵ against 10⁻⁹. The naive B unit phasor squared from A's final unit phasor missed by 0.0492–0.2351 against 0.002. These scores compare different observables as preregistered. The figure shows both predictions on the same B unit-phasor scale. The charged material, field correlations and kick history affect the final Ramsey signals differently. A hidden 1/8-radian terminal B rotation triggered by the final contact leaves every input and quiet calibration fixed, yet changes B's complex reading by at least 0.09836. The rule excluding that rotation is physical input. Reset readings and the independent correlation kernel are ideal ensemble records, not a single-shot reconstruction. This test transfers an assumed free clock relation through interactions. It does not derive the free relation itself.

## Closed absorption without a work source

The new experiment uses the normalized one-quantum state E|vac⟩, distinct from the switched coherent preparation. Start a sharp-energy apparatus with no incoming work. Allow any unitary commuting with additive free energy. Success requires the field vacuum and the apparatus storing the excitation. Count all available terminal energy eigenstates, including any recoil, memory or battery channels. For distinct energies e and f, (e−f)U_ef=0. Each successful incident line therefore needs a matching terminal energy. With k available levels the optimum is the sum of the k largest incident line probabilities. A swap from each selected line into its matched state attains that bound. The swap is global. A local implementation could do worse.

| Strip | Forecast count | Exact visible lines | Best two levels | Full matched bank |
| --- | ---: | ---: | ---: | ---: |
| 3 × 2 | 23 | 23 | 34.1119% | 100% |
| 5 × 2 | 37 | 37 | 27.3602% | 100% |
| 7 × 2 | 51 | **50** | 41.3094% | 100% |
| 9 × 2 | 65 | 65 | 33.2078% | 100% |

The incident weights are proportional to f|V_E|². The forecast counted numerical lines even when their port weight was a rounding artifact. The independent singular-value calculation matched all four probability ceilings within 10⁻¹³. Exact visibility comes from the rank of successive powers of −F² acting on F e_port. Each distinct nonzero visible squared frequency supplies one independent direction by Vandermonde interpolation. Modular elimination over 1000003 yields lower bounds 23,37,50,65. The positive-mode dimension bounds them above by 23,37,51,65. All divided denominators are checked invertible.

For width seven the [dark pair](dark.py) completes the proof. Take u with current entries +1,−1 on zero-based edges 14,29. Take v with electric entries −1,+1 and polarization entries +2,−2 there. The combined matter layer generator maps u to v and v to −5u. Every face annihilates both. Hence the plane and its orthogonal complement are invariant under all complete steps, and the port is orthogonal to the plane. This removes one positive line from the upper bound. The independently checked full swap excludes that dark direction. The count grows across these four arrays. No infinite-volume scaling theorem is asserted.

## Verification and preservation

[Lean](Detector.lean) checks 17 statements including arbitrary finite channel counting, energy-selection necessity, the two-weight inequality, work telescoping over lists, an energy-source veto, conditional phase reconstruction and transfer over arbitrary records, the matched bypass, dark-plane algebra and swap invariance. The proofs use abstract labels or denominator-cleared integers where indicated. [Z3](detector.smt2) checks 13 unsatisfiable real-algebra counterexample queries and two satisfiable ambiguity controls. The trigonometric argument, quantum path representation, spectral decomposition and rank interpretation are analytical. Matrix probabilities are floating point. Finite-field and integer calculations certify the counts. Lean and Z3 do not certify the entire simulator.

Extract the [archive](../../archives/LAW-0078-replay.zip), enter LAW-0078, run `sha256sum -c MANIFEST.sha256` then `bash verify.sh`. Use Python 3.12.16, NumPy 2.3.5, OpenBLAS 0.3.30 single-thread, Matplotlib 3.10.8, Lean 4.19.0 and libz3 4.13.3.0. Floating-byte hashes can depend on platform. The archive regenerates every packet, answer and score. [Scores](scores.json) · [Bank checks](bank.txt) · [Research continuation](next.md).

Row order is array, material, history, preparation, gap, initial state as in the protocol. Field columns of forecasts.npz for each pitch are population, real and imaginary coherence, field and support energies, three work increments, phase energy, three phase-meter increments, initial corrected and phase energies, and maximum consistency residual. The reference uses the first eight columns. Bank columns are width, modular lower bound, dimension, forecast count, predicted and achieved two-level probabilities, full swap probability, smallest numerical weight and minimum frequency separation.
