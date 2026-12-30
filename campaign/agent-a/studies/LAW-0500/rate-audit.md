# LAW-0500 · Independent audit of shared rates

**Result.** Ten triangles in the European optical network are consistent with transitive rates. Their six independent cycle coordinates give $Q=6.4217$ and nominal $p=.3776$. A scalar rate per clock predicts the same observations whether the rates come from local records or from conventional evolution in a background time. Constant clock offsets disappear completely.

[Decision before extraction](gate.md) · [input tables and code](ratecheck.py) · [results](ratecheck.log)

## Selection and measurement

Use the European option in the gate because one primary paper gives the measured ratios and their correlations together. M. Pizzocaro et al., [International optical clock comparison using the European optical fiber network](https://doi.org/10.1103/l4bh-ryxs), Physical Review Research **8**, 033250 (2026), [published article](https://harvest.aps.org/v2/journals/articles/10.1103/l4bh-ryxs/fulltext), Tables II and III on pp. 3 and 9. Also available as [arXiv:2604.27963](https://arxiv.org/pdf/2604.27963), pp. 10 and 17. The numerical data in the script are transcribed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with abbreviated labels and changed units. The calculations below are our own. This is an analysis of the published tables. The paper cites [a deposit](https://doi.org/10.5281/zenodo.16539534) which I could not retrieve here.

Use every available triangle, with one letter per clock. H is SYRTE-Hg, N is NPL-E3Yb+3, P is PTB-Yb1E3, I is IT-Yb1 and S is NPL-Sr1. These five clocks form a complete graph. Row 5 adds E, PTB-Yb1E2, with only one neighbor and hence no cycle. The authors withheld ratios for PTB-Sr3 because of a laser-related shift. No ratio was manufactured by combining other rows.

During two months in 2023 the laboratories coordinated operations, used optical combs and stabilized fiber links, and reported pair-specific valid data intervals. The clocks were compared during overlapping runs. Not all edges have identical time coverage. The statistical uncertainty was enlarged by the daily Birge ratio when above one. The total uncertainty accounts for systematic corrections and the relativistic redshift, which can differ between local and remote ratios. Table II gives measured campaign ratios. The least-squares reference ratios in the caption of Fig. 3 set the plotting origin. They were **not used** as our observations. Nonclosure exceeds decimal rounding in several cycles and is not algebraically forced to vanish. The edges are also not independent experiments. A common clock and a common noise history enter several edges.

## Test

For a ratio $R_{ij}=f_i/f_j$ of rates per common parameter, any constant clock-origin shift or rescaling of the common parameter cancels. Define the signed residual $d_{ijk}=10^{18}\log(R_{ij}R_{jk}/R_{ik})$. A flat rate assignment gives $d=0$. A direction-dependent link gain $e^{h_{ij}}$ adds $10^{18}(h_{ij}+h_{jk}-h_{ik})$. Every gain of the form $h_{ij}=b_i-b_j$ is invisible. This includes clock-specific scale factors fixed throughout the measurements. A failure could also arise from drift over mismatched intervals or ordinary link biases.

The script uses 70-digit decimal logarithms. Each residual is checked against direct multiplication before taking one logarithm. The linearized covariance of the log ratios uses the printed fractional standard uncertainties $s_i$ in units of $10^{-18}$ and Table III, $V_{ij}=s_i s_j r_{ij}$. Unlisted correlations were set to zero. For the cycle matrix C with entries +1, +1, −1 on the three edges, the covariance is $CVC^T$. Standardized row errors below include correlation. The rightmost column shows how ignoring it can obscure deviations.

| Cycle | Residual | Standard error | z | Error assuming independent edges |
|---|---:|---:|---:|---:|
| HNP | −37.26 | 21.85 | −1.70 | 80.99 |
| HNI | +3.65 | 20.05 | +.18 | 87.53 |
| HNS | +9.73 | 24.70 | +.39 | 85.50 |
| HPI | +33.00 | 22.91 | +1.44 | 85.68 |
| HPS | +37.88 | 25.06 | +1.51 | 84.15 |
| HIS | +8.43 | 27.50 | +.31 | 90.39 |
| NPI | −7.91 | 11.32 | −.70 | 33.46 |
| NPS | −9.11 | 6.21 | −1.47 | 22.57 |
| NIS | +2.35 | 11.31 | +.21 | 39.12 |
| PIS | +3.55 | 12.35 | +.29 | 37.92 |

Use the gate's two-sided threshold $.05/(3\times10)$ per triangle, giving $|z|>3.1440$. No crossing. The largest standardized magnitude occurs for HNP. Its unadjusted p is .0882 and the single-row Gaussian likelihood ratio of closure to a free edge defect is $\exp(-z^2/2)=.234$. This is a comparison with a saturated fit, not odds for physical theories. The tightest row NPS would have only .531 power for a $2\times10^{-17}$ defect. It needs about $2.47\times10^{-17}$ for 80% power at this threshold. HNP needs $8.71\times10^{-17}$. A timed model assigning the same rates to the same nodes has likelihood ratio **one** against that relational assignment at any precision.

As a descriptive joint check use the six cycles through any fixed node of the five-node graph. Their rows are independent because each contains a unique edge opposite that node. They span the cycle space of dimension $10-5+1=6$. For these six coordinates compute $Q=d^T(CVC^T)^{-1}d$ by a Cholesky solve. All five basis choices agree to better than $10^{-8}$. The reported p assumes unbiased Gaussian errors with the stated covariance. It is not an additional primary comparison.

## Sensitivity and interpretation

Reconstructing the fractional uncertainties from the printed absolute parentheses gives $Q=6.391$, p=.381. Dropping the correlations gives $Q=.542$, p=.997. The latter gives an artificial impression of exceptional agreement. The script also bounds the effect of rounding. Move each central value by half of the final printed place, each fractional uncertainty by half a unit of its last place and each correlation by .0005 (unlisted values by .001). For each cycle write $b$ for its signed uncertainty vector, $e$ for its perturbation and $R'$ for the true correlation matrix. Expand $(b+e)^T R'(b+e)$, discard the nonnegative quadratic term in e and bound the linear and matrix errors by absolute values. The largest resulting upper bound on $|z|$ is 1.875 at the reported precision. This checks table precision, not hidden systematics.

This is an offset-independent rate comparison on an existing coordinated network. It supplies no absolute epoch or second, propagation length, causal direction, or proof that initially independent quantum clocks can find each other without shared mode and link calibrations. The optical ratios do not measure the quantum overlap triangle proposed in the other family. A rate test with extra leverage would reverse a link while preserving the same clock overlap window, compare redundant routes and record both the rate change and a two-way delay with calibrated internal latencies.
