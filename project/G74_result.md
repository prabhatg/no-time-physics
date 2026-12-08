# G74 · A distant receiver keeps a mark after the carrier leaves

At the reference read, 81.8892% of simulated launches had all three properties together. The original detector was blank, the distant receiver's stationary memory was marked, and the carrier occupied a positively identified downstream site. To numerical precision the carrier's own internal bit was blank in that joint outcome. In a separate sequence, 80.2247% of initial launches satisfied all three conditions at both reads, .20 model time units apart. No tested empty-input or disabled-write control produced a false memory mark.

## What changed since G73

In G73 the terminal bit could be marked only while the carrier occupied the terminal. G74 leaves that receiving station in place, adds sixteen carrier bonds beyond it, and gives the receiver its own three-site memory. A stored excitation begins at the reserve site R. Forward passage at the write bond swaps the carrier's internal bit with the local R/M register. A marked carrier and a blank memory therefore leave the encounter with a blank carrier and a written memory M. The swap is reversible. A third stationary site L exchanges amplitude with M at a fixed coupling g and represents a coherent storage error. Only occupation of M counts as a readable mark. The reverse interaction can overwrite the memory on a later passage.

The G72 detector is the original 17-site rail of bandwidth 24 and has its pointer at the bond entering site 3. The G74 carrier is a 49-site rail with a fixed pickup at the bond entering site 6 and a fixed deposit at the bond entering site 32. Its enlarged Hamiltonian uses the same engineered hopping profile with a nominal end-to-end parameter f=4.4. Sites 36 through 48 constitute the downstream witness. Even the nearest of those sites lies three pitches beyond the outermost memory site. Counting requires finding the carrier there. A blank read, a missing carrier and a carrier on the source side each fail the departure condition. Neither an external copy pulse nor an externally called storage operation acts in the primary evolution. The solver uses prescribed inspection times, positions, hopping strengths and reduced action ℏ=.8. The spin-rail transport is an established model input. [Christandl et al., engineered spin-chain transport](https://doi.org/10.1103/PhysRevLett.92.187902)

## Joint distribution and retention

The reference coupling between M and L is g=.08. The first audit is at T=3.35103216, the isolated original-detector recurrence time. B=T+.20=3.55103216 is the primary read. Both are in inherited model time units. The table gives all launches with no prior measurement.

| Original at B | Distant memory at B | Carrier downstream | Carrier elsewhere |
|---|---|---:|---:|
| Blank | Marked | **81.8892%** | 0.0246% |
| Blank | Unmarked | 1.0190% | 0.0357% |
| Marked | Marked | 16.7263% | 0.0093% |
| Marked | Unmarked | 0.2157% | 0.0801% |

The rounding is for display. About 98.65% of all launches had a readable distant memory even though the original had already started writing again on part of the ensemble. Stronger time-order requirements give distinct results:

| Separate measurement sequence | Probability per original launch |
|---|---:|
| Memory marked and downstream carrier seen at T, then all three conditions at B | 81.3227% |
| All three conditions at T and all three again at B | 80.2247% |
| Original marked at .5976712, memory marked and carrier downstream at T, then all three at B | 77.4385% |

In the first of these sequences, 98.0804% of launches qualified at T. Among those launches, 99.9576% still had a marked memory at B. This conditional percentage concerns the memory reading alone. The original is a working clock-like detector and can have ticked again on that branch. These are separate ensembles with explicitly modeled projections. They give operational repeat-read probabilities. They do not assign continuously observed trajectories to the unmeasured ensemble.

## Is the carrier required to maintain the mark?

A post-primary control took the branch with all three conditions at T and severed the upstream link between sites 33 and 34. The carrier was entirely downstream before the cut. The stationary memory then evolved independently with exact retention cos²(gs/ℏ) at delay s. At s=.20 the isolated prediction was 99.9600% and the direct simulation agreed within 1.34×10⁻¹⁵ in probability. Leaving the link intact gave 99.9576% retention on the same initial branch. At any specified time in that interval, the probability of finding the intact carrier back at or upstream of site 33 was at most .1221%, including a grid interpolation allowance. The cut is an intervention in this secondary audit. Its apparatus and energy are outside the primary gravity prediction.

The reference behavior transferred to two held-out transport settings. At f=4.0 and 4.8 the primary three-way probabilities were 81.1541% and 79.7392%. Their repeated mark-and-departure sequences ending in the three-way outcome were 81.4566% and 66.0881% per launch. Holding f fixed and increasing g from .08 to .8 reduced the primary outcome from 81.8892% to 32.0096%. Disabling leakage gave 82.6019%. A physical memory coupling therefore changes the result even after a carrier has reached the outbound lead.

The finite rail has a return path. At model time 8.8 the reference memory mark probability was only .8091%. With leakage disabled it was .0005925% at that late read. On a reverse crossing a blank carrier meeting a marked memory can take its bit back and restore the reserve. G74 establishes retention after departure over a specified interval. This memory does not establish indefinite storage against a returning carrier.

## Both gravity probes with the installed memory

The negative-y and positive-y probes read signed relative y acceleration per unit separation, in inverse squared model time. The ensemble used to predict gravity is the unmeasured preparation. The common reference subtracts inherited inactive hardware, while retaining the newly installed memory body and reserve explicitly. Each of two mirrored arms contains one memory body of total energy 8 and one storage excitation of energy 2. The static memory-body terms at the two probes are +.001343750 and +.001859063. The initially charged reserves contribute a further +.000343782 and +.000481376, respectively. Every row below uses the same installed hardware.

| Reference head predictions | Negative-y probe | Positive-y probe |
|---|---:|---:|
| Charged carrier held at source, memory in reserve, original running | +.0069704974 | +.0126102110 |
| Carrier launched, same hardware, memory write disabled | +.0029650797 | +.0060356197 |
| Memory written, its mount held fixed and recoil taken by the guide | +.0029480587 | +.0059954211 |
| Memory written and freely recoiling in the model | **+.0029651161** | **+.0060359909** |
| Write enabled minus disabled, both with free mounts | +3.63×10⁻⁸ | +3.71×10⁻⁷ |
| Free memory minus clamped memory, write enabled in both | +1.71×10⁻⁵ | +4.06×10⁻⁵ |

The small differences between write enabled and disabled arise after compensation. Moving the excitation from reserve to mark changes its energy dipole. The free storage mount recoils in the opposite direction, leaving the combined memory subsystem's first energy moment fixed. The expanded source and the whole carrier/detector dynamics still affect the retarded heads. Holding that mount fixed sends the required momentum to a differently placed guide. It changes each head substantially more than toggling the write with the physical mount free. The differences are estimates for the stated support law and geometry. They establish no experimental sensitivity to a single bit.

At B the energy per arm was .009823 in reserve, 1.972987 at the written site and .017190 in L. The memory reserve had given up 1.990177. The excitation’s positive momentum from local energy transfer was +.00146066 and the storage body's impulse was −.00146066. Its displacement was −.0100368 and its kinetic energy 1.33×10⁻⁷, paid by an equal debit in internal rest energy. The carrier source retained .00000217 of its original 13.708768; 13.562993 were in flight and .145773 at the far end. Source, end and guide impulses, and the recoil-induced redistribution of the moving body energy, enter the field. Merely adding the stored-bit energy to a still-charged reserve would double count it.

## Scope of the field calculation

We use the G73 retarded linearized gravity benchmark on 3+1 Minkowski spacetime with c=1, G=.001, no incoming perturbation and signature −+++. Both finite probes are centered at y=±2. Their .12 apertures and .24 exposures sample windows beginning after a nominal light announcement from the write bond. Their exposure centers are 6.204750 and 5.773346. The original matter contribution is evaluated in each actual window. The measured sign is the relative tidal acceleration per unit y separation.

The quantum energy density includes the memory hopping and controlled deposit bonds. For these prepared states the hopping terms have zero real expectation because amplitudes on adjacent configurations are in phase quadrature. Thus the modeled populations multiplied by their respective on-site energies furnish the full mean quantum energy. The mirrored longitudinal stress and current follow from the spatial primitives of that density and the moving-body profiles. The memory mount obeys p=−d(Σxᵢuᵢ)/dt and Xdot=p/8; all four support bodies pay their kinetic energy from internal rest energy at fixed total body energy. This closes energy and momentum for the effective source. With the memory clamped the guide supplies its compensating momentum. The components in heads.csv are bookkeeping contributions to the complete source.

The material motion is one-way. The quantum graph and interactions are held at their design coordinates while the support energy shifts in the gravity calculation. In particular the guide shift is −.5771 on the designated arm at B. Its supplied ballast response and the choice of zero transverse stress do not specify a microscopic elastic material. Other supports, retuning the carrier to a different speed, or including verification hardware could change the heads. These are first-order ensemble fields. No gravity measurement on an individual successful history is inferred.

## Numerical evidence and reproduction

The two Hamiltonian constructions propagated 54 eight-outcome distributions, including the held-out settings, weak and strong leakage, and four negative controls. The independent explicit-detector encoding differed by at most 3.34×10⁻¹⁶. The memory-isolation audit also has a closed-form two-level check. Six Lean statements and three Z3 queries verify the deposit and reverse operation, discrete separation, and elementary bounds and ledger identities; they do not formally verify the dynamics or gravitational model.

Refining the source, space and time quadratures and directly differencing the retarded metric changed the primary full active head totals by 2.15×10⁻⁸ and 7.63×10⁻⁸. The paired active-minus-bypass errors were much smaller, 7.52×10⁻¹⁰ and 3.58×10⁻⁹. A further paired grid gave +3.63×10⁻⁸ and +3.71×10⁻⁷. Common-source cancellation matters here: the small differential signals were checked directly, not inferred from the tolerance on a single absolute head. These are convergence comparisons, not certified continuum error bars. The exact probabilities contain no sampling noise or empirical data.

Extract the archive and run bash G74/replay.sh. In joint.csv choose flight=4.4, g=.08, control=on and read=B. The requested quantity is p011. The repeat and ordered rows retain unnormalized branch masses. In separation.csv, two_triples_per_launch requires all three conditions at both reads. In heads.csv select case=active and use launch_total for each side. ledger.csv, field_checks.csv and paired_refinement.csv provide resource and numerical audits. The figure's dotted lines mark T and B. The next discriminating test is a locally routed return that bypasses the write link: inspect the memory on the returning carrier's encounter and include the routing device and its recoil in the same two head predictions.
