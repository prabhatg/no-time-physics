# LAW-0491 · Can experiments separate event order from timed dynamics?

| Sector | Consequence and next falsifier | Clock input | Spatial input |
|---|---|---|---|
| Gravity and relativity | A common proper-time fluctuation cancels for both equal-energy signals. Move one clock through a separately measured potential gradient | Redshift supplied | Trajectory and metric supplied |
| Vacuum and cosmology | No vacuum law. Compare synchronized marks at different orientations and epochs | External epoch | Background frame supplied |
| Dark matter | No particle or signal predicted. Test annual variation only after specifying a coupling | Calendar | Orbit supplied |
| Clocks | Independent quarter turns fail. Measure exchange and conversion together | Reference count and frequency ratios | No coordinates in the choice rule |
| Distance | Local sharing would have to persist across separated atoms. Vary spacing at fixed preparation | Phase correlations | Array pitch supplied |
| QFT | Composite phase velocity can differ from the sum. Compare the second harmonic and isolated gaps | Generator normalization | Mode basis supplied |
| Gauge and charge | Idle kicks conserve occupations. Test spectral shifts while monitoring charge leakage | Gap and pulse standards | Control field supplied |
| Particles and masses | Weak mixing tests the same angle. Refit oscillation contrast in reconstructed bins | Decay and phase weights | Flight geometry supplied for calibration |
| Quantum measurement | Switch statistics challenge definite laboratory order conditionally. Latch outcomes before later interventions | Setting and detection windows | Spacetime arrangement supplied |
| Statistical mechanics | Independent increments have a minimum activity. Measure memory and higher count cumulants | Reset and mark law | Ports supplied |
| Strong and nuclear | B mesons bring a hadronic state, no QCD derivation. Compare independently tagged strange and nonstrange mixing | Widths and splittings | Detector supplied |
| Optical, atomic and molecular | Sr exchange coherence bounds unshared events. Reverse analyzer phase on a fixed pair | Optical resonance | Tweezer locations supplied |
| Mechanics and waves | Harmonic conversion distinguishes noise rules. Check phase matching under reversal | Mode periods | Resonator geometry supplied |
| Condensed matter | Avoided crossing is insufficient. Demonstrate both coherent hold experiments | Coupler and idle gap | Circuit layout supplied |
| Fluids and plasma | No new dynamics. Change bath density to test correlated dephasing | Collision rate | Cell and path supplied |

**Result.** The proposed interaction race gives exactly the same observable histories as an ordinary timed process. Existing data still discriminate between physical rules for the race. A universal independent quarter-turn step loses far too much coherence in both strontium atoms and neutral B mesons. Neither the origin of time nor a unified law has been established.

[Decision record](gate.md) · [Model and prior laws](model.md) · [Measurements](data.md) · [Laboratory proposal](experiment.md) · [Reproduction](replay.md) · [Review handoff](../../LAW-0491-handoff.md)

![Belle flavor data and the proposed exchange and conversion visibility bound](order.svg)

## What can be tested now?

