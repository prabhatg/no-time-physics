# Gate 1 · The slope of the optical Hubble diagram

**Reject the fixed transfer to standardized B.** In the frozen model each factor of two in scale factor doubles photon number while halving photon energy. That makes distant optical supernovae too bright even after adjusting the luminosity zero point. A redshift-dependent change of the source or the estimator is a serious escape.

![Pantheon+ shape and sensitivity](test.svg)

## From released records to the likelihood

[Decision before the fit](gate.md) · [Pantheon+ analysis](https://arxiv.org/abs/2202.04077) · [Pinned release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8/Pantheon%2B_Data/4_DISTANCES_AND_COVAR) · [DESI DR2 flat model](https://arxiv.org/abs/2503.14738) · [Reduction](compress.py) · [Products](reduced.json) · [Scores](shape.log)

The files Pantheon+SH0ES.dat and Pantheon+SH0ES_STAT+SYS.cov have Git blob IDs cce857db0c15e9ce7a0e0ce77452b6ff62af969a and d1a1498154e7ba826df14bdbef35ebcb7f5efba1. Use the full 1701-row ordering. Select IS_CALIBRATOR=0 and .023 ≤ zHD ≤ .45. Rows 330 through 1454 zero-based yield **1,125 light curves of 1,063 distinct CIDs**. Retain duplicate correlations and all statistical and systematic terms. Both selected triangles match. No diagonal error is added again. Use m_b_corr, never an anchor modulus or an inferred H₀.

Write $z=z_{\rm HD}, h=z_{\rm HEL}$, $\Omega=.2975\pm.0086$ and

$$r(z)=\int_0^z [1+\Omega((1+u)^3-1)]^{-1/2}du,\quad
y=m_{B,\rm corr}-5\log_{10}[(1+h)r(z)]-24,\quad
t=-2.5\log_{10}(1+z).$$

The arbitrary pivot 24 drops out. Use flat matter plus vacuum over this interval. 32 and 64 point Gauss integrals agree within $2\times10^{-13}$ mag. Assume the BAO shape estimate is independent. Marginalize its linearized shift by adding $vv^T$ to the covariance, using the central derivative with step .00001 times .0086. Ignore residual survey cross-correlation with BAO. Geometry depends on the assumed expansion history. It does not use the absolute sound horizon.

Model $y=U b+g t+$ noise. Whiten with the Cholesky factor of the resulting covariance, project out whitened nuisance columns U by QR, and call the two remaining vectors Y,T. The primary U is a column of ones. With $(A,B,C)=(Y^TY,Y^TT,T^TT)$ the fixed-model statistic is $Q(g)=A-2gB+g^2C$. Check against independent Schur elimination. The minimum occurs at $B/C$ with error $1/\sqrt C$. The fitted slope diagnoses the two fixed points. It does not replace the unit prediction. The two-sided threshold for .025/64 is 3.54634. For separation d in standard errors, power is $\Phi(d-c)+\Phi(-d-c)$ at critical c. This is a conservative allocation for repeated searches since 0507. It cannot remove model selection after seeing prior summaries.

|Assumption|Slope ± SE|Pull from 1|ln L(1)/L(0)¹|Power if zero|
|---|---:|---:|---:|---:|
|Primary|.04569 ± .04706|−20.28|−205.14|≈1|
|17 survey zero points|.03495 ± .08713|−11.08|−61.26|≈1|
|Free color and stretch trends|.04248 ± .04739|−20.21|−203.74|≈1|
|Only through .15|.02511 ± .18410|−5.30|−14.01|.970|
|Only through .10|−.20552 ± .42594|−2.83|−3.89|.115|
|Additional free linear drift in z|.31917 ± .90939|−.75|−.219|.0072|

¹ Natural log of the profile likelihood ratio. At 1, Q=1454.78, at 0, Q=1044.49 for 1124 fixed-slope degrees of freedom. Against the fitted slope, zero loses just .47 in log likelihood. The primary test reaches 90% power at |Δg|=.2272. Its upper endpoint .21258 would raise the example rate by **at most .568%** under this template, against the known 3.999% split. Moving Ω by three input errors, excluding DES, narrowing color, changing the heliocentric convention or compressing to 17 correlated bins preserves the primary decision. The plot uses bin means with marginal errors, separately centered on each model's binned GLS intercept. The likelihood uses individual records.

**Scope.** An intrinsic term −gt added to the fixed gain model cancels it exactly. Even linear evolution is nearly degenerate on this interval. The prediction assumes standardized rest B translates like monochromatic B and that the published corrections and covariance are applicable. At .45 the red band edge corresponds to 566.1 nm emitted. The red wing of V can cross it, affecting color fitting, even if central B and V stay inside. A modified detection horizon can change selection, training and K corrections. Color and survey controls probe part of this dependence. A raw spectral and injection analysis would be needed to test that broader model. No 20σ claim about emergence or about all photon interactions follows.

## Can an arbitrary spectral kernel hide the effect?

[Additional rule before scoring](extension.md) · [Optimization](envelope.py) · [Weights and results](envelope.log) · [Formal inequalities](Work.lean)

For a stationary gain rate $k(\lambda)\ge0$ per unit log expansion, let $F$ be a primitive of $(2.5/\ln10)k$ in log wavelength, expressed as a function of wavelength. The brightening in magnitudes is $A_w(z)=F(w(1+z))-F(w)$. The same piece of the wavelength path is traversed by a shorter-wavelength source at higher redshift. Thus for $s(z)=1.25(1+z)-1$,

$$A_{550}(y)-A_{550}(x)=A_{440}(s(y))-A_{440}(s(x)).$$

This identity permits a cross-band test without a luminosity calibration. For x=.005 and y=.060 the B interval is [.25625,.325]. By monotonicity the expected near-minus-far residual for [.14,.25] against [.325,.45] bounds the V brightening from above. Observed **.00200 ± .02538 mag** (282 and 189 rows, unchanged with object weighting). The adjusted central target $5\log_{10}(72.30/69.52)=.08514$ mag lies below the upper endpoint .09201. At the edge versus zero, log likelihood ratio −5.36, power .424. Far slices starting at .375 and .4375 give upper endpoints .11922 and .20882. **The preselected general bound is inconclusive.**

### Exploratory bound using a distribution of redshifts

Use 18 bins with residual means y, covariance V and first differences $(Dy)_j=y_j-y_{j+1}$. Append zero boundary weights to the 17 nonnegative coefficients u. An infinitesimal positive step in brightening inside bin j contributes to $u^TDy$ in expectation with a coefficient between the two neighboring weights. This follows by splitting the bin's sources on either side of the step. For the desired mean V integral let $P_j$ bound the fraction of target paths crossing any point in bin j. Use zero calibration redshift conservatively, so only bins reaching above .25 count and the shifted endpoint must pass their lower edge. Require **both** neighboring weights ≥ $P_j$. Integration then bounds the target by $E[u^TDy]$, even for a spiky positive spectrum. Lean proves the finite nonnegative sum step. The integral follows for finite positive measures by integrating the pointwise inequality with consistent endpoint conventions.

Set $q_j=\max(P_j,P_{j+1})$. Minimize $u^TDVD^Tu$ subject to $u\ge q$ by nonnegative least squares on $u-q$ using a triangular square root. Verify feasibility, nonnegative gradient and complementary slackness. This uses geometry, target redshifts and covariance to choose weights. No measured residual enters that optimization. The choice of this analysis followed the first fit.

|Target V sample|Estimate ± SE of bounding contrast, mag|Upper mag|Upper rate multiplier|Power vs .08514 at zero|
|---|---:|---:|---:|---:|
|.060|.01599 ± .02023|.08773|1.04123|.746|
|.100|.01189 ± .02366|.09581|1.04511|.521|
|.150|.04377 ± .04549|.20511|1.09906|.047|
|238 equal-weight CIDs|−.00058 ± .01541|.05406|1.02521|.976|

The last row uses the mean zHD per distinct CID flagged USED_IN_SH0ES_HF, .02343–.14898. It is a **proxy**, assigning each such object an ideal V measurement. It is neither a reconstruction of the SH0ES weights nor a direct V likelihood. The unit law itself gives 1.02525 for these redshifts with calibration at .005. Compare the fixed target only as a scale, without treating its own error or overlap as independent. Time-dependent gain, signed transfer, broad filters with color corrections, host correlations or source evolution can defeat the inference. All rows reuse the same photons.

**Reproduction note.** The first raw-file workflow found a byte mismatch. The local lossless numeric transfer using integer units of 1e−8 had mapped two negative zeros to positive zero. Direct inspection of the pinned source confirmed −0.00000000 at selected zero-based indices (453,736) and (736,453). Restoring those signs gives the raw float64 SHA-256 beginning 94e1b0d8. Only the covariance digest changed in the reduction. Every numerical product, query and score is unchanged. The exact comparison remains enabled.
