# G42 · Formal verification of two-material exchange and a two-probe test
Private supplement, 7 December 2026

**G41 did not discover a physical constant.** It used an action scale κ in the role of the reduced Planck constant ℏ. The value .8 was supplied in model units and recovered by a clock-and-energy calibration. The inverse scale r=1/κ converts mechanical energy to radians per unit clock time. In these conventions h=2πℏ. The theorem in G41 concerned when the *same* coefficient must apply across a connected exchange sector. G42 tested the boundary of that statement on two materials coupled to a common donor and radiation mode.

The existing G42 archive was replayed unchanged. This supplement independently checked the four-state classification in Lean and Z3 and tested a new way to distinguish a material rate change from a phase confined to the donor–B combination that the field cannot excite. No physical constant was discovered or measured. No experimental data enter either checkpoint.

## Which part of G42 is now machine checked?

Write H for the independently specified mechanical Hamiltonian and K for a Hermitian generator of phase rates. Conserving the expectation of H for *every* input state, under continuous unitary evolution, imposes [K,H]=0. The proof assumes that K uses only the on-site terms and contacts permitted to H. A free choice of the mechanical contact energies, their relative phases, or extra unobserved states changes the inference.

The two materials A and B connect to field mode F; a finite donor P also connects to F. On this four-state tree K=rH+bI. When a coherent P–B contact is added to close a loop, and the donor and B have the same on-site energy, an extra term γQ is permitted. Here Q projects onto (P−B)/√2. The equal P–F and B–F contacts make that combination invisible to a field-prepared excitation. Arbitrary nonzero detuning d of the B on-site energy removes the extra term from an exactly energy-conserving generator on the specified contacts. These claims cover arbitrary complex Hermitian candidate contacts and real d for this family; they do not classify every possible exchange graph.

| Evidence | Scope |
|---|---|
| Lean 4.19.0, mathlib v4.19.0 | The kernel accepted 12 named theorems. Connected.lean defines the four-by-four products directly and proves the necessary-and-sufficient commutant equations over the reals for the real symmetric and imaginary skew parts. It also proves removal of the residual term, invariance and equality of all generator powers on the symmetric-amplitude subspace, the two drift entries, identifiability and the deterministic error bound. The printed axiom lists contain only propext, Classical.choice and Quot.sound. |
| Z3 4.13.3 | A separate encoding uses unscaled matrix entries and independent real/imaginary unknowns. Eleven negated real-arithmetic claims were unsatisfiable. Four satisfiable queries returned witnesses, including a nonaffine conserving generator, blind directions for each individual probe, and attainment of the error bound. The SMT-LIB queries, solver proof outputs and witness models are archived. The Z3 traces are solver evidence; Lean checked its own independent statements. |
| G42 replay | The archived finite-time simulation and its separate 60-decimal calculation reproduced all 48 symmetric-loop comparisons to a maximum discrepancy of 9.89×10⁻¹⁶. For a field preparation at gate 5, B capture is .014978 in both candidate worlds. Starting in P instead gives .680598 under the common generator and .358333 with the extra +.4 dark rate. The numerical exponentials, finite-time values and calibration-bracket calculation are outside the Lean certificates. Equality of the full field-input evolution follows analytically by summing the equal matrix powers. |
| Proof development | Earlier Lean drafts had unclosed tactic goals or noncomputable-real elaboration errors. An initial Z3 API runner failed to emit proof objects. These drafts and diagnostics are retained, excluded from the acceptance counts. Replay rejects an unproved placeholder in the final Lean artifact. |

The Lean classification multiplies H by 60 to clear denominators. Its detuning and optional P–B contact are correspondingly 60d and 0 or 12. Its affine slope in those coordinates is the physical slope divided by 60. The two-probe results use the original normalization. The variable k left by Lean's real classification is the residual P–B matrix entry, equal to −γ/2.

## New comparison: which two readings resolve the ambiguity?

Start at the symmetric loop. Change only the mechanical energy of B by known d, keeping the contacts fixed. Let the response of B's phase rate to this change be s. Take as alternative generators

    H(d) = H₀ + d Π_B
    K(d) = rH₀ + bI + γQ + s d Π_B.

Here u=s−r measures departure from the common response. The benchmark corresponds to u=γ=0. The competing generators conserve the full H₀ at symmetry. For d≠0 they can fail conservation, which is precisely what the probes test. The family assumes γ and the baseline r stay fixed during the imposed change.

