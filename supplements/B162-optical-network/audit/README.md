# Independent check of the optical-clock network

A direct fit of the ten instrument frequencies gives **χ² = 34.99058154 for 29 degrees of freedom** (upper-tail p = **0.20484924**) under the paper's reported correlations and zero central values for omitted terms. Dropping the off-diagonal terms gives **χ² = 50.59245508** (p = **0.00779115**). This reproduces the contrast between the full covariance test and the diagonal sensitivity calculation.

## Source and independent calculation

The script reads the authors' arXiv PDF, which embeds the supplement, using PyMuPDF. It reads both clock identities from physical columns in Table 2 and recovers 38 center values, printed uncertainties and transfer methods. An independent parser recovers all 242 printed coefficients from Supplemental Table S3. All entries match the secondary analysis inputs. [Lindvall et al., Optica 12, 843–852 (2025)](https://doi.org/10.1364/OPTICA.561754) · [Author PDF with supplementary tables](https://arxiv.org/pdf/2505.06763)

The fit uses the original log ratios and a ten-node incidence matrix with one node fixed as the arbitrary reference. It solves the nine-parameter generalized least squares normal equations at 75 decimal digits. This avoids subtracting optical log ratios at machine precision or using the secondary analysis's cycle vector as data. A separate rank-based forest calculation recovers tree edges 1, 2, 3, 4, 5, 7, 13, 15 and 18. All 29 resulting log closures agree with the printed cycle CSV to its last displayed digit; the worst absolute difference is 4.87×10⁻²⁸ in log-ratio units.

## Covariance and interpretation

The joint statistic accounts for signed correlations across measurements and between cycles sharing tree edges. Same-clock systematics, measurement overlap and common time-transfer equipment contribute. The three-decimal coefficients and the two-significant-digit fractional standard uncertainties are printed estimates. Cross-method correlations omitted by the authors have reported magnitudes below 0.01; their central value here is zero. The source itself cautions that some uncertainties, especially for comparisons involving INRIM GNSS, SYRTE Sr and PTB Sr, may be underestimated. A bound on each individual cycle's standard uncertainty does not establish a worst-case bound on the global statistic or p-value.

The full-covariance result has no global rejection at 5% under these assumptions. The significant diagonal-only sensitivity result illustrates why ignoring correlations changes the interpretation. A single global test does not settle every pairwise discrepancy or establish a shared microscopic clock law. These are corrected campaign frequency-ratio means; the original time series and route corrections were not independently reduced here.

## Reproduce

Use Python, NumPy, SciPy, mpmath and PyMuPDF. Run `python3 audit.py paper.pdf /path/to/secondary-optical-analysis`. The CSVs in the second directory are used only to check the independently recovered table entries and published residuals. [Independent code](audit.py) · [Numerical output and original PDF checksum](result.json)
