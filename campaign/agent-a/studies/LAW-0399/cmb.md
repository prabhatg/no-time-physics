# What the CMB can say about the Higgs hypothesis

**The data do not require the Higgs to be the inflaton.** Fixing the curvature coupling at +1/6 in 0174 conventions excludes conventional tree-level metric Higgs inflation at that scale. It does not exclude the same observable plateau from another field. With the same independent inflationary sector the actual fixed/free evidence ratio is **1 exactly**. The other odds below are conditional comparisons between explicit mechanisms. A curvature coupling alone does not specify a CMB spectrum.

[Protocol](protocol.md) · [Numerics](cmb.py) · [All evidence and sensitivity rows](cmb.log) · [BK18 likelihood table](bk18.txt)

## Published inputs

|Scalar summary|n_s|ln(10¹⁰ A_s)|
|---|---:|---:|
|Planck 2018 TT,TE,EE+lowE+lensing|.9649 ± .0042|3.044 ± .014|
|ACT DR6 with large-angle EE|.9666 ± .0077|3.053 ± .013|
|P-ACT, primary|.9709 ± .0038|3.056 ± .013|
|P-ACT-LB with CMB lensing and DESI DR1|.9743 ± .0034|3.060 ± .0115|
|P-ACT-LB2 with lensing and DESI DR2|.9752 ± .0030|3.062 ± .011|

