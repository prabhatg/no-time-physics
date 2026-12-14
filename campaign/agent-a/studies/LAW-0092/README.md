# LAW-0092 · What changes when a clock keeps a history?

[Issue #259](https://github.com/prabhatg/no-time-physics/issues/259) · [First freeze](https://github.com/prabhatg/no-time-physics/commit/39fb1d47df30946865a73d9608b916fbb07b35d4) · [Battery freeze](https://github.com/prabhatg/no-time-physics/commit/de58f0d1fc2c30ab410d754bec22341b50457c65) · [Correction freeze](https://github.com/prabhatg/no-time-physics/commit/e4c43066d1f509d25a25cf3c20a65a76dcd6c155) · [Replay](../../archives/LAW-0092-replay.zip) · [Checksum](../../archives/LAW-0092-replay.sha256) · [Next](next.md)

**Copying a record changed the next reading even when the physical registers returned to the apparatus.** With seven reference excitations the fourth signal parity was −0.41316 when the reader was left alone and +0.00200 when a copy was kept after each pass. No person needs to inspect the copy. The extra memory keeps alternatives distinguishable.

The phase comparison used number measurements and local exchanges with finite stores. A common idle duration canceled. An extra delay on one arm preserved the first reading but shifted later parity by as much as 0.18329 in fresh tests. The first receipt cannot determine the action on the return path. A time description and an encounter description can both supply that action. The comparison does not decide whether fundamental time exists.

![At the fourth return the closed signal separates from the logged and fresh cases, which have different work costs](comparison.svg)

## Building a reference from definite charge

[LAW-0091](../LAW-0091/README.md) required prescribed transverse readout axes. Here a different instrument compares an excitation with a reference made by splitting N excitations between two stores. Initially one signal is occupied and the other is empty. The total charge is always N+1. An exchange splits the signal. Each end mixes only states with the same local total charge. The two ends can act in either order. A comparison of their number bits gives parity P, the probability of equal outcomes minus the probability of different outcomes. Empty and doubly occupied outcomes count. Unused excitation remains in the stores. No receipt selects a successful port.

For real splitting amplitudes cⱼ and relative link sign s, the first signal is

    P = s Σ cⱼ cⱼ₊₁,     cⱼ² = binomial(N,j)/2ᴺ.

Only adjacent reference occupations can finish in the same local charge sectors on opposite paths. Their interference survives. At a vacuum boundary the other end is balanced, giving no extra constant term. The [audit](audit.py) checks the complete compressed parity operator, including boundaries. For complex amplitudes the overlap enters as the real part with the appropriate link phase.

| Reference excitations | Positive sign | Negative sign | Positive sign including 1/8 launch loss |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 |
| 1 | 0.50000 | −0.50000 | 0.43750 |
| 3 | 0.80801 | −0.80801 | 0.70701 |
| 7 | 0.92783 | −0.92783 | 0.81185 |

A sharp unsplit store, independent randomization of the reference occupations' phases and an unread perfectly distinguishing path mark give zero on the first trial. Undoing the mark before analysis restores interference. Reversing both signal and reference signs on the same arm changes no reading when the inverse route is included. Changing only the signal sign changes the phase around the loop. Basis rephasing of the internal wires and exchange order were checked separately. An isolated transmission probability cannot determine the sign. Predicting the held sizes requires an actual one-excitation closed comparison on the signed edge or equivalent physical input. The code uses its ideal sign. No open-link inference is claimed.

**Resource limit, derived after the primary test.** For the fixed number-only reader with one balanced signal, the compressed parity operator is half the adjacency matrix of a path with N+1 vertices, up to sign. The sine vectors with zero boundary values give maximum absolute expectation cos(π/(N+2)), including mixed reference states. Reaching 0.99 therefore needs at least **21 reference excitations**. A rational-amplitude witness after normalization reaches 0.99068594 at N=21. The prescribed binomial splitter first exceeds 0.99 at N=50. This is a single-use bound for these contacts, not a universal resource minimum. The optimal state preparation has not been physically implemented here.

The exact arithmetic check uses the leading determinants of 99 I minus 50 times the adjacency matrix. They obey D₀=1, D₁=99 and Dₖ=99Dₖ₋₁−2500Dₖ₋₂. Every determinant through dimension 21 is positive. At dimension 22 it is negative. The positivity criterion and path spectrum are analytical. Lean checks the determinant signs through the boundary and the integer witness. Z3 checks the Schur elimination identity.

## Three ways to use the same reader

A pass consists of contact, transport, local exchange, return, writing two signal bits by XOR onto memory F, and swapping F with thermal partners D. Each of four memory bits starts excited with independent probability 1/16. Reporting a closed trajectory at different passes means separate preparations read only at the given endpoint. The observer does not measure a single run repeatedly without disturbance.

| Seven excitations, positive loop | Inspect only at end | Copy D each pass | Replace D with fresh partners |
| --- | ---: | ---: | ---: |
| P on pass 1 | .927828 | .927828 | .927828 |
| P on pass 4 | −.413157 | .002003 | .002003 |
| P on pass 32 | −.326794 | .000030 | .000030 |
| Net refresh work by pass 32, kBT | 2.58116 | 2.36954 | 73.09859 |
| Entropy retained, nats | .93517 | 5.68512 | 3.84770 |
| Extra resource for 32 passes | None in the circuit | 64 blank bits | 64 thermal bits |

These three columns use the same initial signal and finite reference. Fresh partners alone never replenish the reference. In the closed case the fourth sign can differ from the first even with unchanged hardware. With an initially empty reference the first parity is zero but closed reuse can generate correlations. At the fourth pass it gave −0.625 for either sign. This is not a sign measurement.

**What the work comparison means.** Copying D after each swap makes the two-bit number histories orthogonal. Replacing the partners also removes cross terms between different outcomes. Given a fixed incoming classical F, different signal bits write distinct XOR values. Summing over newly separated histories therefore gives the same reduced signal and token evolution in both cases. Across all 32 passes the four port probabilities agreed to the stored precision. The exported memory parity could differ by 0.06767. The closed instrument instead allows histories that end in the same two returned registers to interfere.

The memory gap is Δ=kBT ln 15. Each quench and swap costs Δ times the change in D population. Reuse telescopes to an absolute bound 2Δ for net work. Negative individual steps occurred. This is recovery of previously stored energy, not generation of free energy. In the fresh case each pair leaves and costs accumulate. The numbers exclude the source preparation, gate synthesis, stabilization, interrogation and production or resetting of the extra bits. They are not total costs of running a laboratory clock.

For the closed system the entropy of all retained modes stays at 4h(1/16)=0.93517 nats. With coherent copies, including the initially blank history, the joint entropy is also 0.93517. In the example the omitted tape alone has entropy between 4.74996 and 6.62029 nats by the entropy triangle inequalities. With 64 initially independent thermal bits the joint initial and final entropy is 68h(1/16)=15.89783. The discarded partners have entropy between 12.05013 and 19.74553. These are bounds, not reconstructed tape spectra. See the [ledger](account.log). An increase in retained entropy depends on which degrees of freedom are excluded.

## Replacing switching work with a finite energy store

The [second registration](battery.md) adds a local ladder at each end. F has zero gap, D has gap Δ and the ladder holds integer multiples of Δ. Exchange the written bit f with d while sending the battery level w to w+d−f. If there is no such level leave the pair unchanged. This is an involution. With sharp starting level one, w+d=1+d₀. Every allowed input succeeds with levels 0,1,2. Fewer levels cannot support both unit directions from one fixed initial state. This minimum concerns the specified exchange without side supplies. The combined battery and partner energy is conserved locally in every basis transition.

For the unobserved three-level batteries the initial thermal bits are diagonal. Within each initial charge block the work labels are fixed by the current D labels, so they carry no extra independent history. The finite model reproduced the closed predictions. Copying each local battery number after each pass reproduced the logged predictions. Copying just their sum left some alternatives indistinguishable and changed parity relative to separate copies by up to 0.07209. On the six initial battery cases a forward sequence followed by all inverse gates restored the signal and reference with probability one without logs. With local copies left behind this ranged from 0.08355 to 0.12364. Reversing without a retained history does not leave a usable report.

**A failed prediction and a coding error.** The original two-level reduction let forbidden zero columns overwrite valid amplitudes. Its maximum absolute discrepancy was 0.1970 across metrics. The full permutation and [original failure](battery.log) remain intact. The [repair](repair.md) removes only forbidden columns and asserts normalization. On four fresh cases with N=5 or 8 it matched all five outputs within 6 × 10⁻¹². At least one local refusal reached 8.02% of trials in a pass. The independent calculation also disproved a separate physical forecast. On the original six cases the largest signal contrast shift due to shortening the battery was 0.0196523, below our registered 0.02 target. This miss stands.

## Which waiting is observable?

An arbitrary common wait gives a phase proportional to the fixed total 8(N+1). Independent waits on each D and battery pair also cancel when that pair evolves under its conserved sum. At one arm the signal plus reference charge is in a superposition. An additional residence of πℏ/8 there multiplies each amplitude by (−1) raised to the left charge. This physical return change preserves the initial receipt yet changes later interference. It is applied once on the return, unlike a basis change with compensating inverse factors.

| Fresh N and sign | Largest later parity shift | After one charge dephasing | Charge dephased each pass |
| --- | ---: | ---: | ---: |
| 5 positive | .18329 | .04913 | 0 |
| 5 negative | .06766 | .04879 | 0 |
| 8 positive | .14418 | .04846 | 0 |
| 8 negative | .12418 | .06271 | 0 |

Once-only dephasing removes sensitivity on the next receipt. Later encounters can recreate it. Repeated dephasing removes it throughout the tested cases by adding an unobserved charge history. The static rule uses the relative action as a sign. The timed evaluator uses an extra residence. They agree given that input. Neither derives it from isolated transmission, rod span or early counts. The first model's identity during idle intervals was consequential. A local ordering of operations, waiting for both inputs and energy-conserving gates are still supplied. A fully autonomous clock is open.

## Physics ledger

| Area | What was tested or supplied | Next discriminator |
| --- | --- | --- |
| Mechanics, waves and optics | Signed local paths, number mixing, recoil labels and opposite support momenta. Kinetic 3/(4m) per signal compensated inside energy 8. Total charge, signed support and storage checked each pass. | Independent load-dependent phase and impulse from one guide law |
| Quantum foundations and measurement | Fixed-charge reference and copied histories against closed exchange. Hilbert space, Born rule and local resonance supplied. | Autonomous readout and surviving records under reversal |
| Thermodynamics and many-body physics | Thermal bits, coherent reuse, returned work and entropy bounds. No complete heat bath or preparation engine. | Count control work and correlations during rethermalization |
| Electromagnetism and gauge | Relative sign invariant under joint internal basis changes. Couplings assigned, no dynamical field or absolute ℏ derived. | Field source with independent phase and energy measurements |
| Atomic, condensed matter, fluids and plasma | Ideal contact amplitudes and two carrier masses. No dispersion or medium dynamics derived. | Finite-band propagation through a loaded material |
| Relativity and distance | Rod survey checks squared spans 16/5 and 2/5 in both orientations. Geometry and return action varied independently. No speed limit inferred. | Moving endpoints and local causal arrival rules |
| Nuclear, strong and weak interactions | No nuclear force or decay calculation | Distinct decay and recoil observables with one action calibration |
| Gravitation, astrophysics and cosmology | No metric, stress response, expansion or G calculation | Independent radiation and matter response to the same full stress source |

## Reproduction and status

Unzip the [archive](../../archives/LAW-0092-replay.zip), enter LAW-0092 and run `bash verify.sh` in the [recorded environment](environment.txt). The replay checks all three freezes, preserves the failed score and rebuilds corrected tests, audits, proofs and figure. Floating-point bytes can vary with builds.

* [Primary registration](protocol.md), [history prediction](predict.py), [independent density evaluator](evolve.py), [scores](scores.log), [data](observed.json). Order is N=0,1,3,7, then signs +,−, then closed, logged, fresh, then pass. Each row starts with 00,01,10,11, signal parity, D parity, D population, support impulse, store charge and net work. Remaining fields are retained entropy, system entropy, reference entropy, outgoing D entropy, retained memory entropy, system-memory mutual information and kinetic shift. The first ten columns matched within 6 × 10⁻¹². The ten sampled settings used 262,144 trials each. The maximum parity error was 0.001872, within the simultaneous 99% radius 0.007616. No data came from a lab.
* [Original battery evaluator](battery_test.py), [corrected predictor](corrected.py), [fresh full model](ladder.py), [fresh scores](fresh.log). Metrics are signal parity, D parity and number, net work and the probability that at least one local swap was refused. Fresh mode order is ideal, short, extra return, then both phases with one and repeated dephasing, then local logging.
* [Lean](Loop.lean) checks 23 statements including the determinant certificate, integer witness, battery bounds and scaled separation. [Z3](loop.smt2) checks 11 exclusions and three witnesses, with [solver checks](verify_z3.py) and [numerical witnesses](account.py). The quantum mapping, positivity argument, entropy bounds, floating point results and interpretation are outside these formal subclaims. Separate implementations share assumptions and one author. Independent review pending. No T/G allocation. Manuscript on hold.
