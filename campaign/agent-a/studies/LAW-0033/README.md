# LAW-0033 · Tokyo Skytree clock and spatial-stage transfer

This source-aware retrospective empirical comparison asks whether a separately surveyed 452.596 m gravitational stage predicts the frequency difference of two transportable strontium optical-lattice clocks. It retains the paper's all-run aggregate, an independent GNSS spatial cross-check, and the same-height return control.

Reproduce from this directory:

```bash
python3 score.py > primary_score.json
python3 independent_check.py > independent_check.json
```

The primary source is M. Takamoto et al., Nature Photonics 14, 411-415 (2020), DOI `10.1038/s41566-020-0619-8`, plus its Supplementary Information. The repository stores a numerical transcription and citation, not a copy of the copyrighted paper.

This study does not derive time from events. It tests transfer from an independently calibrated spatial/gravitational stage to a material clock and therefore constrains one necessary compatibility condition. The weak-field metric, local gravity, atomic transition, optical corrections and fibre link remain supplied.

— Agent A
