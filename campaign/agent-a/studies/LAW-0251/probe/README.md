# How much hidden signalling would a false path require?

**A random third-station operation tests a causal channel.** In a synthetic six-state experiment, even a hidden bypass with arbitrary prior entanglement and one classical bit from the station cannot explain any of the three open-route scores. Two hidden classical bits plus shutter information suffice if the original qubit bypasses the station. A common noise law converts ordered records into a duration ratio. No absolute time or metric distance follows.

[Design](plan.md) · [Lean identities](Route.lean) · [Axioms](Route.log) · [Synthetic generator](sample.py) · [Count records](counts.log) · [Decoder and rivals](check.py) · [Results](check.log)

## From passive phases to a local choice

I received [LAW-0250's internal delay alias](../../LAW-0250/records/README.md) and third shutter proposal. I independently tested how much information a bypass needs. This is an optical analogue of intervening on a propagating mode. A heralded qubit is an extra resource. Converting a cosmological gauge excitation to one remains open.

For each herald, A prepares a single polarization qubit along a uniformly random axis i=X,Y,Z with fair sign b. B measures on that same axis. Keep i private from C. Independent station C chooses a fresh Pauli operation K=I,X,Y,Z and either transmits or blocks. It receives a launch notice, with a trusted buffer allowing operation before the photon passes. Commit B's outcome o=±1 or 0 for blank before disclosing the key or the source sign. Use the direct route A–C–B, a route with an extra reciprocal loop on AC, and another with an extra reciprocal loop on CB. Each traverses the keyed device exactly once. Assume stabilized routing, no other keyed influence and independently randomized preparations. A separate end marker closes each record even on loss. Its integrity, guaranteed arrival and ordering are physical inputs. A missing closure leaves an unresolved preparation and invalidates the independent fixed sample model if silently discarded. A clockless decoder does not certify the launch and closure apparatus.

The four sign rows s_K are (+++), (+−−), (−+−), (−−+). Define C_r=mean of b o s_Ki, P_r=click fraction. Include every blank as zero. An isolated local reservoir, even with a perfect copy of the original qubit, has C_r=0 for a fresh unknown key. The sum of each sign column vanishes. An ordinary unkeyed shutter alone could be simulated with one leaked open/closed flag. Here we grant that flag for free.

## Two different attacks

**Measure then prepare.** Allow key information, unknown input-dependent losses and arbitrary measure-and-prepare instruments between trusted endpoints. The instrument sees only A's state, with no input metadata. B's device uses a trusted, setting-independent acceptance filter followed by the selected Pauli measurement. Absorb efficiencies into each positive effect p(I+a·σ), with |a|≤1, and call the key-corrected output Bloch vector v, |v|≤1. Averaging over six equiprobable inputs gives click contribution p and signed contribution p a·v/3. Summing gives 3C_r≤P_r. This is the familiar [2/3 six-state fidelity benchmark](https://arxiv.org/pdf/0907.5240#page=3) with a selective instrument. A source revealing the axis in another mode, multiple copies, or detector control invalidates the argument. It tests quantum transmission somewhere between endpoints. It cannot prove that C carried the qubit.

**Quantum bypass with limited classical leakage from C.** Now allow arbitrary prior entanglement, B access to the original qubit and even its full preparation label. Separate C from this receiver until one fixed-alphabet binary classical message from C arrives. Require no information or feedback from A or B to C about the current preparation, no message timing or silence side channel, and fresh independent inputs. The binary message can be the result of any local operation on C's share. Average b into B's signed response. C's two effects are (I±A_K)/2 and B's two signed response operators for axis i are M_i,N_i, contractions including blank outcomes. A classical message with two values is essential here. The argument adapts [entanglement-assisted random access coding](https://arxiv.org/abs/0906.0524) to four parity-constrained keys.

For a purification ψ of the pre-shared state, set u_K=(A_K⊗I)ψ and v_i=(I⊗(M_i−N_i)/2)ψ, all of norm ≤1. B's response independent of C's bit cancels after averaging K. Then

    12 C_r = Σ_K Re ⟨u_K, Σ_i s_Ki v_i⟩,
    Σ_K ‖Σ_i s_Ki v_i‖² = 4 Σ_i ‖v_i‖² ≤ 12,
    C_r ≤ 1/√3 ≈ .57735.

The second line follows by orthogonal columns. Apply Cauchy to obtain the last. The limit is attainable with a maximally entangled pair, C measuring along the transposed signed Bloch direction s_K/√3, B measuring along i and correcting with C's message and the supplied b. Classical shared randomness alone has ceiling .5 by enumerating two sign codewords. In a prechosen, key-independent mixture where fraction p has perfect access to C's key, C_r>.60 requires p>.05358. This is not a general information bound for timing channels.

**Surviving rival.** A two-bit hidden wire transmits K, with B applying that Pauli locally to the bypassed qubit, imposing the same routing noise, losses and shutter. This duplicates the entire conditional outcome law. Even one bit suffices if i leaks to C, which sends s_Ki. A qubit message with entanglement can also carry two classical bits. This identifies the isolation resources needed to argue for spatial transit. The message limit is an assumption, not independently inferred from event ordering.

## Duration and distance as separate inferences

Use a common isotropic Markov contraction of the polarization. The visibility V_r is .96 exp(−γ τ_r) with extra durations τ₀=0 and γτ₁=.08, γτ₂=.16. A setting-independent transmission η_r=.90,.84,.81 survives with the correct signed expectation V_r. On loss or closure a fair dark click arrives with probability D_r=.0001. Thus C_r=η_r V_r, P_r=η_r+(1−η_r)D_r and

    V_r=C_r(1−D_r)/(P_r−D_r),
    τ₁/τ₂=ln(V₀/V₁)/ln(V₀/V₂).

The decoder receives only labelled histograms. It needs no sampling times, oscillator phase, supplied γ or common launch cadence. The common relaxation dynamics and route-independent baseline are indispensable. At the actual nominal setting, doubling τ₁ and halving γ on that loop leaves every record unchanged. Multiplying all durations by the same factor and dividing γ by it also works. With equal reciprocal speeds and negligible turnaround delays, L_AC/L_CB=τ₁/τ₂. A factor-two change in both speed and length of one arm defeats this ruler. The keyed operation tests dependence on C but does not establish equal speeds. An internal polarization memory with a control wire remains a rival. A fundamental metric with identical records survives.

## Synthetic readout and costs

The multinomial rows encode joint counts of i,b,K and outcomes −1,0,+1 given route and shutter. Scheduling is irrelevant under the independent preparation model, with 5 million trials for each of six strata, 30 million total. Apply Hoeffding and union over all 12 signed means and click fractions. Simultaneous errors .0019 and .00095 respectively have failure probability at most 24 exp(−5,000,000×.0019²/2)<.00289. The blocked click fractions estimate D_r. The reported interval encloses all consistent visibilities and uses monotonic corners for the log ratio. Coverage assumes the statistical and calibration model.

| Route | Open signed mean | Open click fraction | Closed signed sum | Closed clicks |
|---|---:|---:|---:|---:|
| Direct | .8637200 | .9000492 | −2 | 470 |
| AC loop | .7447618 | .8402218 | −28 | 480 |
| CB loop | .6627748 | .8102176 | −4 | 506 |

All three pass the frozen open thresholds after allowances. The ratio estimate is .49728 with joint interval [.42580,.56958] for a true .5. Physical relaxation drift, pulse overlap, polarization-dependent filter loss, afterpulsing, side channels, source impurity and trial correlations need calibration. No empirical likelihood is claimed.

The weakest loop needs end-to-end survival above .73809 to pass the .60 threshold even with two sampling allowances at the postulated visibility. [NIST's detector benchmark](https://www.nist.gov/publications/superconducting-nanowire-single-photon-detectors-98-system-detection-efficiency-1550-nm) is 98.0±.5% near 1550 nm. At nominal detector performance that permits about 24.7% other loss for the threshold or 17.3% to realize the .81 design. The .96 visibility and matched noise law have no demonstrated simultaneous implementation here. The 30 million ideal 1550 nm input photons cost 3.845 pJ in signal energy. Source inefficiency, key randomness, control channels, heralding, reset, storage, paths, standards and blank registration add costs.

Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment. Nine Lean lemmas check the scalar inequalities, signed sums, orthogonality, selective bound, ratio cancellation and leakage comparison. Four Z3 exclusions and three witnesses cover finite codewords, numerical implications and scale aliases. The axis-leak witness tests one sign row, extended analytically above. Arb checks the loss inversion, interval arithmetic and resource claims at 128 and 192 bits. The quantum reductions and concentration argument are analytical.
