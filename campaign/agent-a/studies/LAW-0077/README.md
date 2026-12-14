# LAW-0077 · A local field readout with a one-sided vacuum spectrum

[Study #228](https://github.com/prabhatg/no-time-physics/issues/228) · [Prior spring preparation](../LAW-0076/README.md) · [Replay](../../archives/LAW-0077-replay.zip) · [SHA-256](../../archives/LAW-0077-replay.sha256)

A small error in a vacuum spectrum exposed an exact incompatibility. The original readout matched short-lag tests on every array, yet no stationary preparation of that fixed readout can give the specified one-sided spectrum. A different local readout repairs the problem and makes the measured dynamics autonomous. I expected the repair to require a distant connection. That prediction failed.

**Scope.** This is a finite, linear quantum model of a two-dimensional polarizable medium. Its bound charges respond dynamically. It assumes the Maxwell curl, a harmonic matter law, Gauss reduction, a quantum bracket, graph geometry, gate sequence and phase scale. Its positive conserved energies differ from the benchmark's bare energy. No empirical data, independent proper-time comparison, spatial calibration, mobile elementary charges or emergent geometry enter the result.

![Spectrum and normalized forecast errors](gauge.svg)

## Three registrations

| Stage | Record before scoring | Outcome |
| --- | --- | --- |
| [Primary](protocol.md) | [Rule](https://github.com/prabhatg/no-time-physics/commit/56779c8301cd7db7e15b09339fdb9406a0dc02e5) · [Hashes](https://github.com/prabhatg/no-time-physics/commit/5c5ef4ae8cde9771ee9b4cc7b735d7843cab4c5c) | 12/12 arrays passed transient tests. 0/12 passed the exact spectral test, as predicted. |
| [Readout control](repair.md) | [Rule](https://github.com/prabhatg/no-time-physics/commit/76fce5e98d9d6ba7e66c7205ad5d575eef1c3f60) · [Hashes](https://github.com/prabhatg/no-time-physics/commit/3d7901b49c7522707e1e42aa063f413d7ee1a3c8) | Predicted a distant coefficient on 3 strips. Found it on 0/3. |
| [Local replication](local.md) | [Rule](https://github.com/prabhatg/no-time-physics/commit/f2d66719aa5fb40faa3df2a6b35d571ea0d6aec3) · [Hashes](https://github.com/prabhatg/no-time-physics/commit/679b202e2075fb2385d8b2d2be8d4bd781305ae5) | 9/9 fresh arrays passed with the explicit local correction and one-sided spectrum. |

The synthetic evaluator and forecast programs are separate. Fixtures are deterministically enumerated and reproducible, without an independent human holdout custodian. Each next stage uses information from the previous score. The two original registrations and their failures stand.

| Worst error | Original, 12 arrays | Half pitch, same arrays | Repaired, 9 new arrays | Limit |
| --- | ---: | ---: | ---: | ---: |
| Field and matter component | 0.000037639 | 0.000009410 | 0.000106227 | 0.002 |
| Signed vertex charge | 0.000019356 | 0.000004839 | 0.000065529 | 0.002 |
| Symmetrized covariance, operator norm | 0.000553706 | 0.000138440 | 0.001195596 | 0.002 |
| Commutator kernel, operator norm | 0.001105921 | 0.000276506 | 0.001767081 | 0.008 |

Each array has four correlated reporting lags including zero. All 36 repaired comparisons passed, including 27 nonzero lags. Both the charge and magnetic peak exceeded 0.136 on every fixture in both forecasts and references. The primary cone control gave two exact zeros at the far edge after one step. Reversing just the current contribution to the electric kick retained the pure-field calibration but broke Gauss balance by 1/32 and squared norm by 1/2048 on the unit star.

## Local dynamics and Gauss reduction

The inputs and signs are fixed in [the protocol](protocol.md). With X=(E,P), Y=(B,j), write A in blocks [0,H;−Hᵀ,0] with H=[Cᵀ,−g;0,ν]. Charge is −D(gP/ν). A face changes the electric flux along a cycle with DCᵀ=0. A matter gate acts at one edge, with electric and polarization changes in the ratio −g to ν. Thus G=(D,Dg/ν,0,0) in grouped order annihilates every generator. Integrated bound current on an edge is (g/ν)ΔP, so Δρ is minus its divergence. The sampled j is a separate instantaneous observable. It is not equated to the accumulated flux.

For each skew star K, the gate (I−sK/2)⁻¹(I+sK/2) is orthogonal and fixes G. Apply it to both z and w. Constrain Gz=0, quotient w by shifts in range Gᵀ and use the orthogonal representative Gw=0. This reduction removes the pin used in LAW-0076. The reduced canonical cross bracket is iΠ for Π the projector onto ker G. The brackets of physical linear combinations below are local since ΠA=A and ΠF=F. A global transverse projector occurs in the choice of representatives and the ground-state analysis. No gate applies it. The representative energy (‖z‖²+‖w‖²)/2 is exactly conserved at each gate. On unrestricted gauge copies the w norm would depend on the representative.

Let S denote the complete palindromic step, F=(S−Sᵀ)/(2δ), Ω=|F|. Both F and Ω commute with S. Prepare the ground Gaussian of (‖z‖²+‖Fw‖²/4)/2 on the reduced space. Its two covariance blocks are Ω/4 and Ω⁺, with zero mixed covariance. This energy and the Gaussian are stationary at complete steps. The preparation has spatial correlations and external costs. Neither energy is asserted to generate the ordered discrete circuit as continuous Hamiltonian evolution.

## Why preparation alone fails

For U=z−Aw/2 the bracket is iA in units ℏ=1. Write T=Sʳ. The commutator with the initial field is i(TA+AT)/2. For the prepared state the unsymmetrized correlation factors on the physical space as

~~~
W(r) = (I+iAΩ⁺) T Ω (I+iΩ⁺A)/4 .
~~~

Define positive frequencies by exp(−irθ), 0<θ<π. Negative eigenvalues of iF select the forbidden branch P₋. Its integrated matrix weight is (A−F) P₋ Ω⁺ (A−F)ᵀ/4. The measured trace fraction ranged from 7.035 to 10.437 parts per billion. Halving the pitch reduced it to 0.440–0.652 parts per billion. This is a sampled spectral criterion. No physical detector or cyclic work-extraction protocol was simulated.

There is also a state-independent obstruction for this readout. For any stationary state with finite second moments, the spectral matrices of W are positive semidefinite by positivity of the squared norm of any filtered linear combination. At a line with projector P of S, the commutator coefficient is i(PA+AP)/2. If W is one-sided, this coefficient must have a definite semidefinite sign at each nonzero line, since it is the difference of the forward weight and the transpose of the reverse weight. Its block on the complement of P vanishes. A two-dimensional principal minor involving one vector in each block is minus the squared magnitude of the off-diagonal entry. Thus PA(I−P)=0 at every line, including degenerate lines grouped by phase. This forces [S,A]=0.

[Modular witnesses](exact.txt) show [S,A]≠0 on all 12 cases at both pitches. Arithmetic modulo 1000003 certifies a nonzero rational entry because the denominators invert. The rank of S²−I modulo that prime already reaches the physical dimension 2(number of edges + number of faces). Gauss supplies the matching upper bound by Euler counting on the open rectangle. This excludes additional zero and π lines there. The obstruction applies to the specified readout and spectral convention. It disappears when the readout changes.

## Local repair and proof

First read V=z−Fw/2. Its bracket is iF and its covariance is Ω/2. Its correlation is T(Ω+iF)/2, exactly zero on the forbidden branch. The bracket difference from A in the primary suite was 0.000814–0.001150 in operator norm. Seek U=L V with L=diag(I,L_Y). Reflection of the Y coordinates sends each gate to its inverse and the palindrome sends S to Sᵀ. Thus F is off diagonal with block K=S_XY/δ. The required identity is K L_Yᵀ=H.

H has full column rank because ν is invertible and the open face boundaries are independent. To compute L_Yᵀr locally, start at X=0 and require X_final=δHr. Each paired outer layer has pitch h=δ/2. Denote its two Y midpoints by a and b. The target imposes (a+b)/2=r_i, with central midpoint r_center. Put d=b−a. The two X midpoints sum to X_final−W−h H_i d/2, where W sums h H_j d_j over enclosing pairs. This follows by subtracting the exit increments from the final X and adding the entrance increments from zero. The Y midpoint equations then give

~~~
(I−h²H_iᵀH_i/4)d = −(h/2) H_iᵀ(X_final−W).
~~~

Within each group stars are disjoint, so the inverse is diagonal and strictly positive at the supplied pitch. The [explicit recurrence](local.md) recovers the entrance Y from the outermost pair inward. It reconstructs consistent midpoint equations on both visits and supplies a solution for every r. Consequently K has full column rank, the solution is unique and L_Y invertible. Forward midpoint accumulation supplies its inverse transpose. Both directions have bounded depth independent of array size. The exact rational support check found maximum horizontal index separation two on every strip and replication. This describes the correction matrix. A complete field measurement also includes the stencil of F.

Thus L F Lᵀ=A exactly. Congruence with L preserves the one-sided spectrum. For R=L⁻¹, the mean launch z=R e_j, w=0 produces the specified unit measured current. Its added representative energy was 0.499886–0.499917. Across the nine replications the worst bracket or inverse residual was below 6.4×10⁻¹⁶ and the computed forbidden fraction below 1.2×10⁻³⁰. Exact zero follows from the factorization. Modular multiplication checks both inverses and the bracket separately.

**Additional consequence checked after scoring.** Because SF=FS, the measured field evolves by T₁=L S R for every hidden state. Identical measured fields stay identical. The measured conserved energy is ‖R U‖²/2, positive and local. [All nine bare-energy witnesses](autonomy.txt) show T₁ᵀT₁≠I. The largest one-step norm defect was 0.00003927. This distinction matters for coupling to a material clock or gravity. The benchmark's bare energy cannot simply be assigned to the measured sector as an exactly conserved source.

## What this changes across physics

| Area | Evidence and supplied input | Next falsifier |
| --- | --- | --- |
| Electromagnetism, fluids and plasma | Gauss and continuity with dynamical bound polarization, given curl and oscillator strength | Mobile charge crossing a cell with its own recoil and conserved source energy |
| Mechanics and condensed matter | Three linear media and a closed local response, given elastic restoring law | Anharmonic mode mixing and measured heat deposition |
| Quantum theory and measurement | One-sided sampled vacuum and exact bracket, given ℏ=1 and state preparation | A finite coupled detector gaining energy with all switching work included |
| Statistical physics | Stationary pure Gaussian with a separate preparation Hamiltonian | Temperature-dependent response and detailed balance |
| Clocks, relativity and distance | Reporting lags, planar grid, wave coefficient and gate order supplied | Predict two independent detector phases and a ranging signal under changes of order |
| Gravity, astrophysics and cosmology | Several energy definitions distinguished. No gravitational field evolved | Identify a common conserved source by recoil and independently calibrated bending |
| Strong and weak interactions | No non-Abelian charge or chiral matter tested | Constraint closure with noncommuting currents and dynamical matter |

The next hard test is a finite, energy-accounted detector coupled to this field. Freeze its excitation, emission, recoil and switching costs. Check whether two distinct transitions select the same energy and action scale.

## Verification map

Run `bash LAW-0077/verify.sh` after extraction. The six synthetic arrays of forecasts and targets are regenerated as NPZ files and checked by SHA-256. The program reproduces both score tables, exact witnesses, support, figure and formal checks. Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, OpenBLAS 0.3.30 single thread, Matplotlib 3.10.8, Lean 4.19.0 and libz3 4.13.3.0. Byte hashes of floating results can depend on platform. The numerical errors above are double-precision comparisons against a separate Kronecker/SVD and matrix-exponential reference with spectral cross-check. They are not interval proofs. An initial modular attempt at prime 65537 encountered a noninvertible gate denominator before freezing. The replacement prime works throughout.

- [Primary verdict](verdict.txt), [readout control](repair.txt), [replication](local.txt), [support](support.txt). Tags concatenate width, height and material. Exact rows give tag, denominator, rank, row, column and residue. Repair rows give width, rank, far-hit count, witness if present and residual. Replication rows give tag, verdict, span, residual, cost and forbidden fraction. Autonomy rows give tag, invariant residual, bare defect, row, column and residue.
- [Lean](Gauge.lean) checks zero_corner, spectral_commutation conditional on the minor inequality, continuity, boundary_squared, local_balance, residue_certificate, autonomous, hidden_pair and measured_energy. [Z3](gauge.smt2) rejects eight counterexamples covering the matter star, charge, spectral minor, forbidden weight, wrong sign, polarization and paired midpoint identities.
- The lattice proof, positivity argument and derivation of the inverse are analytical. Python exact fractions and independent modular elimination check the finite fixtures. The formal checks cover the stated algebraic steps only.
