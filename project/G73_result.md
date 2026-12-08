# G73 · A local mark is readable at a second detector after the first reads blank

At model time 3.55103, 58.3052% of unmeasured launches yielded a blank original detector and a marked distant receiver. A stronger test measured the order explicitly. On 8.3529% of all launches, the original detector read marked at .597671, both instruments read blank at 3.35103, and only the distant receiver read marked at 3.55103. These probabilities refer to distinct experiments. Intermediate reads change the quantum state.

## Which event does each probability establish?

The original G72 pointer flips when its excitation crosses one local bond. A separate carrier excitation starts at a charged source in a blank internal state. When it crosses the original detector, a fixed local hopping interaction adds the detector bit modulo two to the carrier bit. The receiving instrument stands 1.04 model length units, or 26 lattice pitches, beyond that pickup. A second fixed interaction writes the carrier bit to a stationary receiver as it enters the terminal. The receiver can be read locally. The two records are generated during propagation without an externally scheduled copy or measurement. The evaluator supplies the times of inspection, spatial layout, coupling strengths and common preparation.

The original detector’s uncoupled recurrence time is T=3.35103216. With the copy interaction present, it read blank on 99.6500% of launches at T. At that instant the distant receiver was already marked on 32.2764% of launches. The primary final snapshot, taken .20 model time units later, therefore includes arrivals on both sides of T.

| Original detector | Distant receiver | Probability at 3.55103, all launches |
|---|---|---:|
| Blank | Blank | 24.6794% |
| Blank | Marked | 58.3052% |
| Marked | Blank | 4.9936% |
| Marked | Marked | 12.0218% |

For the two-read audit, 67.4591% of launches gave both blank at T. Propagating that unnormalized branch and requiring only the distant bit to be marked at T+.20 gave 9.0047% per original launch. In the three-read audit, 8.3529% of all launches satisfied the added earlier detector-mark requirement as well. These histories certify the observed order for those interventions. A blank intermediate reading cannot exclude a still earlier, unobserved mark that was erased. No continuous first-arrival distribution is assigned.

| Nominal free-carrier transfer time | Only distant marked at final read | Both blank at T, then only distant marked | Original marked early, both blank at T, then only distant marked |
|---:|---:|---:|---:|
| 3.6, held out | 81.1253% | 5.7812% | 5.2368% |
| 3.8, reference | 58.3052% | 9.0047% | 8.3529% |
| 4.0, held out | 29.9285% | 6.8781% | 6.0832% |

All runs include misses. All three configurations cleared the frozen final-snapshot target of 13.422646% and the two-read history target of 5%. No control with disabled pickup, disabled delivery, an empty detector or an empty carrier produced a marked distant receiver. The transfer-time change rescales the carrier hopping while the detector, read times and comparison thresholds remain fixed.

## Quantum construction and limit of the memory