Sources are [Planck VI, Table 2](https://arxiv.org/abs/1807.06209) and [ACT DR6, Table 5](https://arxiv.org/pdf/2503.14452#page=31). P-ACT uses large-scale Planck and ACT. The last two amplitude uncertainties symmetrize the printed asymmetric errors by averaging them. Each row is a separate alternative because the datasets overlap. The higher central tilt with BAO is relevant to **both** plateaux.

[BICEP/Keck XIII](https://arxiv.org/abs/2110.00483) reports $r_{0.05}<.036$ at 95%. We use all 100 tabulated values of the [NASA LAMBDA release](https://lambda.gsfc.nasa.gov/data/suborbital/BICEPK_2021/BK18_r_likelihood_20210607.txt) for the black curve in Figure 4, interpolating linearly in r. Its maximum grid point is .01427. A trapezoidal integral over this finite grid with a flat nonnegative prior gives .03668 for the 95th percentile. The paper's reported bound remains the reference. [ACT extended models](https://arxiv.org/abs/2503.14454) give .038 with P-ACT-LB-BK18. Do not multiply this extra combined limit into the data. A half-normal likelihood with 95th percentile .036 is a sensitivity check only.

These are compressed likelihoods. Use the published base-ΛCDM scalar posterior means and widths as Gaussian likelihood proxies in tilt and log amplitude. Multiply by the BK curve at pivot .05 Mpc⁻¹. This neglects tilt–tensor covariance, shared sky and foreground dependence and the refit of background parameters. The amplitude–tilt correlation is varied to ±.5. No full joint CMB chain or Boltzmann likelihood is claimed.

## Mechanisms

Set M=1 in the gravitational action $(1-\xi_g h^2)\mathcal R/2$. The coefficient commonly positive in [metric Higgs inflation](https://arxiv.org/abs/0710.3755) is $\alpha=-\xi_g$. Use canonical Jordan kinetic term and $\lambda h^4/4$. For $\xi_g=1/6$ the healthy Einstein region requires $h^2<6$. The Einstein-frame first potential slow-roll parameter is $8/h^2>4/3$. This branch has no potential slow-roll plateau. Higher operators, running, extra fields, Palatini gravity and critical-point variants are outside this exclusion.

For the conventional large positive α branch, write $x=\alpha h^2$, $y=1/\alpha$, $B=y+(6+y)x$. The field metric is $(1+(1+6\alpha)x)/(1+x)^2$ and the Einstein potential is $\lambda[x/(1+x)]^2/(4\alpha^2)$. First-order potential slow roll gives

$$
\epsilon=\frac{8}{xB},\quad N=\frac{(6+y)(x-x_e)-6\ln[(1+x)/(1+x_e)]}{8},\quad x_e B_e=8 ,
$$

$$
 n_s=1-2\epsilon-\frac{8(1+x)[y+2(6+y)x]}{x B^2},\quad
 r=16\epsilon,\quad A_s=\frac{\lambda}{96\pi^2\alpha^2\epsilon}\left(\frac{x}{1+x}\right)^2 .
$$

The independent inflaton is a canonical plateau $V_0(1-e^{-\sqrt{2/3}\chi})^2$ with free amplitude. It has the y=0 shape. We condition on adequate reheating to give the stated N range. No particle-physics matching or stability analysis is hidden in the fitted high-scale λ. A constant effective λ=.01 is a benchmark, with .1 tested separately.

|N|Independent tilt|r|BK relative likelihood|Higgs α matching P-ACT amplitude at λ=.01|
|---:|---:|---:|---:|---:|
|50|.96157|.00419|.708|4,294|
|55|.96498|.00350|.670|4,707|
|60|.96783|.00296|.639|5,119|

Both shapes differ by less than 2×10⁻⁷ in these observables in this approximation, much less than theoretical slow-roll uncertainties. At 55 e-folds the tilt is 1.56σ low for P-ACT, 3.41σ low for LB2 and within .02σ of Planck. At 60 it is .81σ and 2.46σ low for P-ACT and LB2. The LB2 nominal two-sigma tilt check fails throughout [50,60]. These are conditional pulls, without a trials correction or a global rejection claim.

## Parameter penalty and interpretation

Average the peak-normalized Gaussian factors and BK curve under the following normalized measures. Write P for the independent plateau, H for metric Higgs. N is uniform on [50,60] in either. P has uniform log amplitude on [2,4] in the displayed variable. Under the free reading choose each sign with probability 1/2 and log-uniform $|\xi_g|$ from .01 to 10⁶. H requires ξ_g negative and magnitude at least 100 in this test. Prior probability of that event is 1/4. Distinguish the likelihood conditioned on eligibility from the joint probability of viability and data. A failed generation is assigned zero likelihood for this universe. The fixed positive coupling has zero eligibility for H. If H is required on **both** sides, fixed/free is zero by model definition, independent of measured tilt. It is inappropriate to interpret that as evidence for free ξ from observed CMB shape.

|P-ACT and BK18|Log evidence up to common constant|Ratio P to comparator|
|---|---:|---:|
|P and fixed conformal Higgs spectator|−5.64620|1|
|P and free Higgs spectator|−5.64620|1|
|H conditional on eligible couplings|−7.86651|9.2101|
|H including prior failure mass|−9.25280|36.8405|
|Free alternative equally mixing P and eligible H|use (Z_P+Z_H,eligible)/2|1.8041|
|Free alternative equally mixing P and joint H|use (Z_P+Z_H,joint)/2|1.9471|

The mixture comparison allocates fixed P on the strict side and a choice of mechanisms on the free side. The weight of this choice is supplied. If both descriptions allow P and neither forces H, the clean comparison is the first two rows. No full-rank penalty applies to an invisible spectator. In the H branch the conditional posterior α is about 4,849 ± 202 at λ=.01 or 15,334 ± 639 at .1, conditional on N and this simplified likelihood.

The 9.21 is almost entirely a prior width. The H log amplitude has density about $1/[2\ln(10^6/100)]$ near the measured value while P has density 1/2. Matching these induced amplitude priors would essentially eliminate the preference. Changing the magnitude prior to [1,10⁵] gives 6.91 and 23.03 instead of 9.21 and 36.84. Switching to the tensor-limit approximation, allowing N through 70, and varying the assumed scalar correlation alter log scores but hardly affect these ratios. Extending N through 70 increases LB2 ln Z_P from −9.375 to −6.693. These comparisons cannot identify a field from its spectral shape or award an emergence bonus.

The code integrates the P amplitude analytically, splits the H log-coupling integral around the amplitude peak while retaining both tails, and compares 96- and 160-point quadrature. All checks are numerical. Calibration, theoretical truncation and prior differences dominate the numerical error.
