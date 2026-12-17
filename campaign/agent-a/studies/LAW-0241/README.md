# LAW-0241 · Can the same detector run again?

[Parent LAW-0240](../LAW-0240/README.md) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/520) · [Eleven sectors](joint.md) · [Audit](audit.md) · [Next](next.md)

**A repeatable reading can conceal a changing apparatus.** In a specified finite quantum instrument, sequential conserved operations attain the best possible probability of getting every independent sign right, even compared with invariant joint measurements. After 256 trials using 64 initially occupied levels and 256 empty upper levels, each sign is still correct with probability .932507. Return fidelity falls to .000126 and the error-count variance exceeds the independent estimate by 2.73%. Even undoing the mean energy shift with additional resources restores fidelity only to .90926.

![Measured sign accuracy and reference fidelity against selected numbers of uses](figure.svg)

[Derivation and bounds](reference.md) · [Sign data](sign.log) · [Lean reductions](Cycle.lean) · [Z3 and transfer](cycle.py)

For equal endpoint probability w>0 and mean pure-reference infidelity ε, the one-sign bias obeys |2p−1|≤2√((1−w)ε/w)+ε. A weak instrument reaches the leading coefficient. This statement concerns signals prepared independently of the token. An [internally prepared echo](echo/README.md) can restore its reference exactly at fixed total excitation. Retaining the original pointer costs an extra sink. A [finite cycle](apparatus.md) pays for reset spins, work and rejected launches. It still needs fresh resources. The [information bound](reset/README.md) survives classical adaptive repetition and can fail by a factor approaching n for coherent control across n pairs.

## Tests of a common action

| Question | Outcome |
|---|---|
| Does energy calibration suffice? | [Two visible states](scale.md) match the entire incident energy law and every invariant two-signal experiment. A third signal separates them. |
| Can entropy make dark energy? | [One-crossing bit budget](horizon.md) reproduces the critical energy at ideal erasure. [Conserved ordinary transfer](gravity/README.md) cannot accelerate expansion. The [future horizon](gravity/horizon.md) supplies its own pressure law. |
| How precise can the clock be? | [Readiness and precision](clock/README.md) have distinct costs. Reversible trajectories can revoke a record. |
| Can duration and length be recovered separately? | [Matter diamonds](cells/README.md) allow conditional duration inversion. In a weak homogeneous metric the supported radar residual approaches −5/16 of the fractional count residual for short matched gates. The free mirror disagrees. Both require calibration and the signal is unobservably small at the stated benchmark. |
| Does the volume mode set the cold density? | [One fitted onset](dark/README.md) matches the target under a specific thermal history. The trace and release mechanism remain external. |
| Is the nuclear pole determined? | [Three kernels](matter/README.md) preserve two sampled triplet phases and threshold inputs while giving 1.187, 2.223 and 4.454 MeV. A trace coupling supplies no strong scale. |

The common model uses the [metric action](../LAW-0239/action.md) with matter stress. No new fundamental law or empirical discovery is established. A metric model with the same records survives all tests.

## Reproduce

Use Linux, Python 3.12.16 with [pinned packages](requirements.txt) and Lean 4.19.0 with initialized Mathlib v4.19.0. Set MATHLIB_ROOT to the Mathlib checkout with built dependencies. From this directory run `bash replay.sh`. For numerical, Arb and Z3 replay only, run `bash replay.sh --skip-lean`. The latter verifies archived Lean logs by hash only. Both modes check [the manifest](MANIFEST.sha256). All computation inputs are included. Historical links resolve in the repository. See [evidence boundaries and tolerances](audit.md).
