# LAW-0094 · Where does the first particle go?

[Issue 263](https://github.com/prabhatg/no-time-physics/issues/263) · [Primary freeze](https://github.com/prabhatg/no-time-physics/commit/9fdfb1badaa6251983f7b4e0ba3bc14c2f4b1398) · [Storage and energy freeze](https://github.com/prabhatg/no-time-physics/commit/f6071c3a446aec039fc13e82121e5105fc68cde3) · [Bounded repair freeze](https://github.com/prabhatg/no-time-physics/commit/0a52c64989c8733372417cda8b58993c87d4dce6) · [Archive](../../archives/LAW-0094-replay.zip) · [Checksum](../../archives/LAW-0094-replay.sha256)

**A static junction can release a stored charge when a second particle arrives.** In a bounded lattice model, well-separated inputs in either order released a pair on about 72% of launches. The junction needed an outgoing channel that could carry away information about the first arrival. The isolated passive trap we tested showed transient occupancy and no new permanent capture.

**The successful separated-packet law failed for overlapping inputs.** The simplest model had an unphysical energy tail. Replacing it with bounded propagation allowed backward scattering. At equal launch centers, the old prediction of zero signed contrast became +.03236. Swapping packet widths gave −.03236. Equal widths restored the null. These are theoretical predictions, not observed clock readings.

![Overlap changes signed contrast and backward weight at three bandwidths](arrival.svg)

## What counts as a reading

This experiment replaces the [third contact in LAW-0093](../LAW-0093/next.md). Two distinct excitations S and R approach a memory that holds one charge. Each has two internal alternatives called rails. The earlier arrival can deposit its charge and move on as a neutral herald. A later arrival can convert the stored and incoming charges into one traveling pair. A successful pair carries two output rail values. The clock observable C is the probability of 01 minus that of 10 per launch. Failure contributes zero. Two momentum readings use opposite signs on the two rails. They are correlated functions of the same ports.

The underlying local processes are reversible in the stable model if every outgoing channel can be returned. Losing access to the herald makes capture effectively irreversible for the charge subsystem. Returning the original state while erasing all copies leaves no experimental record. The stable memory, a leaky version and a one-body closed trap answer different questions.

## The strongest physical test

The [bounded model](bounded.md) gives each coordinate integer sites and hopping −1/2. At a single bond, crossing in either direction applies a local unitary rotation or its inverse. The Hamiltonian is static. The two rotations act on one common site and need not commute. Either one alone is removed by a basis change on one side of its bond. Together their product around the crossing is generally nontrivial. The Frobenius norm of their commutator is 2.46128. This is a property of the specified couplings. We have not established that it uniquely determines the observed residual.

In the five charge channels, let A be skew with forward entries A₁₀=a and A₄₂=b, B with B₂₀=a and B₃₁=b. The reverse entries have opposite sign. U_S=exp(A) and U_R=exp(B). Each directed shift with its link is an isometry on the infinite lattice. Its Hermitian hopping term has norm at most 1. With a total center energy of 16, the spectrum lies in [14,18] by the triangle inequality. In the asymptotic released channel the minimum individual energies are 2 for the herald and 12 for the pair before terminal analysis. The two internal kinetic allocations still leave at least 10. Separate channel energies are not simultaneously conserved at the interacting bond.

| Launch separation D | Bandwidth factor | Released | Backward side | Near bonds | C, opposite signs | S impulse | R impulse |
|---:|---:|---:|---:|---:|---:|---:|---:|
| −18 | 1 | .719968 | .000071 | .000006 | −.311548 | +.804413 | −.951795 |
| 0 | .6 | .712065 | .028867 | .001971 | +.009440 | −.024373 | +.028839 |
| 0 | 1 | .707985 | .042017 | .002801 | +.032360 | −.083554 | +.098863 |
| 0 | 1.5 | .706842 | .043299 | .003101 | +.049457 | −.127698 | +.151095 |
| +18 | 1 | .719991 | .000019 | .000005 | +.311723 | −.804866 | +.952330 |

Every entry is per injected pair. The spatial categories and charge categories overlap. The backward proxy has both coordinates outside the near strip and at least one on the incident side. It can include slow or initially left-moving components. It is not an infinite-time reflection coefficient. The near strip covers either coordinate from −2 to 3. The free control had backward weight .00000098 at t=120. In the full standard overlap case it was .041303 at the same cutoff. At t=148, about .28% still lay in the near strip. A late bound fraction has not been established.

Both separated tests met .01 across release, both sign rules, contrast and both impulses. All three overlapping widths missed at least one target. The narrowest bandwidth missed on impulse despite a contrast error below .01. The largest late release or contrast change from 120 to 148 was .000458. Changing the box radius from 152 to 180 at 120 made no change at saved precision. A direct complex Hamiltonian check in a smaller box agreed with the real polynomial recurrence within 3 × 10⁻¹⁶. Evaluation times check convergence. They do not operate a switch.

The width reversal is **exploratory**. At common distance 48 the width pair (.18,.24) gave C=.03236049, (.24,.18) gave −.03236049, and (.21,.21) gave less than 10⁻¹⁵ in magnitude. Moving both preparation centers from 24 to 96 changed C from .02061 to .04331 at the same late cutoff. A fixed material and common launch centers do not guarantee equivalent incident pulses. Dispersion, overlap and joint scattering remain confounded. The bounded revision tests bare packets. The seven-mode case below has only been run in the effective model.

## How the original prediction worked and where it failed

The [primary registration](protocol.md) describes a solvable chiral model. The same two skew generators act over stationary slabs of length L. With speed and ℏ set to one, the Hamiltonian in envelope coordinates is

    H = −i(∂S + ∂R) + i f(S) A + i f(R) B,     f(x) = 1[0,L](x)/L.

The phases of the rail operations are fixed physical inputs. On the configuration tree a channel-dependent basis choice factors every rail rotation to the end of its path, including paths that retrace edges. The full 40-component audit checks this reduction with both signs, an explicit tag and its inverse. Gauge and inverse discrepancies were below 3 × 10⁻¹⁵. The time-dependent evaluator translates the separate envelopes, integrates the joint generator while the slabs overlap and sums over all entrance differences. A common shift by 27 changed the three tested outputs by less than 5 × 10⁻¹³.

The stationary forecast holds the relative characteristic fixed and takes the point limit. Its two-body scattering map is an ordered product at each relative coordinate. A Fourier correlation computes the weights. This is the same chiral boundary condition as the narrow-slab calculation. It already knows a speed, a direction, incoming spectra, packet phases, launch separation and contact angles. It is not an independent stationary solution of the bounded Hamiltonian.

Capture p=sin²a=.9 and release q=sin²b=.8 give isolated joint release .72, both bypass .01 and residual storage .27. The storage includes .18 for failure to release the earlier charge and .09 when the first passes and the second is captured. For incoming coherent opposite rails the transformation has rows (cos θ,sin θ) and (−sin θ,cos θ), with |θ|=π/6. A sign can depend on which particle was stored. The two signs agree on all one-particle measurements and basis-state transition probabilities. The isolated spectral blocks are related by channel rotations. A change of basis including the analyzer is unobservable. Reversing the occupied-site interaction while retaining the calibrated analyzer is observable.

One separated 01 pilot has flipped probability .18. It determines q only if |θ| is given. The equally good q=.4, sin²θ=.5 alternative gives release .36. Even with the angle magnitude supplied, an orientation measured for S first does not fix R first. The full forecast uses an extra coherent pilot in the second order. In 32 of 42 untagged reverse-sign cases, transferring the first orientation missed at least one reading. In guide B at D=−18 the two interactions gave C=−.164237 and +.164240 with the same .72 release. No common estimate can meet .01. The largest A/B contrast split with matched controls was .157506 at D=8 and detuning .35. These are new packet predictions from a supplied upstream preparation. The two previous ideal encounters are not dynamically reproduced.

| Effective width L | Failed rows out of 96 | Maximum error across 13 outputs | Largest grid change |
|---:|---:|---:|---:|
| .5 | 26 | .026191 | .000000018 |
| .125 | 0 | .006556 | .00000120 |
| .03125 | 0 | .001650 | .00027741 |

The tests include five input detuning or separation settings, width variants, guides A and B and bare packets, a leaky memory and tag controls. There is no sampling uncertainty. The listed changes are convergence diagnostics, not experimental error bars. A scoring script initially sought unregistered same-sign tag controls. Its comparison now uses only matched untagged settings. The frozen forecasts and all simulated rows were retained.

## Why numerical convergence did not establish physical validity

Linear chiral translation has no energy floor. The [energy challenge](challenge.md) computes the joint probability that a released output is below its assigned absolute zero. For independent, untruncated Gaussian input spectra of rms s,r define β=r²/(s²+r²). Relative frequency K and total offset W give individual offsets (1−β)W−K and βW+K. At fixed W and output centers 3,13 the allowed K interval is [−13−βW, 3+(1−β)W]. Exchange the centers for the other order. The calculation integrates outside the allowed intervals without renormalization.

| L | Below floor per launch, D=0 | Budget .001 |
|---:|---:|---|
| .5 | .002622 | Fail |
| .125 | .007315 | Fail |
| .03125 | .009807 | Fail |
| Point | .010855 | Fail |

At |D|=18 all four were below 2 × 10⁻⁸. The FFT calculation was checked by integrating the transform of the half Gaussian plus the finite overlap correction over the *allowed* interval and subtracting from the norm. The two order intervals must be integrated separately because the bandwidths differ. The largest discrepancy was below 2 × 10⁻⁷. Gaussian inputs here have negligible but nonzero mathematical tails. A negative carrier energy would be inadmissible in the proposed absolute-energy interpretation. These numbers diagnose a model failure, not negative-energy particles.

**A conditional obstruction.** Suppose two asymptotic outputs have lower-bounded energies, fixed total energy, linear Fourier variables as above, and a square-integrable relative amplitude. Its relative spectrum then has compact support. The Fourier integral extends to an entire function of complex separation because the frequency interval is bounded. If one outgoing channel vanished on an open interval of reversed separations, it would vanish everywhere by analytic continuation. An exact nonzero step in this conjugate separation therefore cannot be realized in that class. The argument does not prohibit learning order from discrete tags, approximate timing, or a different readout. It applies to the channel amplitude under the stated Fourier mapping. It does not identify the cause of the lattice residual.

## Where the first arrival's information went

An isolated autonomous Hamiltonian cannot increase the population of its own stationary bound subspace. Its spectral projector commutes with evolution. In a 300-site trap, the packet launched 40 sites away transiently occupied the endpoint with probability .06262. Its stationary bound probability stayed at about 3.4 × 10⁻¹⁶. This excludes stable capture into that subspace without an extra channel. It permits temporary delay and inelastic capture with an escaping partner.

Consider K orthogonal early packets in a fixed rail with a common capture deadline. For unitary evolution and a success projector of rank d, the sum of success probabilities is at most d. Expand the projector in an orthonormal basis and apply Bessel's inequality to each row. Thus 90% mean capture for 16 alternatives needs at least 15 dimensions in the **entire successful output**, including any escaping records. A discrete Fourier matrix attains d/K for d≤K. With only one final state the mean is at most 1/K. This dimension argument does not identify an absolute time scale.

For two orthogonal inputs, each captured with probability .9 into the same pure internal state, unitarity gives

    .9 ⟨external₁|external₂⟩ + .1 ⟨failure₁|failure₂⟩ = 0.

Hence the success records have overlap at most 1/9. An explicit isometry reaches this limit. A coherent early/late input then gives success between .8 and 1. With orthogonal records it remains .9. Selecting a symmetric external outcome restores conditional interference even for orthogonal records. Applying the full inverse restores the input. Keeping a success flag reduced the return fidelity to .82 for the orthogonal-record example. These statements concern temporal-mode coherence. The independent rail qubit can remain coherent.

## Energy, information and the physics ledger

Each preparation supplies two charges centered at energy 8. In storage, 5 remains and 3 travels with the neutral herald. The other 8 can combine with 5 on release. Two kinetic allocations of 1 leave a center of 11. Each support has twice the mass m of its outgoing carrier and takes the opposite momentum of magnitude √(4m/3). Reversing the apparatus reverses the signed impulses by the stated analyzer law. These numbers test consistency of a supplied converter. There is no independent material force measurement. The center ledger does not track separate continuous energy distributions in the leaking bath. Switching work is zero for a static Hamiltonian. Input preparation, trapping material, recoil of the guide, analyzer and restoration are not free resources calculated here.

For bare D=−18 the stable narrow junction released .72000. A supplied memory decay rate .04 reduced release to .35386, with .63612 eventual loss and .01002 bypass. A separate rail tag of overlap .6 reduced the stable opposite-sign contrast from −.31177 to −.18706 without a detectable release change. A perfect tag erased it. A local inverse before exchange recovered the separated signal in the block audit. The independent positive calibration port reads (1+η)/2. A diagonal record of released order, bypass, storage or loss has entropy .63610 nats in the stable case and .70148 in the leaky case. These are Shannon entropies of declared categories, not bath heat or full quantum entropies. Ideal isothermal erasure of a degenerate classical record with no side information costs kBT times that entropy in the reversible limit. The temporal herald may carry additional information.

| Domain | Tested or assumed | Next falsifier |
|---|---|---|
| Mechanics and waves | Bidirectional scattering, supplied terminal masses and opposite support impulses | Finite guide recoil and outgoing flux |
| Quantum information and measurement | Orthogonal arrival modes, Born rule, rail tag, capture bound | Joint herald and matter interference without postselection |
| Optics, atomic and molecular systems | Effective frequency conversion and stored excitation, no actual atom | Measured branching, linewidth and saturation |
| Condensed matter | Bounded hopping band and noncommuting local link matrices | Stationary scattering on independently calibrated links |
| Electromagnetism and fields | Gauge change checked, no Maxwell source dynamics | Field-energy and radiation balance |
| Particle, nuclear, strong and weak | Conserved model charges, no forces or decay derived | Predict an independent decay or nuclear recoil |
| Thermodynamics and statistics | Finite success rank, record entropy, phenomenological loss | Calorimetry and microscopic bath recovery |
| Fluids and plasmas | No medium dynamics measured | Compare collective dispersion and damping at fixed arrival spectra |
| Relativity and clocks | One model clock signal, prescribed dynamics and flight law | Two material clocks, different velocities and independent launches |
| Geometry and ranging | Supplied pitch, varied launch distances and unchanged upstream spans | Blind separate ranging probe |
| Gravity | No metric, G, stress dynamics or gravitational signal | Couple both light and matter to the complete apparatus source |
| Astrophysics and cosmology | No observation or cosmological dynamics | Separate propagation dispersion from common source evolution |

## Reproduce and challenge

Extract [LAW-0094-replay.zip](../../archives/LAW-0094-replay.zip), enter LAW-0094 and run **bash verify.sh** using [these versions](environment.txt). The byte checks assume the same numerical builds. No independent external review. All proposed physical tests remain simulations or conditional mathematics.

- [Point predictions](forecast.py) and [frozen rows](locked.json) against [timed evolution](timed.py), [coarse](timed17.json) and [fine](timed18.json) rows, [scores](scores.log). Case keys are guide, D, detuning, bandwidth factor, R-first orientation, leak rate and tag overlap. Columns are the four ports, C, two impulses, two release orders, bypass, stable storage, eventual leak and any herald. Timed rows are ordered by decreasing L.
- [Trap, capacity and tail audit](extremes.py) with [results](extremes.log). [Full blocks and continuum check](audit.py) with [results](audit.log). [Bounded solver](bounded.py), [recurrence](step.cpp), [raw lattice data](lattice.json), [log](lattice.log) and [diagnostics](diagnostic.log). Lattice keys are mode, D, width, box radius and cutoff. Six five-channel groups give totals, both forward, R backward only, S backward only, both backward and near. Control rows use the same mechanical comparison column for convenience and are excluded from the five repair scores. [Figure](figure.py) uses the last cutoff.
- [Lean](Arrival.lean) checks 16 statements on row sums, scaled capacity and overlap implications, channel accounting, minimax separation and spectral bounds. [Z3](arrival.smt2) gives [three witnesses and eight exclusions](solver.log). The reversed rotation, saturated overlap and alternative release were replayed in the simulations or diagnostics. Hilbert-space projection, analyticity, the scattering derivation and numerical integration are outside the formal statements.
- Background on singular translation models appears in [Gough](https://arxiv.org/abs/1409.3884). [Bechler et al.](https://arxiv.org/abs/1711.10974) give a passive photon–atom exchange precedent. Their device and data are not modeled here. The compact-support argument uses the elementary direction of [Paley–Wiener](https://math.mit.edu/~rbm/Problems4.pdf).

[Next comparison](next.md) · No T/G allocation. Manuscript remains on hold.
