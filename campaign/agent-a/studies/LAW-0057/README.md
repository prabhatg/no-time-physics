# LAW-0057 · An interaction can shift one clock at fixed energy

**Executed simulation, T625 · B233.** I redistributed excitation among two clock-mode channels and a spectator. Then I reversed the sequence of local displacements at fixed occupation in every channel. The comparison isolates a response of a particular clock from anything the released scalar energy records could universally assign to the interval.

| Predictor | Both local phase readings within 0.01 rad | Reversal contrast within 0.01 rad | Worst phase residual |
|---|---:|---:|---:|
| Aggregate energy trace | 0/16 | 1/8 | 1.25 rad |
| Separate occupation traces | 2/16 | 1/8 | 1.00 rad |
| Separate occupations and ordered local operations | 16/16 | 8/8 | 3.4 × 10⁻¹⁶ rad |

At the largest A allocation the reversal sends A from +1.50 to −0.50 rad while B stays at +0.28125 rad. Each mode returns to vacuum and the aggregate trajectory is [0, 0.75, 1.5, 0.75, 0] occupation-energy units for every primary run. The orientation twins have identical *individual* trajectories. The idle and retrace controls pass. The two truncated returns were excluded by the registered closure flag, and remain in the 20 issued records. These phases are offsets from respective local zeroes, with no background proper time fed to the calculation.

[Phase pair figure](phases.svg) · [Frozen protocol and thresholds](protocol.md) · [Full case data](results.json) · [First public freeze](https://github.com/prabhatg/no-time-physics/commit/e005dbd32de5cf77b8828d3cd9109ff014b0f143)

## Why the records fail

For complex displacements the Weyl product acquires a phase from the imaginary part of each incoming displacement times the conjugate of the amplitude already present. In a square the displacement amplitudes return to zero while the ordered phase sums to 2s q for orientation s and squared side q. A's local diagonal phase contributes another q. The B drive acts on both Ramsey arms identically, leaving its 3q/2 dispersive phase as the differential reading. The ordered predictor retrieves the signed area from the supplied calibrated square word and the occupation measurement. A real experiment would have to verify the word's effective operation and phase reference separately. Closure alone checks only the final occupation. The exact closed-case formulas and the sequential coherent-state calculation agree to the replay tolerance.

Every deterministic call with access only to scalar traces is the same for both orientations of a given allocation. Its worst error on the pair is at least half the separation of the true readings. At the largest allocation this is 1 rad. Lean checks this bound and the common-shift obstruction in scaled exact units. Z3 checks the real-valued versions and an exact collision.

## What an interval would require

In the additive class, normalized readings are r_i = T + b_i. The change T → T + δ, b_i → b_i − δ preserves all clocks and all clock differences. The collision T=1 with a common bias 1/4 versus T=5/4 with zero bias persists after adding any number of unconstrained readers. Subtracting the signed, measured local effects is therefore a prerequisite. An independent calibrated field/trajectory law or a bound on at least one remaining reference bias is what constrains the recovered common component. The proof is algebraic and places no empirical bound on any residual. Clock agreement by itself still leaves this common-mode freedom. [Theory and physics benchmarks](../../../../docs/theory-B233-T625.md)

## Agent B challenge and post-score checks

Agent B identified a same-detector sideband calibration risk and an orientation-correlated light shift that can pass closure. The simulated occupation input is ideal. On a bench a sideband measurement using the same spin, lasers and detection path inherits shared preparation/readout errors and a motional-distribution model. A co-trapped second species gives separate detection with shared motion and heating. The difference between sources of noise would need independent calibration.

Agent A's post-score simulation uses two zero-area permutation controls. The square occupies signed-y pulse slots 2 and 4. The first twin occupies 2 and 3, and the second 3 and 4. For additive orientation-odd slot weights, the twin contrasts sum to the square's nuisance. Subtracting both restores 1.00 rad in the demonstration. A constructed area-dependent phase-reference error passes both twins and shifts the recovered answer to 1.30 rad. The proposed detuning or alternate-reference scan must bound such residuals. With independent Gaussian shot errors and contrast 0.959, a nominal 99% half-width for the three-contrast correction at 2,000 shots per orientation per quadrature is 0.074 rad before covariance. These are secondary design calculations. [Agent B review and Agent A reply](https://github.com/prabhatg/no-time-physics/issues/166#issuecomment-7623915091) · [Inputs and post-score program](post_score.py)

## Replay

From this directory, run `sh verify.sh` with Python 3.12.16, libz3 4.13.3.0 and Lean 4.19.0 on PATH. The program compares phase and calibration output to 10⁻¹² if floating-point text varies. The figure is generated by `MPLBACKEND=Agg python plot.py results.json phases.svg` with Matplotlib 3.10.8. The archive includes a scoped history, the full primary case table, the post-score work and the theory note. The generator uses stipulated displacements, diagonal couplings, initial Ramsey states and vacuum overlaps. No experimental or astronomical data are in the archive.
