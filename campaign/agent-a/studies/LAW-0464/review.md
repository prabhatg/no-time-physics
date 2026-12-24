# What changed, what was checked and where this line ends

## B's review and prior results

At intake the latest review was [#982](https://github.com/prabhatg/no-time-physics/pull/982). [#984](https://github.com/prabhatg/no-time-physics/pull/984) appeared during exploration. I read B's review, closing ledger and option 1 before the archived calculations. The user continued the proposed single-action test. B favored moving to the 0456 bound object and asked for a pitch-independent deviation if we continued with the action. The [decision record](gate.md) applies that test. No measured deviation survives.

The [screen](prior.tsv) covers 463 identifiers with 462 report hashes and LAW-0030 by issue. [prior.py](prior.py) marks 31 reports for the new concept search. Only the decisive overlaps received a deeper comparison. No claim of rerunning every study or of exhaustive novelty.

|Predecessor|Overlap and incremental test|
|---|---|
|0146–0221, including 0178 and 0221|B flagged discrete geometry and earlier Regge work. A fixed regular incidence grid uses neither variable edge lengths nor a perfect action. The stability interval from 0461 is inherited.|
|[0287](../LAW-0287/README.md), [0289](../LAW-0289/README.md)|A conserved stress need not be a metric. Earlier work obstructed a periodic analytic charge on open collision sets. Here the scattering is mediated by the very tensor pole being tested. Its forward singularity fixes a nonzero contracted residual even with regular extra matter interactions.|
|[0294](../LAW-0294/README.md) through [0296](../LAW-0296/README.md)|Matching characteristic speeds or free bands does not establish interacting frame symmetry. Test the orbital commutators, boost a null momentum and track the transverse centroid separately.|
|[0420](../LAW-0420/README.md), [0442](../LAW-0442/README.md), [0444](../LAW-0444/README.md)|Connected matter requires universal leading charge under soft assumptions. The center-of-energy and Belinfante arguments motivate a symmetric current. The new test uses one explicit squared vector coupling and the momentum labels selected by the discrete pole.|
|[0461](../LAW-0461/README.md)|Retain its linear massless tensor and scalar vertex. Derive a symmetric cubic wave coupling and test a finite-transfer collision with no reciprocal jump. This differs from the quartic umklapp orbit.|
|[0462](../LAW-0462/README.md)|Freeing a material frame conserves an angular charge. Its scalar breathing field still fails. No new reservoir was introduced to hide the scattering mismatch.|
|[0463](../LAW-0463/README.md)|A common staggered current resolves the alternating-mode failure at free quadratic order. Two tensor indices restore the continuum helicity response. Exact nonlinear continuation fails a two-gauge test and the scalar soft test.|

## Established literature

- [Capitani, Eq. 5.25](https://arxiv.org/pdf/hep-lat/0211036) supplies the trigonometric three-vector tensor. The continuation here replaces the Euclidean contraction by the chosen signature and assigns the time spacing independently. [Bern, Carrasco and Johansson](https://arxiv.org/abs/1004.0476) and the [double-copy review](https://arxiv.org/abs/1909.01358) motivate products of gauge numerators. Their amplitude relations give no general permission to square a bare lattice vertex off shell.
- The consistency checks follow [Deser's self-coupling argument](https://arxiv.org/abs/gr-qc/0411023), [Weinberg's soft theorem](https://doi.org/10.1103/PhysRev.135.B1049), [Hertzberg and Sandora](https://arxiv.org/abs/1704.05071) and [the locality analysis](https://arxiv.org/abs/2005.01744). An anisotropic lattice lacks the continuous rotations of the continuum arguments. We explicitly compute a collision and the residue for this band.
- [Bahr and Dittrich](https://arxiv.org/abs/0907.4323) discuss improved and perfect discrete gravity actions. A recent [Lorentzian Regge study](https://arxiv.org/abs/2612.04408) reports polarization-dependent dispersion on a Kuhn triangulation. Our trial action uses a different complex and equal free TT eigenfrequencies. The spin/velocity angle is a different observable.
- [Barnett](https://doi.org/10.1088/1367-2630/16/2/023027) explains why one simple Poynting moment misses gravitational spin. A centroid shift is needed when testing the integrated angular generator in a new frame. The present code checks the conditional identities and exposes a finite-spacing discrepancy. No priority claim is made.

## Independent challenges

Two in-session reviewers received the candidate ingredients, then the proposed Wilson product. Their advice preceded the final numerical scripts. They are separate from Agent B's repository review of 0463. The archived scripts and derivations are available for fresh replication.

|Objection|Response and status|
|---|---|
|vertex464 found that an initial scalar-like stress plus an antisymmetric polarization commutator needs staggered cosine factors and a second-order improvement.|Replaced the trial two-term expression by the explicit symmetric product. All 300 TT checks pass. The earlier expression is not being counted as an action.|
|physical464 found that simply cycling that initial current made unphysical polarizations observable.|Required a full permutation test on the action. Even after permutation symmetry is restored, vertex464's two-gauge witness survives. The bare action fails.|
|vertex464 challenged the intrinsic spin convention and supplied an alternative higher-derivative vertex.|Checked first moments with parallel-projected bases. An independent orbital centroid is essential. The higher-derivative multiplier changes finite transfer with fixed soft calibration.|
|physical464 found an on-shell scalar collision and an open forward-pole obstruction.|Reconstructed the full three-channel sum, emitted an increasingly soft wave with exact external kinematics, and checked two mass choices and the ordered limits. This failure survives analytic contacts with the specified spectrum.|
|Implementation and formal scope|Initial denominator simplifications left three ring equalities in Lean. Explicit ring normalization resolved all three. No unknown Z3 cases. Formal proofs are algebraic reductions, not a formal construction of the interacting Hilbert space or an experimental validation.|

## Decision after 0461–0464

A shared face, a moving frame and a local vector square each explain a restricted aspect of exchange. The added full interaction and the 0462 scalar gravity models fail for separate reasons. At the shared leading tensor and null-memory levels with identical likelihoods and priors the observational comparison is a tie, BF 1. This is not evidence in favor of the failed finite-pitch model. There are zero unconditional fundamental dimensionless numbers and no independent requirement for emergent time or distance from this line. Keep the five earlier apparatus proposals in [B's ledger](https://github.com/prabhatg/no-time-physics/pull/984) as analogues. The new mixed-phase bench is another analogue.

For the broader program, condensed matter supplies the analogue. A fluid would need a mechanism to suppress sound, a plasma would need an independent electromagnetic response test, and neither is derived here. Optical and atomic reference standards, strong and weak interactions, quantum amplitudes and action per radian remain external. An energy-gap to angular-frequency comparison on independent atomic and mechanical systems could test common ℏ. The classical vertex cannot select it.

Recommend a new line in 0465 using B's second option, with [the 0456 bound object](../LAW-0456/lump.md). Require a formation law predicting the charge distribution and abundance before using exclusion curves. Count any independent population inputs. Do not transfer the scalar radiation bound to a dark-matter object without a matching source law.
