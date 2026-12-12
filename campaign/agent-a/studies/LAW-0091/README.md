# LAW-0091 · What survives when a clock reader is reset?

[Issue #257](https://github.com/prabhatg/no-time-physics/issues/257) · [Pointer freeze](https://github.com/prabhatg/no-time-physics/commit/6b4d441ae3148766eba73c2b3c4021a00a9161df) · [Channel freeze](https://github.com/prabhatg/no-time-physics/commit/41f61e2433015a3cdc085449499ad78dacb3ee24) · [Recovery freeze](https://github.com/prabhatg/no-time-physics/commit/375836225392d33de2326bdb06718f7480c3b086) · [Archive](../../archives/LAW-0091-replay.zip) · [Checksum](../../archives/LAW-0091-replay.sha256) · [Next test](next.md)

**Two readers can leave identical local records and export identical energy and entropy, yet preserve different information about the source.** In the bent apparatus one reader copied a quantum branch into memory. The other copied an independent fair bit. Both transferred 1.43333 kBT to fresh thermal partners during reset. Ignoring the memory erased the first source correlation and left the second at 1.47678. A joint read restored the first. Erasure here means disappearance from a restricted observable.

A separate finite-chain test tracked where that correlation went after the reset. Two opposite coupling signs produced the same energy at every site but opposite signed correlations at the last site. This requires a fixed physical phase convention. It leaves the origin of that convention open.

![A common energy profile masks alternating signs in source correlations](comparison.svg)

These are three registered simulations and restricted mathematical statements. The strongest primary prediction failed. No complete reader reached our target of 2 on the four-setting phase test. We have neither derived a thermodynamic arrow nor established whether time is fundamental.

## 1. What decides when the reader records an event?

[LAW-0090](../LAW-0090/README.md) used an external observation window. Retain its finite excitation source, two stores, three reversible detector paths and recoil doublet. A new independently ready two-state pointer can move into its marked state only when all three detectors are occupied at the common junction. That move holds the configuration until it reverses or an outlet fires. The three-way contact and blockade are assumptions. There are 500 ready and 192 compatible marked configurations per branch.

An expiry event ends a trial even when the pointer is blank. Its strength is λ=1/8. An extra outlet acts only while marked. The total marked exit strength is u. Both kinds of marked exit count. The inspection-only case u=λ allows coherent returns before inspection. In every case some output modes are treated as fresh and inaccessible once used. The event distribution now has a physical model, with prescribed linewidths and a direction of escape. No common finish or selected time peak is used.

The balance law solves KX+XK†=−ρ₀, where K=−iH−Γ/2 and Γ contains λ or u. X is the time integral of the surviving density under those same dynamics. A separate code propagates both the original network and the finite pointer, integrating outgoing flux by channel. Agreement establishes an elimination of explicit timestamps conditional on relative dynamical scales. The calculation still uses those scales.

For one resonant test excitation with coupling g=3/4, integrating the two populations and their coherence gives

    P(mark) = 4g² u / [(λ+u)(4g²+λu)].

This is unchanged under u → 4g²/u. A blank never marks. Thus u=1/8 and u=18 have the same two calibration readings. A local count of which outlet received a mark supplies the extra fraction 1−λ/u. With known λ this distinguishes the two. Blindly using the first solution misses three of four held systems above 0.01.

| Fixture | u = 1/8 | u = 1.5 | u = 18 | Outer pair difference |
| --- | ---: | ---: | ---: | ---: |
| Isolated pilot | .496552 | .852071 | .496552 | 0 |
| Straight source | .186173 | .431678 | .215620 | .029448 |
| Bend | .174044 | .403264 | .194668 | .020624 |
| Reverse | .131534 | .316958 | .157593 | .026060 |
| Mirror | .174044 | .403264 | .194668 | .020624 |
| Heavier load | .162064 | .348897 | .168631 | .006567 |

The middle strength was best of the three in all five source fixtures. A very strong outlet suppresses occupation of the resonantly coupled marked state. The forecast that some triple-source mark probability would exceed one half failed. Even perfect visibility obeys |M|≤4P(mark), so the other forecast of M>2 failed too. The largest M was 1.67303 overall and 1.47678 on held cases. Every miss contributed zero. The threshold 2 is a comparison for setting-independent preassigned local responses. These colocated counters are not a spacelike Bell experiment.

The model tracks the first outstanding detector label on exit. It cannot reconstruct the first historical crossing in an unmonitored reversible trajectory. Integrated negative net current into the pointer was about 0.111 for the inspection-only bend, giving evidence of backflow. It is not a trajectory count. Changing quadrature moved the diagnostic by 0.000094 at most in the refinement comparison. Exit observables changed by less than 7 × 10⁻¹¹.

## 2. Same heat, different information

Given mark b, write F by XOR with b. On marked trials toggle D according to the source branch R or the independent coin C. Both memory bits start independently excited with probability q=1/16. Both R and C are fair in the population basis. Exchanging them preserves the entire F,D distribution. It changes the joint state with the source. This is an observational equivalence only when the observer lacks the joint branch record.

| Bend, u=1.5 | Source tag | Independent coin |
| --- | ---: | ---: |
| Probability of a mark | .403264 | .403264 |
| Mutual information I(b:F), nats | .444957 | .444957 |
| Mutual information I(R:D) in Z, nats | .093571 | 0 |
| M, ignoring D | 0 | 1.476783 |
| M, weighted by X outcome on D | 1.476783 | 0 |
| M after reversing the write | 1.476783 | 1.476783 |
| Energy into the two refresh partners, kBT | 1.433327 | 1.433327 |
| Joint entropy increase of the partners, kB | .662701 | .662701 |

Each row uses separate trials where necessary. The measured product is M=XXXX−XXYY−XYXY−XYYX on the recoil and three detector tags. The signed sine check uses YXXX. For the independent coin, M=4P(mark) η³ cos Θ with efficiency η per detector. A source-controlled flip entangles the alternatives with D. The ignored cross term is multiplied by Tr(ρ_D X)=0 even for the noisy diagonal blank. Weighting by D's X sign inserts another X and restores the cross term. Reversing the gate restores it without that weighting. Tracing the recoil removes the coherence. An initially classically correlated R,C control cannot be recovered because it lacked the initial coherence. Controlled rotations, a balanced branch and fixed readout axes are supplied. Phase offsets ±0.04 rad did not rescue the threshold.

**What was reset?** Raise each output gap from zero to Δ=kBT ln 15, exchange the bit with a fresh matching Gibbs qubit, then lower the gap. The exchange conserves bare energy. For p=P(mark) the final excited probabilities before refresh are q+(1−2q)p and q+(1/2−q)p. Mean net work supplied by the two quenches equals the energy deposited in the two partners,

    Q/(kBT) = (3/2)(1−2q) p ln 15.

For independent Gibbs partners, Q/(kBT) minus their joint entropy increase in nats is the relative entropy of their outgoing state to their initial product state. Counting marginal entropies twice would miss their mutual information of .098305 nats in the example. With correlated fresh bits supported on 00 and 11, the same marginal energy cost leaves .233792 nats of residual mutual information in the refreshed blanks. Their disagreement probability drops from 15/128 to zero. A calorimeter cannot certify an independent refresh.

The two output bits are restored to noisy blanks. The rest of the reader, source, classical output, free energy of the correlations, preparation of the reservoirs and subsequent equilibration are outside this work cost. The partners need not emerge thermal. This is a finite energy exchange and entropy transfer, not a universal minimum cost or irreversible destruction of quantum information.

**Finite storage bound.** For n equiprobable classical histories decoded from d distinguishable symbols, each output contributes at most one unit to the sum of correct conditional probabilities. Thus d≥n(1−ε) for average error ε. Three independent binary histories at 99% reliability require at least eight symbols. This does not bound arbitrary quantum memories with side information or guarantee a retention time.

## 3. What if the outlet has finite bandwidth?

The [second test](band.md) replaces the isolated pilot's Markov exits by two excitation-conserving chains. It does not replace the full three-probe environment. The chain hopping J and terminal contacts give the same linewidths at band center. A semi-infinite scattering calculation integrates the energy-resolved probability reaching each side. Independent finite chains are propagated by diagonalizing the tridiagonal Hamiltonian. The far region excludes the first floor(√L) sites near each contact. All probability is retained in the ledger.

| J | Marked escape at u=1/8 | Marked escape at u=18 | Trapped at u=18 |
| --- | ---: | ---: | ---: |
| 1 | .512570 | .479319 | .047623 |
| 2 | .504433 | .494518 | .017621 |
| 8 | .498499 | .500434 | 0 |

The two outlets matched in the ideal pilot but differed by .03325 at J=1. Outside the band a decaying eigenmode stores probability near the junction. Its overlap agrees with the continuum deficit within 10⁻¹⁵. Before the first ballistic return, the 768-site far weights matched predictions within .00547 across nine cases. The 384-site wide-band slow case missed by .05690. After reflection the two central sites regained up to .592 probability on the longer chains. The semi-infinite escape calculation and finite recurrences answer different boundary questions. Transferring a Markov calibration solely from line center is unsafe.

## 4. Where did the phase go?

The [third test](recovery.md) prepares a fresh marked logical source in every run. It uses no selection on the primary data. After an explicit D swap, let the receiving thermal qubit interact with five or seven more independently prepared Gibbs qubits. Adjacent exchange strength is proportional to √(j(n−j)). The real rotation generator is antisymmetric and excitation conserving. The action θ and coupling orientation s=±1 are supplied. At site j the signed amplitude is

    aⱼ = √C(n−1,j−1) cos(θ)^(n−j) [s sin(θ)]^(j−1).

The single-excitation rotation is the symmetric tensor power of the two-mode rotation. For a thermal spin chain the operators Xⱼ preceded by Z on every earlier site close under the exchange commutator and rotate with the same coefficients. Thus the local excess energy fraction is aⱼ², the bare source-X and site-X correlation is aⱼ(1−2q)^(j−1), and inserting the preceding Z product recovers aⱼ. Weighting all strings by aⱼ reconstructs the source correlation since the squares sum to one. The full density-matrix check uses every spin sector. The largest discrepancy across the 20 registered settings was below 2 × 10⁻¹⁵.

At θ=π/2 on eight sites, the end response alone was ±0.392696. The signed string gave ±1. Each site had identical energy under both orientations. The opposite retrieval weights gave −1 in place of +1. At θ=π the excess returned to site one. This is coherent redistribution, not spontaneous thermal relaxation. The sign can be exchanged for alternating local phase redefinitions if the reader axes also change. The proposed [next experiment](next.md) must make this reference physical before claiming an absolute sign.

## Common physical ledger and limits

| Area | Tested here and supplied premises | Next falsifier |
| --- | --- | --- |
| Mechanics, optics and waves | Bent and reversed links change first labels and impulse. At u=1.5 reversal shifts support impulse by +.00825, storage by −1.04833 and source reservoir by −.20177. The .01 impulse target is met at the two outer strengths. | Independently weigh the support including the output ports |
| Quantum matter, measurement and information | Probability law and phase axes supplied. Tagged and independent memories match in energy but differ in correlations | Local charge-conserving reference and closed-loop readout |
| Statistical physics and thermodynamics | Explicit quench and SWAP cost, thermal correlations, finite returns. Fresh outlets still assumed | Reuse all partners and track the complete cycle and entropy export |
| Atomic and condensed matter, fluids and plasma | Ideal two-level exchange and dispersive finite bands. No interacting thermal medium | Disorder, dephasing and collective mode scattering at fixed linewidth |
| Electromagnetism and field theory | Link phases and action ratios supplied. Alternating basis symmetry tested. No phase per action derived | A finite field source and independent gauge-invariant probe |
| Relativity and geometry | Rod endpoint survey gives squared spans 4, 16/5 and 2/5 in the shared Euclidean fixture | Moving source and causal propagation with separate ranging |
| Nuclear, strong and weak sectors | Resonant excitation counts imposed. No particle or nuclear force derived | A controlled decay branch and an independently measured recoil |
| Gravitation, astrophysics and cosmology | No gravitational field equation, expansion or derived G, c or ℏ | Predict a signed response of matter and radiation to measured stress redistribution |

The source's 24 energy units are partitioned among pump and stores, carriers, detector storage, latch and reversible reservoir. A separate constant relative recoil offset cancels. At exit the symmetrized bond contribution is disconnected with opposite work. Its total equals the remaining kinetic plus detuning shift. In the bent middle case this requires .51521 source units. The cumulative bond ledger is separate from the kBT refresh units. There is no supplied conversion between the two scales. No microscopic stress tensor or dissipative measurement of the source reservoir has been made.

## Reproduction

Unzip the archive, enter LAW-0091 and run `bash verify.sh`. [Environment](environment.txt). The replay validates all three registrations and regenerates the results, plot, formal checks and audit in a clean directory. Byte hashes are version-sensitive.

* [Primary protocol](protocol.md), [forecast](predict.py), [instrument propagation](propagate.py), [memory simulation](read.py), [scores](score.log) and [audit](audit.log). Balance and timed calculations use the two previously distinct graph implementations from LAW-0090. Maximum exit discrepancy was below 8 × 10⁻¹¹. Timed quadrature extends to 208 with residual below 6 × 10⁻¹² and checks the bend to 224. [Direct data](direct.json) contain pilots, five fixtures × three outlets and refinement. [Readings](readings.json) give raw, X-weighted and inverse-gate counts, perfect then .85 efficiency, in protocol order. The logical subspace reduces each product to a two-branch operator. The deterministic simulation of 243,793,920 attempts in aggregated draws uses a conservative simultaneous 99% mean radius .00993 and M radius .03972. Largest observed sampling error .00351. No calibration uncertainty is included beyond the stated controls.
* [Band predictions](band.py), [finite propagation](chain.py), [channel scores](band.log) and [snapshots](chains.json). Snapshot fields are far left, full left, central pair, full right, far right. [Rail forecast](transfer.py) and [full spin check](rail.py) yield [energy, signed and bare correlations](rail.json).
* [Lean](Reader.lean) checks 26 statements including fair-bit relabeling, conditional calibration obstruction, finite classical storage and alternating signs. [Z3](reader.smt2) checks 13 exclusions and three witnesses for calibration, refresh, bound states and phase retrieval. [Log](solver.log). The open-system equations, spectral integrals, spin-chain identity, entropy argument and physical premises remain outside the formal proofs. All calculations share one author. No external replication or experimental data. Manuscript on hold. No canonical allocation.
