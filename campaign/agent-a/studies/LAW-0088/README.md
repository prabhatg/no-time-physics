# LAW-0088 · Which clock records can replace a duration?

[Issue #251](https://github.com/prabhatg/no-time-physics/issues/251) · [First freeze](https://github.com/prabhatg/no-time-physics/commit/25366c9110606028ee4119127c919befcf029f99) · [Second freeze](https://github.com/prabhatg/no-time-physics/commit/d12b3baba5aec80efdb4012a33ac713b85e144e8) · [Archive](../../archives/LAW-0088-replay.zip) · [Checksum](../../archives/LAW-0088-replay.sha256) · [Next experiment](next.md)

**We found a minimum number of probes for one prediction. The experiment leaves the necessity of fundamental time open.** Two separately prepared clocks can replace the entire distribution of elapsed times for one simulated detector if their outcomes stay paired. For another detector even the full state of any two allowed clocks is insufficient. Three suffice in the ideal model. Both the timed and relational calculations rely on an externally imposed common window and known ratios of phase response. The experiment identifies information lost by particular readings. It does not derive the shared window.

![Pairs of target fringes that share the available clock records](comparison.svg)

| Indistinguishable observations | Real target 1 | Real target 2 | Sufficient addition in this model |
| --- | ---: | ---: | --- |
| Separate averages of W and V | 0.573333 | 0.146667 | Pair W with V on the same launch |
| Every measurement on up to two allowed probes | 1.000000 | −0.280000 | Three V probes on the same launch |

## First remove a hidden assumption about the material

[LAW-0087](../LAW-0087/README.md) needed a fixed internal doublet. We tested whether its short calibration plus repeated letters could certify that assumption. Add a local memory qubit initialized to zero. The signal doublet is maximally mixed. Forward contacts rotate by exp(−i g θ P), with gaps g=1,2 and two sets of angles from the preceding spatial triad. Reverse contacts are exact adjoints. Compare generators

    Direct     X⊗X, Y⊗X, Z⊗I
    Memory     X⊗X, Y⊗X, Z⊗Z

Every generator has the same eigenvalues with multiplicity. The extra Z sees a zero memory bit on initial preparation. In the ABC trace the two X flips in the memory factor cancel before C. All 15 short settings agreed in each of four fixtures, including ABC, ABab, every inverse echo and all three repeated letters. Changing the memory to maximally mixed or reversing every angle instead disturbed ABC in all four. A basis rotation on the inert purification changed no probabilities above 1e−10.

When A and C anticommute as generators, the normalized return contrast ACac is 1−2 sin²(gθA) sin²(gθC). Two anticommutations in the memory variant make the joint generators commute, so the return is exactly 1. The first fixture at gap one splits by 288/289. The direct rule missed **12 of 16** held memory readings above 0.01. BAba stayed equal, while ACac, BCbc and ACbacB all split. The largest change was 1.326754 on BCbc. The silent forecast of 1 missed eight of 16 on memory and all 16 on direct. Calibration alone cannot select the right model. Extra material state is an explanation available to both timed and event descriptions. Repeated-letter traces do not certify the dimension.

## Then remove the duration from the reader

Between A and its inverse the occupied memory level acquires phase xⁿ, where x=exp(−it/2), t is dimensionless benchmark duration and n is 1 or 9. The squared amplitude in that level after A on the signal arm is 16/25. The reference arm stays in the ground state. Recombining gives the complex fringe

    F = 9/25 + (16/25) E[xⁿ].
    Pplus(z) = (1 + Re(z F))/2,  z in {1,i,−1,−i}.

Separate witnesses W,V have conditional phases x²,x³. They are product states conditional on the window. The timed rule with the full latent distribution can compute every moment. With only two-clock data, either account can use

    E[V conjugate(W)] = E[x³ conjugate(x²)] = E[x].

Four combinations of the local real and imaginary quadratures yield this complex correlation from signed binary outcomes. It requires ensemble measurements, never the unobserved phase of a single run. A timed reader restricted to those records has the identical estimator. Multiplication of separate means fails on the two biased sixth-root mixtures. Shuffling independent launches reproduces that loss. The four quarter-turn calibrations cannot distinguish n=1 from n=9 because x⁸=1 there. On all eight intermediate windows the two complex forecasts differ by 1.28. These pilots measure no energy levels independently. A spectrometer could distinguish the supplied gaps.

| Primary n=1 rule | Misses over 0.01 in 16 settings including 4 pilots | Largest complex error |
| --- | ---: | ---: |
| Ignore window | 15 | 1.255405 |
| Separate means or independent pairing | 2 | 0.213333 |
| Paired W,V, ideal | 0 | <1e−10 |
| Full timed distribution, correct coupling | 0 | <1e−10 |
| Full timed distribution, rival coupling | 12 | 1.28 |
| Paired W,V, sampled | 0 | 0.000610 |

For n=9 the ideal first-moment estimator misses 12 of 16, including both ninth-root rows. Four pilots are reused controls. The simulated finite experiment uses 2²⁴ independent pairs for each of 64 signed products, 1,073,741,824 pairs represented by multinomial counts. With failure probability 0.01, Hoeffding and a union bound give component tolerance e=√(2 log(128/0.01)/N). Two components enter each quadrature, giving complex radius (16/25)2√2 e=0.001923 rounded up. It covers counting error under the stated trial law. Neither this bound nor the simulation accounts for systematic mistuning.

## A restricted minimality result

Allow fresh independent draws of a latent unit phase per launch, any distribution, balanced single-pass qubits of index 2 or 3, fixed preparation axes and arbitrary joint readout on the returned probes. No access to a source label or to extra probes beyond the stated budget per launch. Each conditional qubit density entry is a constant times x to the power 0 or ± its index. Product entries add exponents. Averages of m probes can therefore see harmonics only up to 3m. Repeating the experiment on independent draws cannot restore information absent from the density matrix.

For uniform ninth roots of unity, rotation by π/9 preserves every moment of order 1 through 8 at zero and reverses the ninth moment. The zero follows by multiplying the sum by a nontrivial ninth root that permutes its terms. Both signs of the exponent obey the same argument. Even arbitrary joint measurements on two such probes thus have identical probabilities. No common prediction can lie within 0.01 of both targets. Conversely three independent V probes sharing the draw give E[V³] via eight signed triple correlations. This proves the minimum three for arbitrary distributions in this class. For the first moment, one probe fails on the sixth-root pair in the table and W,V suffice. A single index-9 probe or coherent multipass access changes the resource class.

The [second protocol](extension.md) tested four fresh rotated twin pairs. All 16 two-probe density comparisons had trace distance below 7 × 10⁻¹⁶. All eight triple predictions agreed within 1.3 × 10⁻¹⁵. Losing the pairing cost 0.64. Independent 0.9 visibility on each V produced error 0.17344 in both registered noise cases, as expected. This exact extension has no finite-sampling guarantee.

## Premises, costs and outstanding physics

| Area | Supplied or established here | Discriminating next observable |
| --- | --- | --- |
| Quantum foundations, information, optics | Born rule, tensor products, phase axes and unitaries supplied. Product-state moment bound derived. A classical random phase fits the witness correlations | Conditional back action and independently measured coherence |
| Mechanics, waves and special relativity | Fixed local junction, no moving guide, frame transform, spatial scale or c measured | Recoil, separate rod span and mirrored paths |
| Atomic, molecular and condensed matter | Imposed gap ratios and degenerate internal memory | Spectroscopic gap and reset response on a second material |
| Fields, electromagnetism and particles | No gauge field dynamics. Independent ℏ normalization cancels in the chosen units | Calibrated phase per action around a sourced loop |
| Nuclear, strong and weak sectors | No nuclear force or decay rate derived | Transfer to a measured transition and decay branch |
| Statistical physics and thermodynamics | Mixtures and unitary evolution. Reset entropy estimated, no bath dynamics | Calorimeter and failed preparation counts |
| Fluids and plasmas | No collective dynamics | Correlation loss under a fluctuating medium |
| General relativity, astrophysics and cosmology | No metric, gravitational constant, stress response or expansion derived | Joint matter redshift and light propagation for one source |

The ideal contact model assumes a fixed support, zero port impulse and no missed arrivals. Memory is degenerate outside the gap. In units of ℏ times the benchmark frequency, the external switch supplies 4n/25 on average, including the half-populated signal arm, and recovers it on switching off before the inverse. W and V carry expected excitations 1/2 and 3/4. Three V probes require 9/4. Phase standards, pulses, switching hardware and reset are external. A fresh pure memory has zero entropy, the mixed control one bit. After the inverse, the unconditional memory excitation probability is (16/25)(9/25)(1−Re E[xⁿ]). Tracing the mixed signal removes cross terms. [Audit](audit.log) gives its binary entropy without side information. This is not a measured heat cost. No independent time standard, distance measurement or empirical dataset enters. Neither the geometry nor the apparatus is autonomous.

## Reproduction and formal scope

Extract the archive, enter LAW-0088 and run `bash verify.sh` using [these versions](environment.txt). This verifies hashes and rebuilds both registrations, results and proofs in a fresh directory. Floating-point bytes and solver witness text can depend on versions.

* [Protocol](protocol.md), [cases](cases.py), [symbolic Pauli expansion and moments](predict.py) and [forecasts](locked.json). The [direct evaluator](evaluate.py) evolves both arms by eigendecomposition and uses projective probabilities. Its target propagation is reused for the [three-probe study](triple.py). Separate implementations, one author.
* [Primary rows](results.json) and [scores](scores.log). Each error is complex distance then largest port error. A columns are direct, memory, mixed, opposite, constant. B columns are ignore, separate, paired, timed 1, timed 9, sampled and shuffled. Counts are shared across target laws. [Extension data](triple.json) include triple positive-product probabilities in XXX through YYY order. [Audit code](audit.py) checks exact rational return gaps and the sixth-root examples, including Z3's extra witness.
* [Lean](Moments.lean) checks 18 statements, including support, ninthLower, pairIndistinguishable and sameReadout. The latter assumes the moment equalities away from multiples of nine. [Z3](moments.smt2) checks 11 exclusions and three witnesses for signed support, root cancellation, rotation polynomials, mixtures and separation. [Output](solver.log). The translation to density matrices, root permutation, physical assumptions, concentration argument and simulations are outside the kernel. No external review or T/G allocation. The manuscript remains on hold.
