# T83 · Can one excess interval predict two continuously running materials?

On the held preparation the weak-probe excess interval was 0.159084 in inverse hopping-energy units (ℏ=1). It predicted A's returned coherence within 0.003791; B's error was 0.034996. The registered two-material criterion required errors below 0.01 for each clock and failed. At the weak local contrast η=0.03, the errors fell to 0.00002386 and 0.00024125.

| Held material | Gap in energy units | Predicted phase (rad) | Measured phase (rad) | Measured visibility |
|---|---:|---:|---:|---:|
| A | 0.20 | −0.031817 | −0.029907 | 0.996723 |
| B | 0.65 | −0.103404 | −0.098000 | 0.965409 |

A single duration rotates an ideal qubit with visibility one. The measured B visibility alone gives an error floor of 0.034591 for any unit-visibility prediction, even one that perfectly fitted the phase. Both qubits accumulate the free phase throughout the interaction. The diagonal clock energy changes the contact scattering and entangles the clock components with output channels. Tracing those channels and conditioning on a return changes the result.

The reference comes from the derivative of the returned state at zero gap and is fixed before probing either finite gap. An independent seven-site finite difference recovered the analytic derivative within 5.15×10⁻¹¹ for all eight cases. Using the fixed susceptibility from k=π/2 gave held errors 0.003726 and 0.035190. Both comparisons are excess phases relative to a synchronized free clock. Spin-dependent scattering and filtering are also present in established traversal-clock theory. [Büttiker, Physical Review B 27, 6178 (1983)](https://doi.org/10.1103/PhysRevB.27.6178)

[Frozen protocol](protocol.md) · [Raw simulated readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
