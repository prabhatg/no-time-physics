# What can a finite selector decide?

[Main plan](plan.md) · [Agent B #451](https://github.com/prabhatg/no-time-physics/pull/451) · [Additional forecast](extra.md) · [Arb pulses](pulse.log) · [All 132 orders](sources.log) · [Detector risks](efficiency.log)

## A finite-energy choice at the sink

**Analytical reduction, certified bounds.** Keep the [previous gauge contest](../../LAW-0207/color/transport-test.md) on every original 4D Poisson order. Conditional on k incoming two-link paths, assign a single neutral excitation to a source state |0⟩. Give the k path registers and the source the same bare energy 6h. Use the one-excitation Hamiltonian

    H = 6h I + h Σᵢ gᵢ (|0⟩⟨i|+|i⟩⟨0|).

All gᵢ=1, except in a control where g₁=2. The normalized bright state is proportional to Σgᵢ|i⟩. The orthogonal registers decouple. With K=Σgᵢ² equal to k or k+3, the two active energies are (6±√K)h, positive over 6≤k≤29. The registration probability after one pulse is sin²(√K hτ) with ℏ=1. Conditional on registration path i wins with probability gᵢ²/K, unchanged by any common pulse-duration error. A failed ideal basis measurement returns the source state. Try at most 12 times with hτ=.25±1%. Use no calibration of the pulse duration to the individual sink.

[Arb results](pulse.py) bound the entire pulse interval by monotonicity below π/2. The largest timeout is below .009001 at k=6 without intervention, while 11 attempts can exceed .01. Across 11,917 eligible held-out sinks the expected number of timeouts is at most 35.417 without intervention and 2.486 with it. These are bounds on expected counts, not realized histories. A missing six-path sink remains missing.

The bare prepared energy is 6h per fresh attempt, so even replacing the excitation each time costs at most 72h in that ledger. Reuse is possible under the assumed ideal readout. The coupling has zero initial and final mean in the basis states. The pulse generator, switching, path-completion signal and readout are external. A record of the first successful attempt and path or timeout needs at most 349 states for k≤29. The earlier relative center phases can be drawn with five fresh fair bits per losing path, assigning 30 of 32 symbols to identity. A uniform winning transport also costs a fresh trit. For equiprobable independent inputs the entropy scale for erasing these random registers is k_B[(k−1)5 log 2+log 3] before any recycling. No total work bound on time control, erasure or the gauge source is derived.

## Selection, two areas and the six-path proxy

Use distinct paths 1,2 for the pair and disjoint triples 123,456. With w=29/32 the path-pair mean is w²+(w−w²)P where P is the probability either path wins. At k=6 this changes from 435/512 to 667/768 on intervention. The change exceeds .01 at 11,858 of the 11,917 eligible sinks. The previously identical [symmetric closed action](../../LAW-0207/selector/README.md) predicts no change **if** uncoupled to this intervention. An action given a matching dependence on the bias still mimics the hidden choice. The perimeter and one-weight closed-triangle rivals remain separate controls.

Write x=1/w−1 and let Q,R be the respective probabilities the winner belongs to either triple. The two baryon proxy amplitudes are w³(1+xQ) and w³(1+xR). Their joint amplitude is w⁶[1+x(Q+R)]. Because Q+R≤1 their ratio to the product is above .997 and no greater than one. At k=6 the ratios are 3712/3721 and 464/465. Conditional on the actual winner, the relative phases on disjoint triples are independent. The small apparent repulsion disappears. The 1% binding gate fails. Dynamical confinement is untested.

## Reach on all 128 held-out histories

**Numerical generation with certified finite graph counts.** [Rebuild](sources.py) the very same events, keep all role counts and verify each original source's six-path multiplicity. Before selecting color outcomes, try every ordered endpoint pair in sorted lexicographic order and take the first with k≥6. For covers L the counts are entries of L². A second apparatus permits a direct hop between any strictly related events R, including redundant ones. Its counts are entries of R². Each chosen count is rechecked by intersection.

| Preparation | Original | Held out | Remaining failure |
|---|---:|---:|---|
| Fixed source, covers | 4/4 | 124/128 | Four cases at n=128 |
| Reselect endpoints, covers | 4/4 | 127/128 | n=128,r=12021 has at most four paths |
| Reselect endpoints, all causal hops | 4/4 | 128/128 | None geometrically |

With all causal hops the previously failing history has nine paths at endpoints 0,117. Across both new preparations every selected k lies in [6,13], so both pulses and the .01 intervention difference apply to each. This is availability with more resources. No new events were sprinkled, but finding the eligible source requires a prior global map or repeated preparations. The third test changes allowed communication. It is not a repair of a failed cover-only forecast. Pulsed timeouts remain possible on every available history. The old 127/128 two-area coverage and 27/128 physical-tube gate are unchanged. Pulse time and the lattice metric are supplied, while the path counts come from order. No physical length calibration or emergence follows.

## The randomized selector against half throughput

**Certified, [independent risk calculation](efficiency.py).** Keep the [873-herald protocol](../../LAW-0207/selector/README.md). At ω=5/4 each line of squared mass t and weight w radiates proportionally to w(ω²−t)^(3/2). The common line is (1/4,1). The target adds (1,1/16), the split adds (25/32,25/1024) and (39/32,39/1024). Route to A using the original Lorentzian selector centered at 1. After a miss route to B on either split-filter success. Randomize physical ports independently after sorting and undo the labels in the ledger. Count timeouts and keep all other readings. Each line's effective efficiency is the mean over ports. Assume independent identical heralds and efficiencies between 1/2 and 1 after randomization.

Let p be the informative probability (A or B) per herald and z the wrong-label probability conditional on an informative detection. For the first three informative labels the exact timeout-inclusive error at cap N is

    T = Pr[Binomial(N,p) < 3],    error = T + (1−T) z²(3−2z).

The time of the third detection is independent of its three labels under this sampling model. The heavy lines have a common label ratio within each hypothesis. More heavy transmission raises p and lowers z. Set heavy transmission to 1/2 for a worst case. More light transmission increases both p and z. Enclose the risk over 1024 cells of light efficiency by pairing each lower endpoint's T with its upper endpoint's majority error. Point evaluations give lower witnesses. Arb logs floor at 10⁻¹² except outward brackets.

| N=873 | Constant half error | Uniform upper | First passing uniform cap for that hypothesis |
|---|---:|---:|---:|
| Target | .01766049 | .01961130 | 824 |
| Split | .02398450 | .02398521 | 867 |

The exact rule first passes both .025 gates at **867** heralds under these hypotheses. At 866 a split witness exceeds .0250588. This improves the old conservative union certificate. The original 318 trial loss obstruction stands. Using constant half alone to bound all efficiencies initially failed for the target at N=818. Its worst risk exceeds .02576.

**Counterexamples.** A persistent whole-run shutter closed with probability 1/2 gives half throughput marginally while both spectra generate identical silence at least half the time. Even allowing a decision on timeouts gives minimax error ≥1/4. Uncalibrated upstream losses can assign each label the other model's ideal probability as efficiency, matching every recorded label and all silence. Physical-port randomization does not repair either failure. The costs of heralding, acceptance calibration, sorting and reset remain external. A fundamental metric remains possible.
