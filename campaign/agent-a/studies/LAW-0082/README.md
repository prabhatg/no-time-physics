# LAW-0082 · Can an event record prepare a clock comparison?

[Issue #238](https://github.com/prabhatg/no-time-physics/issues/238) · [Previous experiment](../LAW-0081/README.md) · [Replay](../../archives/LAW-0082-replay.zip) · [Archive hash](../../archives/LAW-0082-replay.sha256) · [Next falsifier](next.md)

**Two exchanges prepared a conditional phase correlation from two separately initialized charge eigenstates.** No initial relative phase was assigned to these states. If the apparatus retained only the parity of the source charge, a single unit probe could see no fringe. A double-gap probe read +1/6 or −1/2 depending on the earlier outcomes. Two further unit probes together predicted that reading. Copying the exact source charge erased the effect.

The signed double signal averaged to zero when the earlier outcomes were ignored. The correlation with their sign product was 1/4, counting every run. These are ensemble interference signals in a quantum model. The comparison depends on the record of interactions, the real signs of the couplings and a calibrated readout. It establishes neither a running clock nor a shared elapsed interval.

![Conditional double-gap readings with parity and exact charge records](sharp.svg)

## Third registration · From sharp charges to a relational reading

[Freeze](https://github.com/prabhatg/no-time-physics/commit/ab100a9d76e1f5d9fdc55fee4f4d5002d3dd5b09) · [Rules](sharp.md) · [State vectors](sharp.py) · [Raw readings](sharp-records.json) · [Score](sharp-score.json)

The most direct test came last, after two attempts to transfer a phase between already prepared references. Each ladder has energies 0 through 8. Each resonant contact mixes |n,0⟩ and |n−g,g⟩ with columns (c,s), (−s,c), where g is the probe gap and c=s=1/√2. Unpaired levels stay fixed. There is no free phase evolution between events. A ground probe visits source then reader. A receipt enables the next probe. An excited outcome has sign +1 and a ground outcome −1. No phase scan is used during writing.

For signs t,u, the alternatives with 0,1,2 source losses have amplitudes (1,t+u,tu)/4 up to a common sign. A loss j leaves the joint ladder state |n−j,m+j−k−l⟩ where k,l are the recorded probe energies. All three alternatives have the same total charge. Their coherent sum is possible because observing the two probes does not disclose which source losses occurred. Each individual ladder is locally number diagonal. A phase lives in a comparison between the two ladders.

| Writer counts | Probability | Unit signal before copying | Unit after parity | Double after parity | Double after exact copy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 00 | 3/8 | −2/3 | 0 | 1/6 | 0 |
| 01 | 1/8 | 0 | 0 | −1/2 | 0 |
| 10 | 1/8 | 0 | 0 | −1/2 | 0 |
| 11 | 3/8 | 2/3 | 0 | 1/6 | 0 |

Tracing out a neutral parity record removes coherences between adjacent losses, while 0 and 2 remain indistinguishable to it. Their normalized amplitude product is tu/[2+(t+u)²]. A full charge copy makes those alternatives distinguishable. Replacing both ladders with fresh sharp ones also gives zero. The write record alone therefore predicts the reading only given the intervening record policy. This experiment creates correlations by transmitting physical carriers. There is no inference of a shared phase between causally disconnected devices.

Across three initial charge pairs, two orientations and four outcomes, all 24 parity versus exact-copy comparisons matched the entire single-unit output distribution including final ladder counts. Their double readings split by 1/6 or 1/2. Two subsequent unit probes on the same finite pair recovered the double result within 1.96 × 10⁻¹⁶ across all 96 rows. A π shift on the double channel alone reversed every nonzero result while leaving the unit records unchanged. The numbers depend on the phase convention shared by the read contacts. A measurement on one replica does not simultaneously reveal the alternative outcomes on that replica.

## First registration · Why a closed triangle was insufficient

[Freeze](https://github.com/prabhatg/no-time-physics/commit/29f35cddbf0f04f842731e9061824a710929aaa3) · [Protocol](protocol.md) · [Analytic forecasts](forecast.json) · [Records](records.json) · [Failures](score.json)

The first apparatus uses three independent finite references with distinct ladders and couplings. The phase distributions are supplied to the generator only. An excited carrier acquires a local scan angle θ in radians. The analyzer uses Fg=2 mean(exp(−iθ) times the detector sign), with four settings. For successive unit probes it uses H=4 mean(exp(−i(θ+φ)) times the two signs' product). All readings are dimensionless. Their complex phases use a local quadrature convention, with ℏ=1. Neither propagation duration nor a shared count enters the estimator.

A source multiplier of +1 or −1 with probabilities 3/4 and 1/4 has the same mean 1/2 as equal rotations by ±π/3. Their second moments are 1 and −1/2. Every single-unit distribution agreed within 3.82 × 10⁻¹⁷. The three-link products closed in both directions. Yet all eight affected double comparisons split by 0.56147–0.77928. Rephasing all references by 0.73 rad left every distribution invariant. Independent uniform phase randomization killed both harmonics. A missing unit transition gave identical single and successive unit data in one matched pair with double separation 0.46754. The estimator correctly refused that pair.

**The first transfer forecast failed on every readable regular setting.** The largest error was 0.19748. The 12 dark cases alone agreed. The direct single and double state calculations agreed with the independent issuer within 2.43 × 10⁻¹⁶. Refining the scan did not repair the transfer. The [score](score.json) retains 120 failed comparisons, comprising 48 successive-signal forecasts, 48 transfers and two sets of 12 precision checks on those same settings. Resetting to fresh independent references gives F1², which missed all 48 readable double signals. The unweighted and average-gain variants also missed all 48 at 0.001 tolerance.

### The corrected calculation

The error was multiplying two isolated fringe gains. During the first of the two probes the interfering histories already differ by two units. The source no-launch amplitude is sampled at n−2, not n−1, and the receiver amplitudes span two distinct blocks. Let R₂=ρ[(n,m),(n−2,m+2)]. Write sX(j),cX(j) for real unit-gap contact magnitudes on the source block j, with Y for the receiver. Each outcome cell with final ladder counts a,b and excited bits k,l identifies n=a+2 and m=b−2+k+l in the double harmonic. The Fourier component selects launches on both ket paths and neither bra path. The corrected coefficient multiplying R₂ after summing the four signed cells is

~~~
8 sX(n) sX(n−1) cX(n−2)² sY(m+1) sY(m+2)
  × [cY(m+1)² + cY(m+2)²].
~~~

For first outcome 0 the squared receiver cosine comes from m+2, for 1 from m+1. Both final outcomes contribute equally. Divide the measured cell sum by this gain and multiply by the direct gain 4 sX₂(n)cX₂(n−2)sY₂(m+2)cY₂(m+2). The subscript 2 indicates gap-two calibration. Zero gain with a nonzero target forces refusal. [Repair on old data](diagnostic.log) is retrospective. The next registration used entirely fresh states and complex rotations.

## Second registration · Which phase can travel?

[Freeze](https://github.com/prabhatg/no-time-physics/commit/05ea8bb2958aa1ecc036d10347df52bcf9ae5d89) · [Protocol](bridge.md) · [Predictions](predictions.json) · [Readings](bridge-records.json) · [Score](second-score.json)

The new evaluator uses seven-level sites and explicit complex contact matrices. Each of 32 fixtures has four variants. Twelve fixtures use separately prepared product profiles. Twenty use pure or mixed states in a fixed total-energy sector. These are additional controls with supplied correlations.

A local launch comparison measures the phase of double emission relative to two single emissions followed by conversion. If ΔX is the difference of the intrinsic launch phases, the instrument reads ΔX−αX, where αX is the local converter phase. The missing difference of converter conventions is recovered by comparing conversion before and after transport. The two paths contribute the angle αX−αY+β₂−2β₁, where βg is the transport phase. Adding that angle to the two local results with opposite signs cancels both converter offsets. This witness uses a real double carrier and coherent path comparison away from the ladders. It is an additional physical standard.

* The local-only rule exceeded 0.05 error in 53 of 64 base and slipped cases. Changing both source double emission and conversion by π left all single-probe data and local calibrations fixed. Thirty of 32 direct signals moved by more than 0.1.
* The full forecast agreed within 3.78 × 10⁻¹⁶ in the 96 base, slipped and common-rephasing trials. The eight-setting check stayed within 3.56 × 10⁻¹⁵ and reduced precision within 7.44 × 10⁻⁷. The largest cell perturbation bound was 0.0000161. The specified phase corners gave at most 0.000159.
* A contextual contact applied the same sign change only with the apparatus connected for double readout. All allowed records matched the base. **The full forecast missed every contextual reading**, with 30 of 32 errors above 0.1 and a maximum of 1.05813. The opposite sign fit all 32. This deliberately constructed control exposes the assumption that the witness and measurement use the same dynamics.

## Physical scope and independent distance

Each rotation is confined to an equal-energy shell. The primary charge and normalization residual was at most 2.67 × 10⁻¹⁵. Both-ground outcomes had probability 0.223–0.542 across the 62 primary cases. The two counters took 0.583–1.053 energy units on average, versus 0.428–1.114 with fresh independent references. These are counter deposits. Converting them to heat is stipulated. Swapping old states into spares preserves their energy but leaves their restoration and entropy cost open. No kinetic degrees of freedom, momentum transfer, continuum field or relativistic propagation were modeled. The carrier route and real contact signs are supplied.

The separate spatial audit assigned all 64 local quarter-turn frame choices to each of two three-link paths. Transporting orientations recovered squared spans 5 and 1 in link units. Ignoring frame changes missed 40 and 28 cases respectively. The grid and local frame comparisons are explicit inputs. No emergent metric follows.

## Reproduction

Extract the archive, enter LAW-0082 and run `bash verify.sh`. Reference versions are Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 and libz3 4.13.3.0. The replay compares hashes and numerical bytes in a temporary directory. Run `OPENBLAS_NUM_THREADS=1 python3 score.py > rerun.json` separately to keep the reconstructed primary probability arrays. [Digest](data.sha256) covers that generated NPZ. Its keys rN_0,1,2,3 in [row order](records.json) denote unit, double, reversed and paired data. Axes are scan angles, final charges, then detector bits. The bridge and sharp records preserve per-array hashes with raw signed readings. [Audit](audit.log) checks the two evaluators' probability digests and the spatial control. Byte identity can be platform specific.

[Lean](Sharp.lean) checks 21 finite and integer results including write, weights, single, double, signed, parity_retains, bridge and unique_loss. [Z3](algebra.smt2) gives nine unsatisfiable counterexample queries and three ambiguity controls, including the corrected four-path polynomial and its constant-gain limit. The translation to quantum observables and the physical premises are analytical. Neither solver certifies the entire program. Evaluators and estimators are separate implementations by one author. No empirical measurements or independent review are claimed.
