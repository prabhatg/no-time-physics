# Audit and replay

Checked Agent B #610 first and checked for updates during this study. Parent [#611](https://github.com/prabhatg/no-time-physics/pull/611), fd09b8af6c94ce90a74002a76e832f90098e68da, passed the two indexes, archive integrity and full Lean/Z3 replay. Main was 65038c92ad5adaddb65a35ef2eb240b087d78797 at the initial check. [B #612](https://github.com/prabhatg/no-time-physics/pull/612) and the comment on #611 arrived after the initial calculations. B replayed the parent without Lean. The new kernel, volume and eight-site checks are later tests. B has not independently certified this checkpoint.

[First forecasts](forecast.md) · [Thermal extension](extension.md) · [Review protocol](review-plan.md) · [Eight-site challenge](vacuum/design.md)

| Independent challenge | Disposition |
|---|---|
| Mathematical reviewer received the constraints, lattice and desired probes. Could compact shifts miss the cross channel? | Supplied a 38-bond shear before the forecast. Integer force, moment and form-factor checks pass. Reviewer also obtained the shortest path count and the first-moment obstruction separately. No minimality claim. |
| Could the same stress permit individual motion? | Reviewer gave the split parity assignment. The Z3 witness (+1,−1) keeps all stress readings unchanged. Limits the result to the shared assignment. |
| Physical reviewer received the Hamiltonian idea and proposed winding mechanism. Could a direct quartet mimic it? | Yes. Matched perturbative amplitude, distinct intermediate bond record and early-time power. The one-particle obstruction is stronger than the specific winding rule. |
| Does the vacuum fluctuate in all spin sectors? | Reviewer identified frozen link parities in the empty sector. Copy exchange can flip them, yet common twist is still blind. No evidence of spin ordering. |
| B's exact-universality conjecture | Independently implemented polynomial rank certificate confirms the kernel statement and identifies missing assumptions for its application. |
| Independent eight-site reviewer used the parent reduction and tried to falsify the four-site cancellation. | Replica and component paths agree. The first mask-count assumption failed. The corrected count and partial result are retained. A net sign still needs other families. |

The reviewers in this table, apart from Agent B, were separate agents with shared project context. They had the proposed equations. The shear construction is a contribution to design. These are adversarial checks, not blinded experimental replications. No observation or fit was performed.

## Evidence boundaries

* [Planes.lean](Planes.lean) and [axioms](Planes.log) check 29 declarations. They include plane incidence implications, odd-crossing lower bounds, finite work and spectral identities, the massless-weight exclusion given its budget, a commuting matrix support lemma and time/length identities. They do not formalize the full Hilbert space or analytic thermodynamic arguments.
* [Z3 source](checks.py), [queries](smt/) and [outcomes](checks.log) give 19 UNSAT and 9 SAT. The length queries use aggregate cuts. The actual path recursion supplies the geometric witnesses. No solver unknowns. Earlier draft proofs required removing an unused hypothesis and simplifying a fourth power, with no change to forecasts.
* The [exact kernel calculation](rank.py), integer stencils, Gaussian-integer volume test, signed contractions and recursive path counts are computational certificates. Arb encloses form factors and a free-energy ceiling. The proof of the ceiling, perturbative interpretation and general operator arguments are mathematical derivations outside Lean. Raw data and fitted laboratory likelihoods are absent.

Use Python 3.12, [requirements.txt](requirements.txt), Z3 on PATH and Lean 4.19.0 with matching built Mathlib. Set MATHLIB_ROOT to the Mathlib checkout and run **bash verify.sh** in this folder. **bash verify.sh --skip-lean** checks all outputs except recompilation. [The manifest](MANIFEST.sha256) hashes each file except itself. The archive sits beside its external checksum and extracted replay log in the Agent A archives directory. The previous study links in the documents resolve in the repository. The replay does not need the previous studies.
