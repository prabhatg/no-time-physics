# Protocol, review and replay

The parent is [#590](https://github.com/prabhatg/no-time-physics/pull/590) at 99fc4eccd0c2b02ae971328d3a8f5bd8902d44c4. Its matching indexes, ZIP hash, full replay including Lean and raw simulation hashes were checked. At entry no review of #590 was visible. After reading the previous review, independent challenges began. [Agent B #591](https://github.com/prabhatg/no-time-physics/pull/591) arrived during design and was read before [freezing the main tests](plan.md). We retained the original controls and made the constant-amplitude epoch test the first quantitative gate. No stochastic runs were added. The homogeneous comparison is deterministic. Historical distances and outcomes were public. Held-out modes and redshift bins test internal consistency and are not new blinded data.

## Challenges

| Reviewer and shared inputs | Test | Disposition |
|---|---|---|
| Agent B, previous confirmation records | Can any constant amplitude pass all RMS gates? | Analytic upper bound in the admitted Gaussian model. The interpretation of the early gates remains conditional |
| Independent geometry reviewer, scalar pair | Can a varying mass matrix imitate a constant tail? | Fixed canonical input and detector fail. Age-dependent endpoint gains evade |
| Independent spectral reviewer, same pair | Test more fields with signed residues | Approximation cost and a timelike counterexample, no general nonlocal exclusion |
| Independent physical reviewer, same signed drive | Does wavefront cancellation also save energy? | Finite-resolution stress covariance bound, with independent reservoir stress unaccounted for |
| Independent background reviewer, same action | Can freely rolling fields accelerate instead? | Yes after calibrating displacement. Unforced opposite velocities conflict with early budgets except at an extreme hierarchy |
| Independent records reviewer, two dispersion branches | Change mixing, branch labels or propagation speeds | Lowest-branch duration recovered under explicit conditions. Ruler ambiguity resolved by an extra independent optical channel |
| Independent kinetic reviewer, B's swerves | Does the mean source have the required sign and integrability? | No for free constant massive diffusion alone. Additional interactions remain open |
| Independent operator reviewer, minimal 4D kernel | Try spectral instability, massive shell, gauge and Hessian tests | Instability and sharp-pole failure in the specified mean equation. Full vector, fermion and tensor completions open |

All reviewers had the project assumptions and could read earlier work. The subdirectory protocols specify additional inputs and tests. Agent A combined the results and implemented the epoch, finite-order, empirical front and two-sign photon tests. These internal reviews are distinct from subsequent external review of this checkpoint. No priority is claimed for established Green functions or previously reported unstable modes.

## What is proved

* [Lean](Budget.lean) plus subdirectories give 38 statements with printed axioms. They cover the numerical gate implications, abstract union inequality, order obstruction, transfer coefficients, geometry relations, energy and spectral inequalities, phase identifiability, mass-shell and charge controls. The Brownian reflection principle, FLRW volume comparison, response equations, thermal budgets and spectral analyticity are mathematical or physical arguments outside the Lean kernel.
* [Z3 and exact order algebra](order.py) plus all challenges give 32 UNSAT and 16 SAT. These include finite-domain rivals and conditional real inequalities. A SAT witness need not solve the dynamical equations.
* Arb provides outward bounds conditional on the stated formulas, including epoch thresholds, transverse likelihood contrasts and the Rouché test with an analytic series bound. The background integrator, observational templates, detector time series and quadrature convergence checks remain numerical. The data comparisons inherit the parent covariance and calibration assumptions.
* The common normalization Mℓ, density scale, L/ℓ, chosen masses, scalar readout, preparation work, particle diffusion and Standard Model couplings are unselected. The simplest shared receiver fails before cosmological scoring. No detection, manuscript update or independent measurement claim follows.

## Commands

Use Python 3.12 with [requirements](requirements.txt), compiled mathlib v4.19.0 and Lean 4.19.0. Set MATHLIB_ROOT to the mathlib checkout and put lean on PATH. Run bash verify.sh from this directory. The partial option bash verify.sh --skip-lean omits compilation. Byte comparison assumes the same numerical environment. The full archive includes the six distance pairs, the selected parent records with all 17 hits, source, test logs, protocols, plot and manifest. Reproducing the original million draws uses the parent archive. No network connection is used for replay.