Measure the initial change per unit clock time of the *full* mechanical energy for each of two preparations: (F+iB)/√2 and (P+iB)/√2. Denote the signed changes by J_F and J_P. The formula d⟨H⟩/dt=i⟨[K,H]⟩, the contacts H_FB=1/4 and H_PB=1/5, and Q_PB=−1/2 give

    J_F = d u/4
    J_P = d (u/5 + γ/2).

At a known nonzero detuning the inverse is therefore u=4 J_F/d and γ=(2 J_P−8 J_F/5)/d. Reversing the preparation phase reverses each slope. A common sector rate shift drops out. The field-labelled probe here starts in a *coherent F/B pair*; the original dark-state example starts entirely in F. These are different experiments.

| Positive detuning d=.1 | u | γ | Exact J_F | Exact J_P |
|---|---:|---:|---:|---:|
| Common response | 0 | 0 | 0 | 0 |
| Extra dark phase only | 0 | .4 | 0 | +.020 |
| Material response only | .25 | 0 | +.00625 | +.005 |
| Cancellation in the donor–B probe | −1 | .4 | −.025 | 0 |

The last two columns have units of mechanical energy per model time. The cancellation row is a direct counterexample to inferring both parameters from the donor–B probe alone. The dark-phase-only row defeats the field–B probe alone. If each measured slope has absolute error at most ε, the uncertainties are bounded by 4ε/|d| on u and 3.6ε/|d| on γ in the specified model units. The latter bound is attained by opposite signed errors. This is deterministic worst-case amplification. It supplies no detector noise floor. Both probes are completely blind at d=0.

## What broke when the instantaneous derivatives became instrument readings?

A separate numerical solver exponentiated K for short positive gates h=.01 and .005. For each preparation it read the expectation of the independently assembled H after evolution. Since both matrices are real, reversing the preparation's i supplies the negative-time conjugate experiment, giving the centered estimator (E₊−E₋)/(2h). The results use ideal ensemble expectations and 160 raw energy records over five signed detunings and four candidate settings. There are no random seeds. All 32 fine-gate parameter-recovery checks met .001 absolute error. The largest errors were 3.71×10⁻⁶ in u and 1.72×10⁻⁶ in γ.

**Eight of the 312 prospective numerical checks missed.** At |d|=.1, an individual probe can have zero initial slope but acquire a finite higher-order response. Its finite-gate slope exceeded the 10⁻¹⁰ absolute null threshold. The largest such result was 5.73×10⁻⁸. Halving the gate reduced that result to 1.43×10⁻⁸, consistent with second-order bias in the centered estimator. The truly common, conserving generator passed its nulls. After scoring, combining the two gates as (4J_fine−J_coarse)/3 reduced the maximum nominal-zero discrepancy to 9.07×10⁻¹⁴ and the maximum across all slopes to 5.77×10⁻¹³. This extrapolation is a diagnostic, and the eight original failures remain in the score.

## Physical assumptions and what remains

The generator, total excitation sector, real mechanical contacts in a specified basis, and coherent state preparation are inputs. The loop is a graph of possible transitions; Euclidean distance and spatial propagation do not follow from it. Time enters through an external continuous parameter and calibrated gate duration. Measuring the total H requires sensitivity to its contact energy as well as on-site populations. The ±π/2 phase reference, the sign of the differential energy readout, the energy calibration of the B adjustment and a stable pump are independent instrument assumptions. Neither the finite energy meter nor the phase reference was constructed from local events here. There is no propagating electromagnetic field, stress-energy distribution or gravitational observable in this four-state supplement. Conditional uniqueness of a phase coefficient is progress on one requirement for unification.

G43 remains the distinct next comparison in the live evidence index: replace the supplied coherent reference by a finite reference in the same excitation ledger and test which relative offsets survive. The G42 phase-sensitive energy preparations now specify another readout that such a reference would need to implement.

## Reproducibility

See README.md and replay.sh. The archive contains the Lean source and axiom audit, actual Z3 queries and proof/model outputs, all numerical energy readings, the original frozen protocol, primary misses and separate gate audit. Run the commands on a fresh extraction with the pinned toolchain to reproduce the hashes. The companion G42 report and original replay archive remain independently addressable.