The test system uses the G72 17-site rail at occupied bandwidth 24, a 33-site carrier, reduced action ℏ=.8, and unitary nearest-neighbor hopping. For N+1 sites, diagonal W/2 and hopping −W√((k+1)(N−k))/(2N) give equally spaced bare eigenvalues. Set the carrier W to 32πℏ divided by the chosen free transfer time. Coupling the two channels can change their joint spectrum. Energy and timing claims here use the stated generator and mean excitation energies. The mirror arm has the identical preparation and independent dynamics. The arm count in the field is two, and the probability denominator is one launch of the designated test arm. [Spin-chain transport benchmark, Christandl et al.](https://doi.org/10.1103/PhysRevLett.92.187902)

Outcomes were first computed on the invariant subspace where the original bit is the side of its bond and the receiver bit equals the carrier bit at the terminal and is zero upstream. A sparse simulation retaining all three bits separately gave the same joint distributions. An independently constructed solver diagonalized the two carrier-X sectors. It agreed on all four outcomes for the primary and two history tests at all three transfer speeds, with maximum deviation 6.50×10⁻¹⁵. These are deterministic probabilities under the specified Hamiltonian, with no sampled trials.

The invariant subspace also identifies the remaining memory limitation. If the carrier leaves the terminal on a reverse hop, the same local coupling undoes the write. In a post-primary unmeasured time scan at 7.6, the distant-mark probability had fallen to 5.38×10⁻⁸. G73 establishes finite-time delivery of a locally readable bit. A detached, long-lived archive following departure would require a distinct storage mechanism.

## Two gravity probes with source depletion and recoil

At the primary read, the source had lost 10.5822043 of its initial 10.5822068 model energy units on each arm. Of the amount released, 3.1241029 remained in flight and 7.4581014 occupied the terminal. Each detector rail also carried mean excitation energy 12. The calculation counts the same carrier energy as it moves from source to guide and receiver. The stationary comparator puts it all at the source. The output below uses the full unmeasured ensemble. Each probe averages its own exposure beginning after the nominal propagation from the receiving bond.

| Signed relative y acceleration per unit separation, in inverse squared model time | Negative-y probe | Positive-y probe |
|---|---:|---:|
| Charged source held, original detector runs freely | +0.004190876 | +0.007956762 |
| Carrier launched, all recoil bodies held fixed as a diagnostic | +0.004100856 | +0.004802189 |
| Carrier launched with source, terminal and guide recoil | +0.004351449 | +0.007420014 |
| Full launch minus charged-source control | +0.000160573 | −0.000536748 |

The last row compares preparations of equal initial energy. Relative to the all-clamped diagnostic, including recoil added +.00025059 and +.00261782 to the two heads. The source-depletion density contribution alone was −.00369628 and −.00782864, respectively. The remaining carrier, terminal, guide-stress and body terms enter together. Only the conserved complete source has a stand-alone gravitational interpretation. Narrower exposure or different head locations would define other observables.

For the +x copy the source impulse was −.2116441 and the terminal impulse was +.1491620 at the primary read. Carrier energy transport carried momentum +1.1509369; the detector rail’s momentum changed by −.0059452 relative to free evolution. The balancing guide carried −1.0825096. The signs reverse in the mirrored copy. The endpoint and guide kinetic energies were .00111986, .00055624 and .01465052, respectively, paid by equal decreases in each body's internal rest energy at fixed total body energy. The supplied coefficient η=.02 relates endpoint impulses to local cumulative energy transfer. Halving it to .01 gave active-minus-held tides +.00059020 and +.00028210. The sign at the positive head therefore depends on the recoil law in this apparatus.

## Field assumptions and numerical check

The rails lie along x at y=.25 and the heads at y=±2. Use c=1, G=.001, signature −+++, retarded linear gravity, no incoming perturbation, a .12-radius aperture and .24 exposure. The reference material contribution is evaluated at each actual head window. For both channels the bipartite hopping phases make the real energy expectation of each hopping bond vanish. On-site energy populations then give the complete mean quantum energy density, including copy-induced changes in the original detector. A finite mirrored guide ballast balances the change in energy-transport momentum of the two rails relative to their charged idle state. Its internal longitudinal response is specified through the conserved one-dimensional source completion in guide_completion.md.

Writing F for the second spatial primitive of density, the current −∂t∂xF and stress ∂t²F satisfy local conservation identically. Each inertial body of fixed total energy A follows Xdot=p/A. A moving smooth profile contributes the shift of its full density relative to the stationary body, the acceleration stress and the kinetic stress. The mirror cancels the exterior force, and the full active-minus-held energy and first moment are constant. The metric components h00 and hyy are retarded integrals of density plus and minus axial stress. Their derivatives give the signed relative head acceleration. The probe windows and the three-body momentum history are in heads.csv and ledger.csv. Boundaries and the parent material solver are preserved in the archive.

This is a one-way mechanical and gravity calculation. Endpoint response, the ballast and vanishing transverse stresses are apparatus assumptions. At the read the source and guide centers have shifted −.03358 and −.31900 on the designated arm. The hopping coordinates are held fixed during the quantum calculation. In particular the effective ballast trajectory supplies an energy and stress ledger without a microscopic elastic realization or feedback on the copy probability. Initial charging hardware, verification instruments and nonlinear gravity are outside the comparison. The differential probe predictions model mean fields, not gravity conditioned on a particular observed history.

The first field grid missed the declared 2×10⁻⁶ tolerance. Its total discrepancies versus the initial refinement were 3.35×10⁻⁶ and 1.32×10⁻⁵. Both original tables and the original grid implementation are preserved in initial_resolution/. Increasing the spatial and exposure quadrature resolved the moving body profiles. A second method then halved the time step, increased quadrature and directly differenced the integrated metric. The two final total discrepancies were 1.68×10⁻⁸ and 7.17×10⁻⁸, below the original tolerance. This is numerical agreement for the same stress and gravity laws. Formal checks cover copy algebra, energy transfer, momentum balance and invariant-mass algebra; the dynamical probabilities and field integrals are numerical.

## Replay and next comparison

Run bash G73/replay.sh after extraction. joint.csv has every four-outcome distribution and sequential branch mass. Choose flight=3.8, control=on, read=primary for the main result or three_read for the ordered audit. heads.csv uses eta=.02 and clamped=False for the two signed predictions. independent_joint.csv and field_checks.csv contain the independent comparisons. In the figure the vertical lines mark T and T+.20, and the point marks the primary joint result.

G74 should let the carrier pass through the receiver into a separate outgoing path. Interrogate the local receiver after independently establishing that the carrier has departed and the original reads blank. Measure overwriting and false records on reverse passage and include the energy and stress of the added storage element at both probes.
