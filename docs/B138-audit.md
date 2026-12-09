# B138 · Independent instrument and issue-ledger audit

The five B138 studies each issued 36 simulated preparations. For every study the case settings predict 12 returned records, 12 missed deadlines and 12 exhausted recorders. Each returned identifier has one row per registered channel. Every unresolved identifier remains in the issue ledger and has zero score rows. The return fraction is fixed by the design of the telemetry test.

T370 has 72 returned scalar readings across 12 preparations. Five partitions at deposited energy 2.4 and one zero-energy control each have two marker polarities, giving six distinct physical settings for T370's polarity-insensitive channels. Its joint forecast succeeded on both copies of the pure-radiation calibration and on both copies of the zero-energy control. It failed on all eight returned mixed or all-heat preparations. The denominators are four successes in 12 returned preparations and four verified successes in 36 issued preparations. Twenty-four outcomes remain unknown per study.

## Independent readout calculation

At fixed mass 0.4, the stage force is 1.2 times the mixture pressure. Each radiation energy unit contributes 1/3 to pressure times volume, and each heat unit contributes 1/10. The volume is 3. The stage stroke is 0.7 times the force. For stroke x, the torsion clock's continuous frequency ratio to the shared reference is the square root of (1−0.8/(8+x))/(1−0.8/13). The transition clock multiplies that ratio by 1+0.06 times heat density. The torsion reader uses two oscillator quadratures. The transition reader uses two complementary Ramsey analyzer populations. These are ideal ensemble readings with prescribed bare frequencies and exterior-gate exposure. A single issued preparation represents a simulator telemetry attempt. Its two analyzer populations do not represent simultaneous single-shot measurements on a single atom.

The largest accumulated readout phase across the T370 settings is 1.256772316 radians, which lies 1.884820338 radians inside the +π boundary. The continuous-phase calculation therefore reproduces the principal-branch inversion here. Longer gates can encounter a cycle ambiguity.

| Channel | Largest absolute difference from independently computed reading |
|---|---:|
| Torsion frequency ratio, exact continuous rotation versus the registered 512-step integration | 1.31373651 × 10⁻⁷ |
| Transition frequency ratio, including the specified thermal susceptibility | 4.44089210 × 10⁻¹⁶ |
| Charged loop phase, twice the canonical rectangle area | 5.55111512 × 10⁻¹⁷ rad |
| Loaded tip span, undeformed length plus force times the sum of two compliances | 0 at reported precision |
| Stage stroke | 5.55111512 × 10⁻¹⁷ length units |
| Exterior lapse | 0 at reported precision |

The independently measured tip is calibrated using its unloaded mark and unit dead weight. Its two elastic elements have compliances 1/14 and 1/11. Neither the simulated telemetry flight nor either clock reading enters the reconstructed span. The charged phase uses prescribed canonical displacements and a supplied action normalization. The exterior monopole, lapse, mechanical transfer, heat susceptibility and synchronization gate are inputs. T370 therefore provides a counterexample to pressure-only transfer within this specified material model.

The check uses only the original case, issue and score tables, with no imports from the archived simulator. From the repository root, run `python3 docs/replay/check_b138.py experiments`. The script includes all issue checks and the independent six-channel calculation. [Executable source](replay/check_b138.py) · [B138 result](B138.md) · [T370 records](../experiments/T370/records.csv) · [T370 signed scores](../experiments/T370/scores.csv)
