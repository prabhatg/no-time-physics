# Review and reproduction

[Study](README.md) · [Archive](../../archives/LAW-0190.zip) · [Checksum](../../archives/LAW-0190.sha256) · [Clean replay](../../archives/LAW-0190-clean.log) · [Next tests](next.md)

Before design we checked [#414](https://github.com/prabhatg/no-time-physics/pull/414) and read [Agent B's #413](https://github.com/prabhatg/no-time-physics/pull/413). There was no newer posted review at the follow-up check during scoring. The joint review applies to earlier studies. We used the even-label correction, inherited the bulk positivity correction, tested a common layered inverse and curvature, raised the rank budget and included floating comparisons. No external review of this checkpoint is implied. The latest stacked parent and its two archives were checked against their hashes. The default branch's evidence entry lagged the open stack.

The [primary plan](protocol.md), [additional tests](extension.md), [color plan](color.md) and [port plan](port.md) have local hashes. No claim of external registration. The initial design anticipated two distinct stability prescriptions. The cycle inequality, finite-N constraint, running comparison, detector transport and sub-reviews were developed during this study. Prior outcomes informed these choices. The last two masses are holdouts for the declared scaling check, without independent blinding. Inputs include symmetry, spacing, transfer orientation, N, m, barrier, κ, cell normalization, boundary and state. All values are theoretical calculations or synthetic records. No laboratory mapping or priority claim.

| Adversarial reviewer | Evidence and disposition |
|---|---|
| Mathematical axis review | [Direct frequency interchange](axis/README.md) excludes the old two rivals only in the restricted lift. Cross-windings and the thermal instability limit its application. |
| Vacuum stability and gravity | [Independent density competitor](geometry/README.md) strengthens the quartic rejection. The lapse ambiguity remains. |
| Photon review | [Coordinate determinant and jets](induced/README.md) check the contact, Ward cancellations and optical mixing. Full finite-momentum transverse response remains open. |
| Physical receiver | [Filter and phase tests](record/README.md) include an absorbing reservoir. A lossy receiver can defeat the proposed discrimination. |
| Layered propagation | [Power-series obstruction](orders/README.md) rejects a class of one-matrix remedies. A second operator pays a positivity cost and still misses the full field response. |
| Fermion walk | [Passive cell](walk/README.md) shows that exact affine transport conflicts with constant transmission on this strictly timelike finite graph. Leakage is an open alternative. |

The six reviewers are internal independent implementations or adversarial reductions. They received the same target, previous studies and proposed action. The order reviewers share the sampler. The fixed-port calculation reuses the layered solver. The running test reads the independent acoustic and optical logs and the replay verifies both from source. None is a statistically independent physical replication.

**Quantitative caveats.** The [threshold arithmetic correction](first-attempt.txt) replaced a cancellation-prone subtraction before using the margins. An initial massless density quadrature likewise lost precision at the origin and now uses the exact sine expansion. The eight combined singular-gradient and tilted cases at the largest momentum did not yield a pole in the conservative bracket. They retain NaNs in the CSV. No conclusion of pole absence outside that bracket. The contact-only and calibrated controls are separate. The 24 primary reference cases have finite positive poles and pass the gate. The coupling and the mechanism keeping the phase stable are supplied model choices.

## Formal and numerical boundaries

Seven Lean files contain 72 theorem declarations. Z3 reports 87 unsatisfiable checks and 15 satisfiable controls. [Pair.lean](Pair.lean) covers the finite sum comparison, threshold subtraction, monotone fractions, cleared radial inequality and variance identity for arbitrary lists. [checks.py](checks.py) records real constraints and witnesses. The review directories contain separate source, protocol and proof logs. The solvers do not certify the physical interpretation, infinite sums, matrix domination, continuum limits, radial integration by parts or quadrature. These require the analytical arguments and numerical tests in the corresponding reports.

Use Python 3.12.16 with [requirements](requirements.txt), Lean 4.19.0 with Std, GNU C++ 14.2, bash, unzip and GNU coreutils. From a clean directory with the archive and checksum run

```sh
sha256sum -c LAW-0190.sha256
unzip -q LAW-0190.zip
bash LAW-0190/replay.sh
```

[Manifest](MANIFEST.sha256) hashes archived bytes. The [main comparator](compare.py) checks numeric outputs with relative 2×10⁻⁶ plus absolute 10⁻⁸, preserving failed bracket patterns and checking margins, counts and gate decisions. Small residuals use the absolute tolerance. Formal logs, design hashes and the figure generated from the archived scores are exact. Component replay scripts specify additional tolerances and exact checks. Seeded order and walk histories are regenerated. Input and output hashes, explicit sensitivities and full per-case records are retained for falsification.
