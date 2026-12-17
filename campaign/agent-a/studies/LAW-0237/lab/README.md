# How heavy must the modes be in the laboratory?

[Plan](plan.md) · [Table follow-up](extra.md) · [Calculation](lab.py) · [Log](lab.log) · [Replay](replay.sh)

**Numerical conclusion.** At fixed distant Newton calibration, 6.3 meV predicts a torque far above the single-Yukawa limits for two nearly aligned responses. A 20 meV pair can escape this experiment. The laboratory scale is about 13 meV. Quoting a new joint 95% mass limit would require a two-template analysis. Survival here leaves source dynamics, causal cones, cosmology and quantum completion open.

## From the tree to the instrument

The [flat exchange calculation](../../LAW-0230/gravity.md) gives massive-to-massless tensor residues 1/(2p) and r/(2p) for a source and test mass on one leaf, with p=.0086543123993 and r=1−2p. The slow-source tensor contraction changes from 1−1/2 to 1−1/3. Multiplying by their ratio 4/3 gives

    V(d) = −G∞ M₁ M₂ [1 + α₁ exp(−d/λ₁) + α₂ exp(−d/λ₂)] / d
    (α₁,α₂) = 2(1,r)/(3p) = (77.03289,75.69955)
    (λ₁,λ₂) = 197.3269804593025 (1,√r) / m    in μm for m in meV.

The added strength is 152.73244. Differentiation gives the extra factor 1+d/λᵢ for each point force. A torsion balance measures an angular derivative integrated over patterned matter. Its published potential limits already account for geometry. Multiplying the limits by a point-force factor again would be wrong. This test assumes linear unscreened static exchange, common visible matter and negligible corrections to the macroscopic G calibration.

## A graph reading with a numerical check

