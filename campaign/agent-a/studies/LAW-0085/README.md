# LAW-0085 · What can a reversed mixer establish about two clock readings?

[Issue #244](https://github.com/prabhatg/no-time-physics/issues/244) · [Previous study](../LAW-0084/README.md) · [Replay](../../archives/LAW-0085-replay.zip) · [Checksum](../../archives/LAW-0085-replay.sha256) · [Next falsifier](next.md)

**An unseen material state can reverse a clock comparison while every measured calibration probability stays the same.** In the second experiment, two apparently calibrated devices agreed on every supplied measurement over two marker states. Their free double-carrier readings differed by 0.02786 to 0.33702. The allowed error was 0.01. Even infinite precision on those ports cannot bring one forecast within tolerance of both devices.

A new reversal check used all three marker states. It caught the hidden reflection and accepted 24 of 144 forecasts, including 12 with a weak material interaction. Maximum accepted error was 0.000372 rounded up. The other 120 readings remain unpredicted at the requested precision. This conclusion assumes the marker space is complete, the reverse channel is unchanged, and the reference preparation is known.

![Three-state reversal eliminates false accepts in the finite ensemble](comparison.svg)

Each row reuses the same 144 synthetic targets at a different calibration coverage. The three-state check prevented false acceptance. It did not recover the missing clock readings. Nothing here establishes a common physical time or an empirical clock law.

## From local receipts to a signed comparison

A source starts with six excitations and a receiver with three. They exchange two unit probes and keep the two binary results. With signs t,u, source losses of 0,1,2 have amplitudes (1,t+u,tu)/4. Preserve coherence within parity. The receiver can now compare a separate double-gap probe against that record. There is no elapsed-time input, velocity, scheduler tick or imposed common flight total. Ordered local receipts, equal resonances, quantized energy, a shared phase actuator and ordinary quantum amplitudes are supplied. These clocks have different gaps but share the preparation and calibration apparatus. This falls short of independent autonomous clocks.

For each outcome take twice the first Fourier coefficient of excited minus ground probability over four quarter turns. Directly summing interfering histories gives F=q⟨w|d⟩, where w is the writer record and d the double path. Equal signs give q=1/6 with probability 3/8 per outcome. Opposite signs give q=−1/2 with probability 1/8 each. Averaging without the signs erases the signal. Weighting each reading by tu gives one quarter of the overlap on average. These are ensemble correlations. A classical amplitude description of these fringes has not been excluded.

Two active conversion comparisons give c₁=⟨r|d⟩ and c₂=⟨s|d⟩ for the one- and two-contact paths r,s. They use double carriers and a common quadrature convention. They do not observe the free double reading. A split unit path tests w,−r,s. Its measured input weights h replace the ideal weights of LAW-0084. The forecast is q(h₁ĉ₁−h₂ĉ₂)/h₀. The controller carries one excitation and a two-valued orientation through a pair of ordered contacts and a separate pair on reversal. The predictor sees counts only.

### A finite receiver changes the baseline

[Original registration](https://github.com/prabhatg/no-time-physics/commit/94bb0fce9e661c596034400fd418cd4a00508161) · [Protocol](protocol.md) · [Halted evaluator](boundary_attempt.py) · [Boundary registration](https://github.com/prabhatg/no-time-physics/commit/cee0c6e685b3c451c09fc5cc4f92efcd2f521617) · [Prediction](boundary.md)

The first direct evaluation stopped at a forbidden negative charge. After two excited writer reports with no source loss, the receiver has one quantum. It cannot emit two into a ground probe. Use the identity on this singleton and balanced contacts on the paired states. **The forecast of a −1/6 baseline correction failed on all 48 affected readings.** It omitted the probability 1/2 of the unsent branch. The retrospective −1/12 shift agrees within 1.25 × 10⁻¹⁶. The constant shift cancels in the Fourier difference. This qualifies the unrestricted detector probabilities used in LAW-0084. No old study was rescored.

## First experiment · An idle reversal can miss a loaded phase

[Locked samples](locked.json) · [Direct probabilities](direct.json) · [Errors](errors.json) · [Score including misses](results.json)

A static phase on the reverse mixer's last input can compensate the sign change of both s and d. The first comparison vanishes by construction. All other conversion and test probabilities match, including the two unused outputs. Reversing an empty apparatus detects that phase. When material occupancy selects the phase, only the loaded reversal detects it. When the active internal state selects it, the loaded spectator is also blind. These are local controls on degenerate states. They need no remote knowledge.

| At 2²¹ successes per setting | No reversal | Idle | Loaded spectator |
| --- | ---: | ---: | ---: |
| Stable or biased split, accurate accepts out of 48 | 24 | 24 | 24 |
| Separate bath, path copy or detuned contact, accepts out of 72 | 0 | 0 | 0 |
| Static phase, wrong accepts out of 24 | 12 | 0 | 0 |
| Occupancy phase, wrong accepts out of 24 | 12 | 12 | 0 |
| Active-state phase, wrong accepts out of 24 | 12 | 12 | 12 |

All 72 comparisons of twins to stable at this budget split by at least 0.13286. Loaded reversal covers all in-model targets. The active-state case violates the presumed independence of the mixer from the internal marker. It is indistinguishable using the registered ports. At the highest precision all 24 such wrong forecasts were accepted. More shots can make an unjustified assumption look more convincing.

| Successes per setting | Total simulated attempts | Loaded accurate accepts | Loaded wrong accepts |
| ---: | ---: | ---: | ---: |
| 262,144 | 1,006,667,159 | 0 | 0 |
| 2,097,152 | 8,053,129,421 | 24 | 12 |
| 16,777,216 | 64,424,572,084 | 42 | 24 |

The middle budget uses fewer total attempts than LAW-0084's 16,508,640,769 and fewer successes per setting. It yields fewer accurate transfers. The number of heralded events across all settings is the same at that budget, 1,409,286,144. This does not establish greater efficiency per useful prediction.

## Second experiment · Bound an arbitrary common mixer on the active material

[Registration](https://github.com/prabhatg/no-time-physics/commit/932f0022da202322f9b03a27da4cc3ae86a392a0) · [Construction](support.md) · [Forecasts](support-lock.json) · [Independent detector](independent.py) · [Readings](support-direct.json) · [Score](support-score.json)

On six new fixtures, let r be the first basis state. Apply a unitary H fixing r to s and d. Applying H† on the final mixer input recovers all three test outputs. Both conversion overlaps are unchanged. A reflection on the third basis state is invisible to a reference confined to the first two. Its free double response moves by 2|q| sin η sin ν sin² ξ in magnitude. The [exact integer example](Support.lean) has overlaps −175/625 and 337/625 with identical conversions. A uniform three-state reference sees the reflection.

The following argument works even if the mixer entangles path and marker. Write X for the normalized split with true weights p. T is the split carrying w,−r,s. Pull the return measurement back to a projector E on an enlarged space containing the unused outputs. The test probability is D=||ET||². On a uniform mixture of m orthogonal input markers the reversal failure is B. For every unit vector y in their span, Cauchy–Schwarz gives

    ||(I−E)(X⊗y)|| ≤ √(mB).

The sum of the squared leakage norms of the m basis states is mB. Split the inner product of X⊗y with T into its E and I−E terms and bound each by the product of norms. Taking the supremum over y bounds the projection of p₀w−p₁r+p₂s onto the calibrated subspace by √D+√(mB). For the full space this bounds the forecast error after contraction with d. For a marker-independent mixer one reference suffices. A correlated preparation flag or a hidden extra state can break the application of the bound.

| Reference states sampled | Accepted within 0.01 | Accepted above 0.01 | Refused |
| ---: | ---: | ---: | ---: |
| 1 | 24 | 48 | 72 |
| 2 | 24 | 12 | 108 |
| 3 | 24 | 0 | 120 |

The restricted estimates deliberately treat the sampled subspace as complete. They are negative controls. With full coverage the test accepted only equal-sign writer outcomes for identity and weak phase. A unitary change on a remote purification changed the local marginal by at most 1.67 × 10⁻¹⁶. This checks a no-signalling identity under tensor-product dynamics. The simulated cost was 3,019,898,880 successes and 19,931,592,798 failures across 36 apparatuses.

### Sampling and scope

With A=log(2·4096/0.01), the componentwise weight tolerance is δ=√(A/(2N)). The three weight errors sum to zero, so their absolute sum is at most 2δ. Each complex comparison gets ε=√(4A/N). Invert the binomial Chernoff bound for D⁺ and B⁺. Accept only if

    |q| [√D⁺ + √(m B⁺) + 2δ + (h₁+h₂)ε] / h₀ ≤ 0.01 .

The two studies have separate 99% simultaneous sampling budgets under independent trials within settings, stationary response and loss independent of outcome. One uses at most 1440 bounded coordinates, the other 396. Matched apparatuses reuse random streams. Four writer outcomes share a calibration. Counts are correlated and include all simulated herald failures. No independent data custodian or lab observations were used.

An [audit](audit.log) checks 68 resonant transitions and 94 oriented double histories. Mass labels 5 and 5 carry momenta P/2±1. Internal energy is chosen to offset the kinetic shift and give 8n+10 per ladder. Carriers transfer 8g energy and signed momentum g. The controller excitation returns only on port zero. Other outputs retain it. The model accounts for lost attempts statistically and assumes fresh material for each trial. It lacks a heat or reset mechanism, a field producing the phases and a dynamical origin of resonance. Radians, orientation and energy units are inputs. No value of ℏ, light speed or gravitational coupling is inferred. There is no justified map to a real clock dataset yet.

Separately, a unit rod fixes a Euclidean scale. Three direction cosines predict the squared endpoint span of six bent paths and their mirrors. The signed areas reverse at unchanged span. The spatial instrument shares chosen angle settings with the fixtures and reads no clock data. These are supplied geometries, with no emergent length law.

## Reproduction

Extract the ZIP, enter LAW-0085 and run `bash verify.sh`. Reference environment is Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 and libz3 4.13.3.0. The clean replay rebuilds samples, raw probabilities, scores, audit and plot and compares byte hashes. Library versions can affect floating-point bytes. [Lean](Support.lean) checks 26 finite or scaled integer statements. [Z3](support.smt2) checks 14 exclusions and three existence controls. The [original squared-norm query](S2-timeout.txt) timed out and was factored into a polynomial identity and a positivity test. The general Hilbert-space proof above and the sampling guarantees are analytical. The solvers do not verify the simulator or establish the physical premises.

Primary counts are forward columns, reverse columns, idle, loaded and test. Error rows give power, fixture, mode, bits, absolute error and three radii. Direct rows give fixture, mode, bits, writer probability, bounded scan, complex reading and unrestricted scan. The second counts give split, test and three references. Second direct rows give fixture, mode, bits, scan, complex reading, signed complex error and radii. Complex numbers are pairs of real and imaginary parts. Independent code paths were written by one author. External review remains open.
