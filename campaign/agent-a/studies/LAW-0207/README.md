# LAW-0207 · What fixes the lifetime and gravitational stress of a bound state?

[One action](action.md) · [Corrections](cuts.md) · [Response to Agent B #449](common.md) · [Ten sectors](joint.md) · [Audit](audit.md) · [Next](next.md)

**Decision.** In a specified projection of one gauged Dirac action, the same inverse derivative normalizes a neutral source, enters its complex decay pole and fixes the forward gravitational response. At the shallow benchmark the predicted width is **1.0515–1.0528% of the binding gap**, just above the 1% criterion. Using the free normalization for stress misses by **9.47–9.57%**. A positive local kinetic operator preserves the rest calibration while moving the width below 1%. The full stress at nonzero momentum transfer remains underdetermined. These are conditional model results. No empirical discovery or complete microscopic unification is claimed.

![Shallow width in percent of the gap versus the source kinetic coefficient for two mediator masses.](figure.svg)

## What could falsify this model?

1. **Measure the source shape as well as the mass.** The [complex pole](action.md) uses one real subtraction. [Virtual and real charged states](cuts.md) change its slope and lifetime. A running triangle gives 1.05193% numerically. At kinetic coefficient .02 the heavier mediator passes and the lighter one fails. At .07 both pass. [Spectral alternatives](rival/README.md) show why even four ideal spacelike readings can leave a very small ambiguity.
2. **Require one charge across the sectors.** [Agent B #449](https://github.com/prabhatg/no-time-physics/pull/449) identified a conflict. The [three-family coupling](common.md) lowers the shallow width to about .03842% in the recalibrated two-mode limit. It also lowers static strength from 2.03002 to .37254. No positive redistribution within the old mass and weight constraints can restore 99% of the force. The [fixed-contact grid](commonpair/README.md) loses most of the binding. The [charged continuum](density/README.md) changes the propagator itself, invalidating a stable two-pole completion.
3. **Challenge the proposed minimum.** Two independent analytic bounds with interval and solver certificates support [1.0774%](sharp/README.md) rounded for the six-node free normalization at the old charge. A slightly open second channel improves on the proposed grid optimum. Equal static strength and mass floor allow different widths. The earlier [1.03696% bound](../LAW-0206/width.md) remains valid within its scope.
4. **Test gravity beyond a soft insertion.** [Radiation](wave/README.md) reconstructs the minimal mediator stress with a tighter tail bound. [Two metric insertions](stress/README.md) detect a curvature interaction invisible to the first elastic response. [Moving matter](pair/README.md) still misses the shallow 1% boost criterion despite covariant pole kinematics.
5. **Separate time from distance.** [Same-record comparison](info/README.md) reverses which is cheaper to detect as the prepared momentum changes. [Old masks](order/README.md) fail at short exposure. The joint ledger includes all blanks, the accelerated thermal audit, [efficiency and surface alternatives](selector/README.md), [induction](induction/README.md), [Spin(10) and color](color/README.md). A fundamental metric can reproduce all these record statistics.

## Replay

Use Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 and Bash on Linux x86-64. Extract the [archive](../../archives/LAW-0207.zip) and run the following from its parent directory.

```bash
sha256sum -c LAW-0207.sha256
bash LAW-0207/replay.sh
```

The [manifest](MANIFEST.sha256) covers the package except itself. Replay checks the forecast hashes and compares all generated logs and the figure. Numerical last digits can depend on the platform. The saved output is [here](../../archives/LAW-0207-clean.log). Historical links point into the repository. The manuscript remains on hold.
