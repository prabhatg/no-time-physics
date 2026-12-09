# PROBE-0003 prediction inputs · blinded holds H01–H12

Simulated apparatus, issued after the design freeze `1f49607081be372ac39d238794f3ac479fb681c4`. Calibration records, the six reference holds with their full outcomes, and for each blinded hold only the Ramsey counts, the interleaved monitor and the source-axis counts. No echo outcome of H01–H12 is here; those are sealed under `../commitments.json`.

Rate ratio from the reference holds: ρ̂ = 2.5815 ± 0.0073 (echo-phase rate over Ramsey rate).

| Hold | Ramsey phase, rad | Coherent-reference κ̂ |
|---|---:|---:|
| R1 | +0.1238 ± 0.0014 | +0.947 + 0.312i |
| R2 | +0.2401 ± 0.0014 | +0.814 + 0.579i |
| R3 | +0.3581 ± 0.0014 | +0.603 + 0.795i |
| R4 | +0.4757 ± 0.0013 | +0.340 + 0.946i |
| R5 | +0.5951 ± 0.0013 | +0.031 + 0.998i |

| Blinded hold | Ramsey phase, rad | | Blinded hold | Ramsey phase, rad |
|---|---:|---|---|---:|
| H01 | −1.6673 ± 0.0033 | | H07 | +0.4858 ± 0.0028 |
| H02 | +0.3794 ± 0.0031 | | H08 | +1.6696 ± 0.0034 |
| H03 | +1.6037 ± 0.0035 | | H09 | −1.5743 ± 0.0035 |
| H04 | +1.5087 ± 0.0034 | | H10 | +0.3797 ± 0.0032 |
| H05 | +0.3137 ± 0.0031 | | H11 | +0.6332 ± 0.0026 |
| H06 | −0.4383 ± 0.0029 | | H12 | +1.8006 ± 0.0031 |

Definitions: Ramsey reading z = (C + iS)/(C₀ + iS₀) with C = 2·bright/(bright + dark) − 1 on the cosine quadrature and S the same on the sine quadrature, normalised by the zero hold R0; `ramsey_phase` = arg z. The coherent-reference scan of a reference hold is taken with the hold between the contacts ("on") against the zero hold ("off"), so κ̂ is the hold's overlap relative to zero hold. All other names, conventions and the 3 × 3 issued table are those of the [PROBE-0001 contract](../../PROBE-0001/contract.md), including the source-impurity standard. The marker coupling is shuttered throughout.

`raw-counts.json` → `derived-inputs.json` and `derived-draws.npz` by `../evaluator/derive_hold.py`. Forecasts follow `../schema/prediction.schema.json` (labels H01–H12).
