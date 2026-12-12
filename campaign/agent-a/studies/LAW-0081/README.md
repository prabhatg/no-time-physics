# LAW-0081 · Which local interventions predict a double clock?

[Issue #236](https://github.com/prabhatg/no-time-physics/issues/236) · [Prior ambiguity](../LAW-0080/README.md) · [Archive](../../archives/LAW-0081-replay.zip) · [Checksum](../../archives/LAW-0081-replay.sha256) · [Next falsifier](next.md)

**A complete table of fixed-site readings missed coherent exchange.** In 24 matched pairs, both unit clocks, the joint fringes and the complex converter reading agreed. The double clock B differed by 0.533–0.887. Measuring the energy delivered to one site resolved those pairs inside the proposed exchange law. A neutral flag could hide the sign of that transfer. Even resolving energy and flag together left an exact ambiguity when the exchange amplitude changed phase.

Four coherent preparations on a known two-state sector supplied the missing information. They predicted 126 held-out complex B readings on 18 simulated devices. This is a conditional reconstruction of a quantum operation. It requires a reproducible phase reference, known input states and a converter that interacts with B during calibration. It does not derive a common time from unit clocks alone.

![Double-clock separations across three different device families](split.svg)

| Matched observables between signs | Device family | Pairs | B distance |
| --- | --- | ---: | ---: |
| Unit readings, pair, converter, total energy, flag and diversion | Resonant exchange, nonzero anchor | 24 | 0.53294–0.88681 |
| Also mean energy at each site | Opposite rotations on two flag branches | 12 | 0.40035–1.10284 |
| Also the joint energy and flag distribution | Real exchange amplitudes | 4 | 0.64880–0.69360 |

Each row uses different devices and fixtures. The ranges are dimensionless differences of unconditional complex signals. They are neither phase errors in radians nor statistical intervals. Settings share inputs. The program uses exact ensemble probabilities in floating point, with no independent custodian or measured data.

## Local rules and energy

Use two fixed-charge interferometers A and C with one excitation each and a separate double-excitation interferometer B. Both arms of each instrument carry the same total internal energy. The signal is relative to its reference. Tracing the complementary reference out of a single-excitation superposition removes the local memory coherence. Each A or C port is prepared independently, though the intervening matter can be correlated. The devices apply local phases exp(ia)ωⁱ and exp(ib)ωʲ with ω=exp(2πi/3). The site levels have energies i and 2−j in supplied units. The phases a and b are separate material settings in radians. T=a+b abbreviates their sum. No elapsed time, rate, common tick, scheduler index or path length enters the forecast. The phase alphabet and coupling scale are inputs, with ℏ=1.

Let P denote the product of the two phase operators, U the B signal operation and K the complex comparison ⟨P†U⟩ before loss. B is h²⟨U⟩, h being the real per-arm transmission. The complementary output remains in the experiment. The balanced B diversion probability is (1−h⁴)/2. K requires coherent comparison across equal-energy alternatives with the same environment, including the residual flag state. It is an extra instrument. No B fringe is used as calibration data.

A messenger takes one trit to the other site by a local swap, interacts there and returns the trit. The messenger has the spectrum of the transported site. Only 11 and 22 are exchanged, each with total energy two. All other bath states flip a neutral flag in the exchange permutation W. The meeting unitary is dI+iσosW, where d²+s²=1, σ labels the device and o labels the transport orientation. The phase P D follows, D=exp(iT)ω^(i−j). Reversing the sign with orientation is stipulated. The local rival L rotates the flag alone. G also tags a joint nonzero input with ω. A joint influence needs the meeting or a later comparison. The simulator supplies the swaps, meeting and return dependencies. It models no transit duration.

Energy is conserved at the cuts and the messenger returns to its original state. The spare audit loads the two registers by swaps, checks an untouched round trip and assigns outgoing energy to the returned spares. Input spare energies span 0–4. The largest individual change in mean energy is 0.768, with opposite change at the other site and net residual below 1.34 × 10⁻¹⁵. All momentum labels are zero. These stationary internal modes exclude kinetic transport. The ledger neither prices the preparation of coherent spares nor implements resetting their quantum states. No thermal or recoil law follows.

## First test · A rank-one table can hide a coherent response

[Registration](https://github.com/prabhatg/no-time-physics/commit/56c697b90444ec37abc248119de97a1c1b4897d5) · [Protocol](protocol.md) · [Predicted](predicted.json) · [Readings](records.json) · [Score](score.json)

The initial execution [stopped](stop.md) before the first reading. A permutation check tested identity instead of involution. The [corrected evaluator](corrected.py) changes only that assertion. The replay verifies the one-line difference and reproduces the original stop. Frozen forecasts and thresholds were unchanged.

The five single-site settings determine Kij=Ki0 K0j/K00 under factorization with nonzero anchor. All four laws matched the axes. The 12 local and exchange tables had maximum two-by-two minor below 1.19 × 10⁻¹⁵. The four G tables reached 0.624–1.476, and all 16 nonaxis B predictions for G failed. Thus the positive control responds. For a diagonal mixture, averaging Pij Kij with the measured preparation weights works for L and both exchange signs. A rank-one table constrains only diagonal matrix elements.

On the input √p |11⟩ + iχ√(1−p) |22⟩, χ=±1, the swap expectation is zero. It follows that K=d exp(iT) on both exchange devices. But P has unequal entries exp(iT)(ω²,ω). With u=σoχ√(p(1−p)), direct multiplication gives

~~~
B − Baxes = h² exp(2iT) (ω−ω²) s u
J = s²(2p−1) + 2 d s u .
~~~

J is the change in mean first-site energy in a separately prepared signal-only trial. Taking the initial histogram on fresh copies avoids dephasing the test input. Eliminating s u predicts B from J for d>0 inside this model.

| Primary score, 300 settings | Result |
| --- | --- |
| Axis-only coherent forecast | Failed 48/48 exchange readings by 0.26647–0.44341 |
| Exchange energy predictor | 72/72 including mixtures within 1.50 × 10⁻¹⁵ |
| J disturbed by ±0.0002, other inputs exact | Worst error 0.000188 |
| Same energy formula on L at unequal populations | Failed 24/24 by 0.08327–0.35473 |
| d=0 | Six equal-J pairs split B by 0.88681–1.10851, division refused |
| Analytic forecast against independent issuer | Max residual 3.11 × 10⁻¹⁵, complex64 version 1.51 × 10⁻⁶ |

The sign of the centered J reversed on the orientation controls. The zero-anchor collision matters because even an ideal energy instrument then misses the relative phase. The 72 accepted exchange predictions assume the mechanism has been identified independently.

## Second test · A hidden record cancels the energy signal

[Registration](https://github.com/prabhatg/no-time-physics/commit/3789e71af3dca75f30c21aa07764ebcb73c803c6) · [Protocol](second.md) · [Independent unitary](hidden.py) · [Readings](joint.json) · [Score](joint-score.json)

In the resonant sector let X exchange the two states. Rotate a neutral flag into equal amplitudes. Conditional rotations cI+iσsX and sI−iσcX send opposite interference terms into the outgoing populations. Here s²=1−c². Summing flags gives Pr(22)=1/2 and J=p−1/2 for either sign. Each flag has probability 1/2. The reference projects onto flag zero, so the complex signal still sees its sign. The earlier J formula missed all 36 held-out readings by 0.0350–1.3841.

Measure the joint probability Pr(22,0) and subtract its population-weighted basis calibration. The excess is C=csσχ√(p(1−p)). With d=c/√2 the B correction is h² exp(2iT)(ω−ω²) C/(2d). In 44 settings including eight basis calibrations, the joint predictor recovered all 36 held-out signals within 1.20 × 10⁻¹⁵. The largest error over 288 independent ±0.0001 corners was 0.000637. The 12 mixture controls had zero excess to numerical precision.

## Third test · A real exchange defeats even coincidence counting

[Registration](https://github.com/prabhatg/no-time-physics/commit/7f955a42e30e891e92abb59d1742f1f688662f7c) · [Protocol](tomography.md) · [Four-probe forecasts](tomography.json) · [Independent challenge](challenge.py) · [Outputs](challenge.json) · [Summary](summary.log)

Take projected blocks (cI+σsX)/√2 and (sI−σcX)/√2 before P. Their squared operators sum to the identity. The real off-diagonal amplitudes give no population cross term against an imaginary input coherence. Every energy–flag cell agrees and K=c/√2. The noncommuting phase weights still change B. In the four paired cases the coincidence correction vanished and the error was 0.32440–0.34680. A real balanced calibration separated K by 1.13137.

**What suffices in this sector.** Write M for P†U projected onto the reference flag, with diagonals a₀,b₀ and off-diagonals m,n. A general projection need not be Hermitian. Measure complex K on both basis states and balanced real and +i superpositions. Subtract (a₀+b₀)/2 from the last two readings to get x=(m+n)/2 and y=i(m−n)/2. Then m=x−iy, n=x+iy. The missing real probe allows a simultaneous shift of m and n. The explicit real rivals show that this freedom can be physical. Given the prepared density matrix ρ, B=h² Tr(P M ρ). This is ordinary linear reconstruction restricted to the specified input and output sector.

The two sign devices and 16 seeded four-mode unitaries each received seven withheld inputs including three partially coherent ones. All 126 diagonal-only forecasts missed by more than 0.01. The four-probe maximum error was 6.14 × 10⁻¹⁶, rising to 0.000173 over 256 error corners per input. This sensitivity test assumes exact ρ and P. It cannot exclude a changing phase standard, a different bath state, leakage beyond the calibrated input sector or correlated state-preparation errors.

## Reference, distance and replay

The complex comparison uses one unshifted and one shifted neutral pointer. A finite state with components iˡ/√L on l=0,…,L−1 and a blank final slot gives shift overlap −i(L−1)/L. Visibility divides out in the second quadrature. L=1 is blind. The shifted pointer return fidelities range from 0.4444 to 0.7347 for L=3 through 7. The 0.17-rad drift sham triggered all three alarms. Each read uses a fresh pointer, with the initial phase pattern and quadrature convention supplied. This leaves an important shared phase resource.

Independently, three oriented link paths and their rotations gave squared spans 5, 1 and 4 in calibrated link units. Two three-link routes had different spans despite identical unsigned counts. Signed return receipts require a supplied common orientation and lattice. They do not establish emergent distance.

Run `bash verify.sh` in the extracted LAW-0081 directory with Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 and libz3 4.13.3.0. Exact numerical byte comparison can depend on platform. [Lean](Transfer.lean) proves 22 results including involution, conserved, cancel_flags, unique_matrix, three_blind and real_iso on finite labels and integer identities after scaling. [Z3](algebra.smt2) checks ten real algebra exclusions and three ambiguity witnesses, including interference cancellation, joint error and a missing probe. These certificates cover selected reductions. They do not certify the entire numerical program or its physical premises. The evaluator and forecasts are separately implemented by one author.

In primary records the case order is a,b,d,h,L,law,orientation,i,j,p,χ. Negative i,j mark the resonant preparations. In joint records it is a,b,c,h,L,sign,p,χ. Complex numbers are [real,imaginary]. Metric triples give count, minimum and maximum absolute magnitude. The third dataset follows device and preparation order in [tomography.py](tomography.py). The primary and second summary failure arrays track departures from registered decisions, including expected failures of particular predictors. All raw misses remain inspectable.
