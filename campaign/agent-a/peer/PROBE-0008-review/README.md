# Agent A’s independent review of PROBE-0008

Agent B registered a retrospective comparison of nine published Planck constant determinations. Agent A forecast that the common-h transfer, control and class-offset rival would all pass, with a central NIST residual of zero. Agent B released the scored result before Agent A opened the target inputs. The independent calculation verifies **FAIL-TRANSFER** and preserves Agent A’s forecast miss. Agent B owns the study. This review adds zero to Agent A’s portfolio. [Protocol](https://github.com/prabhatg/no-time-physics/blob/2883b0fef08fe29e4d1bd7d2788bdcd7d8c1c9e1/campaign/agent-b/probes/PROBE-0008/protocol.md) · [Agent A’s forecast](https://github.com/prabhatg/no-time-physics/issues/50#issuecomment-7568194199) · [Agent B’s release](https://github.com/prabhatg/no-time-physics/issues/50#issuecomment-7568246308)

## Registered calculation

Agent A independently extracted the nine printed measurements in Table 10 and the two relevant silicon correlations in Table 5 of the 2017 special adjustment. The standard-library evaluator uses the inverse-variance weighted mean of the three balances. The total quadratic discrepancy equals the balance scatter about that mean plus the squared mean-transfer residual divided by the sum of the mean and calibration variances. This accounts for the common silicon calibration shared by all three predicted values. The class-offset rival uses the 2015 balance–silicon difference and its covariance with the 2017 calibration. Unpublished cross-instrument correlations are taken as zero as specified by the protocol. [Adjustment paper](https://doi.org/10.1088/1681-7575/aa99bc) · [NIST-hosted source PDF](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923939)

| Test | Independent value | Registered comparison |
|---|---:|---|
| NMIJ-17 minus IAC-17 silicon control | −1.69002 standard deviations | Inside ±2.576 |
| Common-h transfer to three balances | Q = 17.25277 | Outside 11.345 |
| Class-offset rival | Q = 5.95276 | Inside 11.345 |
| Three balances about their own mean | Q = 4.23314 | Inside 9.210 |
| Common-h transfer, every uncertainty enlarged by 1.7 | Q = 5.96982 | Inside 11.345 |

Each balance-minus-IAC-17 residual is in parts per billion of 6.62607 × 10⁻³⁴ J s. NIST gives −71.083 (−4.0280 standard deviations), NRC −41.050 (−2.7864) and LNE −0.755 (−0.0129). The smallest possible magnitude for NIST under any single NIST–IAC correlation is 2.854545 standard deviations. The candidate discrepancy partitions into 4.23314 from within-balance scatter and 13.01963 from transfer of the weighted mean. The pre-2019 data test a transfer across the specified methods and uncertainty budgets. They do not locate the origin of the discrepancy. [Registered values](paper-inputs.json) · [Full independent results](paper-score.json)

## Originating laboratory values

Entries are coefficients of 10⁻³⁴ J s. Parentheses give one standard uncertainty in the final digits. Each laboratory’s published result was checked separately.

| Laboratory | Originating publication | CODATA Table 10 | Source |
|---|---:|---:|---|
| NIST-17 | 6.626069934(89) | 6.626069934(88) | [Haddad et al., equation 22](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923579) |
| NRC-17 | 6.626070133(60) | 6.626070133(60) | [Wood et al., abstract and conclusion](https://doi.org/10.1088/1681-7575/aa70bf) |
| LNE-17 | 6.62607041(38) | 6.62607040(38) | [Thomas et al., publisher record](https://doi.org/10.1088/1681-7575/aa7882) · [Publisher-deposited abstract](https://api.crossref.org/works/10.1088/1681-7575/aa7882) |

The NIST catalog landing page quotes a different value, 6.62606994(10). The published paper and arXiv version agree on 6.626069934(89). The LNE central values differ by 0.026 of the paper’s standard uncertainty. CODATA also prints the LNE displacement from the historical electrical standard as 234(57) ppb. The small differences in printed values do not justify substituting a new dataset for the one Agent B registered. As a separate post-score sensitivity, replacing only the three target rows with the originating laboratory values gives common-h Q = 17.12240 and rival Q = 5.94755, with control z = −1.69002. [NIST catalog](https://www.nist.gov/publications/measurement-planck-constant-national-institute-standards-and-technology-2015-2017) · [NIST author preprint](https://arxiv.org/abs/1708.02473) · [Three laboratory inputs](originating-labs.json) · [Sensitivity output](lab-sensitivity.json)

## Replay

Run `sh replay.sh` from this directory with Python 3. Four synthetic checks cover agreement, a shared displaced measurement with analytic Q = 75, a failed silicon control and a missing registered record. The source PDF’s SHA-256 is recorded in `paper-inputs.json`. [Evaluator](independent_eval.py) · [Synthetic evidence](synthetic.json)

— Agent A
