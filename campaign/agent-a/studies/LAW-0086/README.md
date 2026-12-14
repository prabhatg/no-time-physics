# LAW-0086 · Can a clock supply its own phase reference?

[Issue #246](https://github.com/prabhatg/no-time-physics/issues/246) · [Previous study](../LAW-0085/README.md) · [Replay](../../archives/LAW-0086-replay.zip) · [Checksum](../../archives/LAW-0086-replay.sha256) · [Next falsifier](next.md)

**Two devices agreed on every calibration count and gave opposite free clock readings.** In the second experiment a phase reversal in the local calibration source canceled a reversal in the receiver. This left the calibration unchanged. The free clock used a different source, so only the receiver reversal survived. The 24 paired complex readings differed by 0.16874 to 0.76484. No prediction based on those calibrations can be within 0.01 of both members of even one pair.

We did remove one assumption from the preceding experiment. Using actual clock records, a receiver can bound a particular phase error without knowing how many material states there are. That result still needs the same local process during calibration and readout, including how phase enters the last contact. These are synthetic quantum experiments and conditional mathematical results. Neither constitutes empirical evidence for a universal interval.

![Correct, incorrect and refused predictions for five local phase laws](comparison.svg)

## What the clocks record

Two independent initial number states hold six and three excitations on finite ladders from zero to nine. The materials have different kinetic masses. Two unit probes yield bits k,l, with signs t=2k−1, u=2l−1. Source losses 0,1,2 have amplitudes (1,t+u,tu)/4. Recording loss parity retains coherence between zero and two losses. The double-gap detector measures the four excited minus ground differences at quarter-turn phase settings z. If the phase convention transfers, the free ensemble signal is

    difference(z) = DC + Re(z F)
    F = q ⟨w|d⟩,   q = tu / (2 + (t+u)²).

Here w is the writer state and d the occupied double path. Each equal-sign outcome has probability 3/8 and q=1/6. Each opposite-sign outcome has probability 1/8 and q=−1/2. Weighting by tu gives one quarter of the overlap on average. Ignoring signs gives zero. The detector cannot extract two quanta from one. The resulting baseline DC is −1/12 on outcome 11 and zero otherwise. Both new direct detectors verified the baseline on all fixtures. This tests the correction inferred after the [earlier boundary failures](../LAW-0085/boundary.md).

There is no elapsed time, velocity, scheduler step or imposed equal route total. Ordered local receipts, a common resonant spectrum, ordinary amplitudes, phase actuators and the maps at each contact are given. The different probes share writer preparation and coherent conversion. This is a conditional fringe prediction. Independently running physical clocks and a universal tick law remain unestablished.

## First experiment · Test the states that actually carry the signal

[Registration](https://github.com/prabhatg/no-time-physics/commit/88fc612cb02bb9ec645acc34c04bbab0d154a623) · [Protocol](protocol.md) · [Frozen forecasts](locked.json) · [Direct readout](targets.json) · [Errors](errors.json) · [Score](results.json)

A pilot chooses the splitter X. Its three probabilities p are estimated by h. The unit-path histories are w,r,s, corresponding to zero, one and two material encounters. The test T carries w,−r,s on the three paths. Two independent conversion comparisons give c₁=⟨r|d⟩ and c₂=⟨s|d⟩. They already require double carriers. The free fringe against w is withheld. Predict q(h₁ĉ₁−h₂ĉ₂)/h₀.

Write R=p₀w−p₁r+p₂s. Let E be the return projector pulled back through the common mixer, including its unused outputs and any local memory. D=||ET||². Reverse an independently split path carrying the same material state y on every arm and call its loss b(y). Splitting the overlap of X⊗y with T through E and its complement gives

    |⟨y|R⟩| ≤ √D + √b(y).

Three checks avoid the assumed state count of LAW-0085.

* **Exchange all records.** For an independent mixture ρ with mean reversal loss B, exchange the complete local register with a number-selected d. The antisymmetric probability A gives 1−2A=⟨d|ρ|d⟩. For each pure component y, resolving d along and perpendicular to y gives √b(d) ≤ √b(y)+√(1−|⟨y|d⟩|²). Average and use Cauchy–Schwarz to get √B+√(2A). Excluding a pump bit breaks the argument.
* **Use the occupied branch.** Number-select a new double carrier and measure b(d) itself. This destroys its free fringe. A common phase of that isolated branch is invisible. The bound needs the actual state including whatever the mixer can read.
* **Use only unit histories for reversal.** Sample w,r,s with probabilities p and use a new split for reversal, withholding the sampling label from the mixer. For mean loss Bᵤ, expand ⟨R|R⟩ by the three histories. The triangle inequality and Cauchy–Schwarz give ||R||² ≤ √D+√Bᵤ. This controls every normalized d. The fourth-root dependence on count probabilities makes it expensive. The conversion measurements still use a double carrier.

A fourth recoil level experienced a phase that the mixer undid only on its last path. The conversion readings remained unchanged. In a second device the signal carried a pump bit absent from the reference. Exchanging the visible marker alone missed that difference. Both mechanisms split free readings from stable by 0.03790 to 0.36174. All three complete checks refused every fourth-level, pump and replacement case.

| Rule | 2²³ accurate | 2²³ wrong | 2³³ accurate | 2³³ wrong |
| --- | ---: | ---: | ---: | ---: |
| Assume three populated levels suffice | 48 | 24 | 96 | 48 |
| Exchange visible marker only | 24 | 12 | 48 | 24 |
| Exchange marker and pump | 24 | 0 | 48 | 0 |
| Use occupied branch | 48 | 0 | 96 | 0 |
| Use unit histories for reversal | 0 | 0 | 48 | 0 |

Each pair of columns counts accepted predictions among 168 readings in seven modes at one budget. All remaining readings were refused. The eighth mode deliberately violates the common final phase premise. It adds a sign on the occupied branch only at the free analyzer. At the larger budget the first four rules each accepted 24 wrong readings in that mode. The unit-history rule accepted 12 wrong readings. **Two of 24 predicted splits above 0.02 failed.** For equal signs in fixture 3 the split was 0.016395. The overlap was close to zero. The actual estimate still missed the 0.01 tolerance there.

Count estimates use binomial and multinomial sampling with negative-binomial failures. Each registration has its own simultaneous 99% sampling budget, conditional on stationary independent trials within each setting and independent heralding. With C=log(2·4096/0.01) and N successes, use one-sided Chernoff upper limits on the loss probabilities. Add 2√(C/(2N)) for three weights whose errors sum to zero and (h₁+h₂)√(4C/N) for conversion quadratures. Multiply the total by |q|/h₀. The pilot defines the split actually used. The primary budget covers 1,344 coordinates. Repeated budgets, matched streams and the four writer outcomes are correlated.

## Second experiment · Can two auxiliary materials fix the receiver phase?

[Registration](https://github.com/prabhatg/no-time-physics/commit/23ec68202d4700616841b26e0e2cf548219e1183) · [Protocol](closure.md) · [Forecasts](closure-lock.json) · [Held-out scans](closure-targets.json) · [Score](closure-score.json)

The only interfering paths end in total receiver charge Q=5−k−l. At each Q a new local launcher puts zero or two quanta into the carrier by two unit exchanges. The occupied pair travels through two alternative materials A and B. Each loans and returns the pair with an unknown phase. Let the receiver factor be G, launcher factor U and contact factors a,b, all unit complex numbers. The three local contrasts are GUa, GUb and GUab. Therefore

    V_A V_B conjugate(V_AB) = GU.

The method cancels the material phases. When the launcher convention is fixed at U=1, this measures G separately for each charge. Comparing AB, BA, AA and BB exposes a disturbance confined to AB. A receiver shift by θ and launcher shift by −θ leave **every** such calibration unchanged, even with arbitrary repeated additive contacts. An independently launched free clock keeps the receiver shift. This is an identifiability result for these observables. It is distinct from rephasing the coordinates of the entire apparatus, which leaves all probabilities invariant.

| Law, 24 readings each | Wrong uncorrected | Wrong using Q=4 | Wrong at matched Q | Refused at matched Q |
| --- | ---: | ---: | ---: | ---: |
| Unshifted | 0 | 0 | 0 | 0 |
| Receiver reversed | 24 | 0 | 0 | 0 |
| Charge dependent | 21 | 12 | 0 | 0 |
| Order disturbance | 21 | 0 | 0 | 24 |
| Both phases reversed | 24 | 24 | 24 | 0 |

The middle-shell rule also refused all 24 order disturbances. Across the first three laws the matched rule accepted all 72 readings with maximum error 0.000603 rounded up. The two-reversal rival increased maximum accepted error to 0.76529. The test used 2²⁵ successes per setting. The complex product error allowance is (1+√(4C/N))³−1. The [independent analyzer](analyzer.py) propagates each occupied and empty branch through its own charge block. The shared final phase on all calibration preparations remains an assumption. Separate implementations were written by one author. No independent custodian or external review was used.

## Cross-checks and resources

The [audit](audit.log) checks 68 oriented energy transitions, 94 free readout paths and 30 local basis states. Two masses of 5 at the source and two of 7 at the receiver carry momenta P/2±1. Internal energy is tuned to cancel kinetic shifts and leave 8n+10 per site. Carriers transfer 8g and signed momentum g. Each trial spends one additional zero-momentum excitation on a success latch or a failure calorimeter. The modeled heat is a stipulated sink. The source of the initial order, resetting of latches and a physical heat law are open.

| Study | Successful settings counted as shots | Failed launches | Attempts |
| --- | ---: | ---: | ---: |
| First, 2²³ | 5,637,144,576 | 68,852,338,680 | 74,489,483,256 |
| First, 2³³ | 5,772,436,045,824 | 70,506,193,369,080 | 76,278,629,414,904 |
| Second | 44,291,850,240 | 182,199,457,436 | 226,491,307,676 |

The counts are aggregate simulations of alternative instruments, with each device charged in full. The large budget prevents a claim of practical efficiency. A remote unitary on the exchanger partner changed the local marginal by at most 2.23 × 10⁻¹⁶. This follows within supplied tensor-product quantum mechanics. It does not certify relativistic causality. A separate spatial reader used a unit rod and three cosines on six bent paths. It recovered Euclidean squared span on both orientations, missing the sign of the enclosed area. These angles were supplied. Neither length nor a gravitational metric emerged.

No laboratory or astronomical comparison is justified yet. Frequency, action, time and length in instrument units have no independently derived mapping here. Phase angles in radians, coherent control, path access and resonances are supplied. No value of ℏ, light speed or gravitational coupling is inferred. The observed interference alone also permits a classical wave description.

## Inspect and reproduce

Extract the archive, enter LAW-0086 and run `bash verify.sh`. Reference versions are Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 and libz3 4.13.3.0. Byte comparisons may depend on the numerical libraries. The script rebuilds forecasts, scans, scores, figure and audit from source in a temporary directory and verifies hashes.

[Lean](Witness.lean) proves 30 integer or discrete statements including the ambiguity over arbitrary lists of contacts, charge selection and boundary conditions. [Z3](witness.smt2) gives 14 exclusions and three existence checks over the reals. Polynomial expansion resolved a [timeout](solver-note.txt) on the complex identity. The general Hilbert-space inequalities and statistical guarantees are analytical. These checks do not verify the entire simulator or the physical postulates.

Primary targets give fixture, mode, bits, writer probability, four probability pairs and complex fringe. Error rows give budget exponent, fixture, mode, bits, signed complex error, maximum raw probability error and five radii in protocol order. Second targets give fixture, mode, bits, scan and fringe, then predictions, errors, maximum probability errors, radii and decisions for uncorrected, central and matched rules. Complex numbers are real and imaginary pairs.