- **No timestamps in the score.** [CLEO](https://arxiv.org/pdf/hep-ex/0005013) measured the fraction of mixed neutral B pairs as .198 ± .019. Smooth evolution predicts .187, independent quarter turns .366 and maximally shared quarter turns .263. The last two miss by 8.73 and 3.37 combined standard errors under the calibration model. The calibration itself uses timing. The independent choice was the frozen primary.
- **Allow any oscillation frequency.** Quarter turns cannot drive the opposite-minus-same flavor asymmetry below −.067 in the specified model. [Belle](https://arxiv.org/pdf/quant-ph/0702267) measured −.974 ± .080 at 6–7 ps. Scanning all 11 corrected bins gives a conditional upper angle of .188 radians. The unfolding does not guarantee positivity. Test the bound in raw reconstructed bins before a stronger interpretation.
- **Calibrate on an unrelated interaction.** [Sr pair coherence](https://doi.org/10.1038/s41586-020-3009-y) requires $\tan(\theta/2)(1-f)\le2.41\times10^{-17}$ with homogeneous shared fraction $f$ and the specified passive readout. Perfectly shared equal-clock fluctuations evade the optical bound. The surviving meson after one decay is no longer protected.
- **Ask directly about causal order.** Two photonic switch reports exceed 1.75 at the level of the named operations. Their assumptions and loopholes are distinct from timekeeping. Time-extended operations on an ordinary time axis remain possible. [Conditional score analysis](data.md#a-more-direct-question-about-order).

## Proposed experiment and counterexample

Use three two-level systems with gaps in the ratio 1:1:2. In separate randomized trials measure the coherence of an excitation exchanged between the equal gaps and of two excitations converted into the large one. Both alternatives in each trial have the same total energy. A shared fluctuation of elapsed time cancels exactly. In contrast, fixed-angle, memoryless updates with the **same** seven subset weights in both runs force

$$
\Gamma_{\rm exchange}+\Gamma_{\rm conversion}\ \ge\ 2\omega\tan(\theta/2).
$$

At dimensionless exposure $\omega T=100$ and $\tan(\theta/2)\ge.001$, the two surviving visibilities must multiply to at most 5/6, even at the most forgiving independent count stop. High visibility in both measurements would exclude this class. No matched measurement was found. This test was developed after the primary comparisons and has no empirical score. [An explicit rival](triangle-audit.md) with two allowed global advances preserves both signals while matching every isolated clock. The fixed-angle premise carries real physical content.

## Review and open failures

We checked [#1040](https://github.com/prabhatg/no-time-physics/pull/1040) before the new study. No Agent B review was posted there. The latest located Agent B review was [#1037](https://github.com/prabhatg/no-time-physics/pull/1037) on LAW-0487. The intervening reports and the LAW-0490 review request guided the comparison. Three independent reviewers received the decision record and distinct questions. The weak and optical reviewers separately extracted the measurements and wrote alternative evaluators. The mathematical reviewer attacked the detuning discriminator and subsequently received the new triangle bound for a separate challenge. These audits do not substitute for the project's Agent B review.

| Objection | Resolution |
|---|---|
| Timed dynamics can emulate the event race | [Exact proof](math-audit.md). Origin claim stops |
| Detuning cusp might identify the race | [Analytic mimic](mathcheck.log) matches any finite grid and all single-clock channels. Requires prior knowledge of the grid |
| The optical contrast is not a lifetime of one atom | [Optical audit](optical-audit.md) uses the pair average and quantifies alignment, losses and heterogeneity |
| The weak calibration assumes ordinary oscillations | [Weak audit](weak-audit.md) derives an independent minimum. Detector unfolding remains open |
| Joint updates could hide every effect | [Triangle audit](triangle-audit.md) proves a sharp fixed-angle bound and a variable-angle escape. [Numerical checks](machine.log) reproduce both |
| Lost shots can fake an order violation | [Switch tests](data.md) give sufficient efficiencies and explicit limitations. No loophole-free claim |

## Unification and emergence ledger

The attempted common law is a single angular step per interaction, with additive bare energy. The frozen version supplies one dimensionless angle, one normalized weak gap-to-width ratio and the calibrated optical exposure. Sharing is fixed to zero in the primary, then varied through one parameter per pair. Seven freely chosen nonnegative subset weights with three marginal constraints leave four continuous degrees of freedom for the triple at fixed angle and gap. The inequality eliminates all four. No Standard Model constant is derived. The choice of basis, mass spectrum, weak decay rule, electromagnetic apparatus, $\hbar$, $c$, gravitational coupling and calibration of the reference remain independent inputs.

**Time.** Records determine a dependency order and ratios of event weights. The update direction, fresh random choices and a reference boundary are supplied. A duration unit, irreversible arrow and unique microscopic order do not follow. **Space.** The homogeneous sharing interpretation and a hypothetical exponential spatial kernel are tested in the [optical audit](optical-audit.md). Putting $\alpha=1$ in that kernel would require a range of at least $4.98\times10^{10}$ m from a micrometre array. This is a model cost and supplies no astronomical measurement. Angle, dimension, propagation and the distinction between location and delayed memory remain unresolved. A fundamental metric is allowed in every sector.

**A stronger counterexample after review.** A [single ordinary random clock](ladder.md) reproduces all isolated phase and loss rates on any finite integer frequency ladder while protecting both equal-energy signals. For a clock built solely from independent positive time jumps we derived the minimum jump rate and a compulsory phase or contrast error at the next harmonic if that rate is held fixed. Raising the budget erases the discrepancy. The strongest next test is an independently enforced event budget. Manuscript held.
