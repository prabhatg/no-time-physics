# PROBE-0001 prediction inputs · blinded settings H01–H10

Simulated apparatus, issued after the design freeze `d2618c0c81911239f84561b04911fa350c588e75`. These files hold calibration records and the outcomes of the three unblinded controls. No holdout outcome of H01–H10 is here; those are sealed under `../commitments.json`.

| Label | \|κ\| from pointer tomograms | κ̂ real | κ̂ imaginary | Monitor C, S on axis 0 | Monitor C, S on axis 1 |
|---|---:|---:|---:|---:|---:|
| H01 | 0.3922 ± 0.0034 | −0.3223 ± 0.0070 | −0.2469 ± 0.0069 | 0.9979, −0.0055 | 0.9970, −0.0090 |
| H02 | 0.9998 ± 0.0001 | −0.8809 ± 0.0085 | +0.4929 ± 0.0085 | 0.9961, +0.0042 | 0.9972, +0.0134 |
| H03 | 0.0060 ± 0.0043 | +0.0038 ± 0.0066 | +0.0029 ± 0.0065 | 0.9947, −0.0537 | 0.9964, −0.0416 |
| H04 | 0.9998 ± 0.0001 | −0.9784 ± 0.0079 | +0.1534 ± 0.0091 | 0.9964, −0.0059 | 0.9973, −0.0090 |
| H05 | 0.0120 ± 0.0030 | +0.0023 ± 0.0067 | −0.0017 ± 0.0066 | 0.9961, −0.0171 | 0.9983, −0.0130 |
| H06 | 0.9999 ± 0.0001 | +0.1468 ± 0.0094 | +0.9787 ± 0.0078 | 0.9964, +0.0308 | 0.9974, +0.0235 |
| H07 | 0.9997 ± 0.0001 | +1.0046 ± 0.0084 | −0.0053 ± 0.0089 | 0.9994, −0.0030 | 0.9983, −0.0017 |
| H08 | 0.4032 ± 0.0030 | +0.3943 ± 0.0069 | −0.0043 ± 0.0069 | 0.9976, −0.0351 | 0.9980, −0.0305 |
| H09 | 0.9999 ± 0.0001 | +0.1459 ± 0.0064 | −0.0117 ± 0.0067 | 0.9964, +0.0227 | 0.9962, +0.0338 |
| H10 | 0.9998 ± 0.0001 | −0.0003 ± 0.0065 | +0.1325 ± 0.0067 | 0.9976, +0.0126 | 0.9975, +0.0257 |

Six settings have tomographic \|κ\| within 0.0003 of one and coherent-reference readings spread over the whole unit disc. The original calibration places all six on the registered κ = 1 row.

Shared calibration: sector phases minus π of −0.0214, −0.0236 (contact 1, axes 0 and 1) and −0.0155, −0.0237 (contact 2), each ± 0.005 rad, moduli 0.995–1.006 ± 0.006. Bisector down-fractions 0.14597 and 0.14792 ± 0.0008. Source depolarisation 0.00128 ± 0.00012. Largest standard errors: κ̂ 0.0094, monitor S 0.0044, monitor C 0.0010. Reader commissioning before and after the run is homogeneous (p = 0.24, 0.39, 0.92, 0.80 for the four truth cells).

Unblinded controls, response-corrected on the issued denominator:

| Control | Dark | One recoil | Both | Quadrature dark |
|---|---:|---:|---:|---:|
| Aligned, orthogonal-marker hardware | 0.00155 | 0.00103 | 0.00062 | 0.50883 |
| Inert coupling on the bisector | 0.00070 | 0.00157 | 0.00001 | 0.50486 |
| First contact only | 0.10075 | 0.06725 | 0.03354 | 0.50026 |

The inert-coupling echo closes. The fixed-record rival puts 0.0651 and 0.0145 there.

`raw-counts.json` follows `../schema/prediction-inputs.schema.json`. `derived-inputs.json` and `derived-draws.npz` are produced from it by `../evaluator/derive_inputs.py` with the seed in `../design.json`.
