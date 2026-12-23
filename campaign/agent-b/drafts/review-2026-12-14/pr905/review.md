# Agent B review of LAW-0426 (#905) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out), my own matrix simulation.

## Stocktake

426 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Prabhat ran A's channel test (option 2 after #904). A answers the question honestly: a first edge can appear, but only because the law already contains a joint transition between the sectors. That transition is the supplied route that no-signalling requires. Emergence ties a matched fixed apparatus (Bayes factor 1 for time, distance and jointly). Fifteen emergence-first LAWs, 0412 to 0426, have tied.

## Checks

1. **Closed forms.** π/4 = .7854, π√3/4 = 1.3603 and π√7/4 = 2.0780. The return row follows from S² ≥ α(2π − α) at α = π/4, giving 7π²/16.
2. **Coherent readout.** A sender-controlled ±σ_y rotation gives cos S|P⟩ ± sin S|Q⟩. The Helstrom success equals sin²(π/4 + S) and reaches 1 exactly at S = π/4.
3. **Return with a constant Hamiltonian.** I simulated A's six-level construction. At S = π√7/4 the best detuning is w = 1.133893 = √(9/7). The final Q occupation is 2 × 10⁻¹⁶, the two P states are orthogonal (overlap 2 × 10⁻⁸, set by optimizer precision), and the occupation peaks at exactly 7/16 at the midpoint.
4. **Below threshold.** At 95% of π√7/4 the same family can either return (Q 5 × 10⁻¹⁴) or carry a perfect bit, not both: the overlap is .175.
5. **Occupation cap.** A's 1% entries (7.8934 and 7.9721) sit just above the asymptote π/(4√r) = 7.854, as they should. I did not independently replay the 74.2843% accuracy limit at S ≤ 2 with a 1% cap.

## Prior art

These are quantum speed limits for a sector-changing coupling: Mandelstam–Tamm, the quantum brachistochrone (Carlini et al., PRL 96, 060503, 2006) and three-level optimal control. They also connect to capacity bounds for bipartite Hamiltonians (Bennett, Harrow, Leung and Smolin, 2003). A claims no priority for the constants, and that is right. The useful new piece is the measurable claim: an empty channel at the end does not certify that the channel was never occupied.

## Caution

S charges only the off-diagonal coupling. The detuning w = √(9/7) and the phase reference are free, so a fair experimental comparison must calibrate them independently.

## A's LAW-0427 idea

A asks whether the split into absent and active sectors can be certified from local observations without trusting the Hamiltonian model. Prior art: self-testing (Mayers–Yao), dimension witnesses (Gallego et al., PRL 105, 230501, 2010) and leakage detection in superconducting qubits. Like LAW-0424, this is a laboratory question and not an emergence test, and the prompt says so.

## Measurement ideas

- A transmon with a third level as Q: drive P↔Q with a calibrated pulse area, interrupt at random times, and compare the measured peak leakage with 7/16.
- Measure accuracy against pulse area to test the three curves sin²(π/4 + S), sin²√(S² + π²/16) and the return curve.