[Lee et al., PRL 124, 101101, Fig. 5](https://arxiv.org/pdf/2002.11761#page=4) probed gaps down to 52 μm. On the lower logarithmic panel 152.73 lies about 9% from 10² toward 10⁴. The intersection is roughly .15 decade to the right of .01 mm, about 14 μm. Allow 12–16 μm for a rough visual reading. This band describes reading precision only. The unit-strength crossing near 39 μm agrees with the published 38.6 μm. A [2026 torsion-balance study](https://www.nature.com/articles/s41467-026-78187-4) discusses a possible 15 μm separation as a projection. It does not supply a stronger measured limit here. This check covers selected tests.

[John G. Lee, UW dissertation (2020), §11.4, Table 11.4](https://digital.lib.washington.edu/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download) gives the numerical single-Yukawa fits of the same experiment. Count this information once. The 5–50 μm rows in lab.py use printed ranges, best fits, widths, positive contours and absolute limits. The absolute column at 14 and 16 μm falls from 208 to 83, the positive column from 268 to 106. The latter uses a Δχ²=6.17 contour. The absolute column uses a symmetric Gaussian integral described as .95. Substitution of the printed values yields .95350–.95507, consistent with rounding a two-sigma convention to “95%”. A .003 tolerance failed for all rows. The replay prints the discrepancy with a .006 check and keeps the tabulated limits unchanged.

For each column L interpolate log L in log λ. Evaluate H=Σ αᵢ/L(λᵢ), assuming both torque responses enter the same contrast with the same sign. This is a transfer rule for nearby templates. The ratio of the ranges is .99131. That small separation motivates the approximation, without fixing the correlation of profiled torques.

| Single-mode convention | L=1, μm | L=152.73, μm | m if both at either end range, meV | H=1, meV | H at 6.3 | H at 20 |
|---|---:|---:|---:|---:|---:|---:|
| Absolute | 38.63 | 14.64 | 13.36–13.48 | 13.42 | 65.62 | .04195 |
| Positive | 40.66 | 15.18 | 12.89–13.00 | 12.94 | 53.50 | .03243 |

The endpoint brackets follow from monotone L **within this rule**. Replacing printed grid positions by 10^(.70+.05j) μm as a rounding check gives 13.38 and 12.97 meV. A decimal place on a mass estimate is already sensitive to the convention. At 6.3 meV the ranges are 31.32 and 31.05 μm. Even the individual positive fractions are 27.48 and 26.02. At 20 meV the ranges are 9.87 and 9.78 μm.

## The correlation needed to reverse the result

Consider whitened linear torque vectors uᵢ after a **common** linear nuisance fit including calibration priors as extra rows. Use the single-mode best fits bᵢ and widths sᵢ as Gaussian summaries. Then ||uᵢ||=1/sᵢ and the residual at Einstein y satisfies y·uᵢ=bᵢ/sᵢ². Put vᵢ=αᵢ/sᵢ and ρ=s₁s₂ u₁·u₂. For D=Σ αᵢ uᵢ,

    χ²_tree − χ²_E = ||D||² − 2 y·D
                   = v₁² + v₂² + 2ρv₁v₂ − 2 Σ αᵢ bᵢ/sᵢ².

**Numerical stress test.** At 6.3 meV this exceeds 6.17 whenever ρ>−.97290. Reversal would require almost perfectly opposed projected torques. At 20 meV it stays below 6.17 for all correlations. This compares to Einstein, with 6.17 a reference scale only. Calibration nonlinearity and the validity of the Gaussian away from each optimum are untested. Extreme tail probabilities would be unreliable.

**Certified algebra (Z3).** No mixed norm outside the triangle bounds exists for |ρ|≤1. Vectors (1,u) and (1,±v) with u²=v²=3 have identical lengths and identical projections on (1,0) yet different cross products. Even with orthogonal raw signals, profiling a nuisance of shape (x,y) with prior precision k gives W=I−(x,y)ᵀ(x,y)/d, d=x²+y²+k>0. Z3 verifies det W=k/d after clearing denominators. Flipping y changes the cross term and preserves both diagonal entries at x=y=k=1. These controls explain why single-mode curvature alone cannot determine the likelihood.

## Fisher information and normalized evidence

For parameters (ln m, α₁, α₂) the whitened design J has columns (∂D/∂ln m, u₁, u₂). Fisher is JᵀJ. Divide the first row and column each by m for the mass coordinate. Only the first diagonal applies when p and the tree strengths are fixed. In the Gaussian interpretation the published widths give the two strength diagonals 1/sᵢ². The directions and their mass derivatives are missing.

The planned synthetic null takes y=0 and u=e₁/s. For an exploratory test matching **both** fitted means and widths choose y=(2,0,0), h=b/(2s), x=ln(λ/μm) and

    u = (h, √(1−h²) cos(ωx), √(1−h²) sin(ωx)) / s.

Any ω reproduces the one-template Gaussian estimates exactly. The measured profile may depart from Gaussian. An orthogonal residual cancels in likelihood ratios. Centered derivatives at two steps agree. At 13.4 meV the upper triangle in the order (11,12,13,22,23,33) is

| Response | 11 | 12 | 13 | 22 | 23 | 33 | Rank |
|---|---:|---:|---:|---:|---:|---:|---:|
| Null | 516.44 | −.50952 | −.48002 | .00050270 | .00047359 | .00044617 | 1 |
| ω=0 | 516.74 | −.50953 | −.48001 | .00050270 | .00047359 | .00044617 | 2 |
| ω=10 | 905.09 | −.52019 | −.46847 | .00050270 | .00047296 | .00044617 | 3 |

Ranks use the unrounded Jacobian. At ω=10 the smallest singular value is only 1.09×10⁻⁶. This is poor separation of strengths even with full rank. The log gives both benchmark masses as well.

For fixed p, no extra nuisance parameters in these reduced models and a normalized prior dm/[m ln(U/4)] on 4–U meV, integrate exp(y·D−||D||²/2) against that prior. Einstein has D=0. At U=40 the sub-5 μm responses hold b,s at their 5 μm values. U=39 avoids that extension.

| U in meV | Z_tree/Z_E, null | ω=0 | ω=10 |
|---|---:|---:|---:|
| 39 | .4010 | .7231 | .7234 |
| 40 | .4076 | .7262 | .7265 |

These are conditional numerical comparisons. Neither the joint experimental evidence nor its full Fisher matrix is identifiable here. A moving-map branch requires a predicted torque and normalized prior over histories and couplings. Its evidence remains undefined in this comparison.

**Records.** Angular harmonics of the pendulum at calibrated gaps would test the heavy pair. Duration comes from externally calibrated rotation and instrument timing. Length comes from metrology, material geometry and the input ℏc conversion. Neither standard follows here from order counts. A fundamental metric reproducing the same records remains allowed.

Run `bash replay.sh` using the study's numerical environment. No network or Lean installation is needed for this subtest.
