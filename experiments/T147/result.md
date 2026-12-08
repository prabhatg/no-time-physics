# T147 · Continuously running clocks across a reservoir cycle

A finite model calibrated at one short contact predicted the terminal readings of two different continuously evolving clocks and their joint quadrature on both held preparations. Replacing the measured address-selection rule with a uniform one failed eleven of twelve readings.

| Preparation | Aperture | Mechanical reading | Doublet fringe | Joint reading |
|---|---|---|---|---|
| full_bridge | last | -0.52830 +1.01392i | 0.86171 +0.28445i | -0.24166 -1.17497i |
| full_bridge | two_sample | -0.20586 +1.12985i | 0.88450 +0.07421i | -0.16078 -1.22303i |
| empty_split | last | -0.65075 +0.24032i | 0.65487 +0.54545i | -0.47254 -0.80002i |
| empty_split | two_sample | -0.50157 +0.52180i | 0.75534 +0.37762i | -0.34340 -0.91151i |

## Frozen numerical forecasts

| Model | Passed | Worst absolute error | Preparation and reading |
|---|---|---|---|
| Addressed finite battery | 12 / 12 | 0.001676 | empty_split · last_osc |
| Uniform selector | 1 / 12 | 0.073348 | empty_split · last_osc |

For each realization the mechanical displacement and velocity carry over through frequency changes, and the quantum amplitudes carry through successive rotations. The last read and the two-sample finite aperture genuinely differ. The held oscillator/quantum solver integrated continuous-time equations between contacts and retained all launches. These readings distinguish material memory and selector bias; they assume a shared calibrated contact-cycle duration of 0.55, explicit clock response functions and an external switching schedule. The mechanical readout includes changing oscillator amplitude.

The common labelled census measured address alignment 0.7985077 ± 0.0015669 and the conditional breakup acceptance 0.5963440 ± 0.0019165 (one binomial standard error each). The held targets are finite synthetic ensemble means. They were computed by explicit address and orientation enumeration. The 0.01 acceptance threshold uses the registered absolute units. The scores share calibration and instrument histories.

[Assumptions and comparator definitions](protocol.md) · [Raw instrument records](raw.csv) · [Numerical forecasts](predictions.csv) · [All comparisons](scores.csv) · [Figure](figure.svg).

The scoped protocol/code commit was `c23d5dc422867c642a8c33695dc9276916bcdf83` and the numerical forecast commit was `bbf24e2a6d249663c8bcac50b8e57a0257701c39`. [Deterministic replay instructions](README.md).
