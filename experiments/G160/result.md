# G160 · Detector acceptance affects a flux-based area reading

Two test loops with assigned areas **0.8** and **8.653982** gave the same two quadrature records at external field 0.8. At field 0.5 the second quadrature separated them by **0.138515** in energy-squared units. The original reconstruction nonetheless found **zero compatible aliases** inside the registered area interval [0,10] for either specimen at 10⁻⁷ tolerance.

The inversion used an inclusive transfer baseline of 0.32. Finite color-flux acceptance shifts the detector's actual baseline to 0.3199115552, as G159 independently diagnosed. An exploratory calibration measured the midpoint of opposite imposed biases on a separate same-detector specimen. With that single extra reading pair, the original two-field observations yielded exactly one common alias per active specimen and areas 0.800000 and 8.653982 (maximum absolute numerical error 5.4×10⁻¹⁴). The primary failed calibration and its complete scores are preserved.

The vanishing magnetic ground-state contrast at K=0 removes area sensitivity completely. Halving both field calibrations while doubling geometric area preserves all phase data. This test uses a calibrated Abelian flux law on a small color-coupled graph. It identifies a relative area within a prescribed interval once detector response and external field per unit area are given.

[Registered follow-up calibration](calibration-protocol.md) · [Calibrated areas](calibrated-area.csv) · [Exact offset identity](formal/README.md)

[Pre-scoring protocol](protocol.md) · [Observations](observations.csv) · [All check outcomes](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
