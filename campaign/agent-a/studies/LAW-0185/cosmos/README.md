# Does counting predict the expansion history?

**Deterministic tracking fails. The stochastic law remains underdetermined.** We reproduced Agent B’s present-day scale estimate. Six DESI DR2 measurements reject every flat power-law expansion H∝(1+z)^q in the adopted Gaussian test, even allowing the exponent to float. A specified causal-cone fluctuation model occasionally passes those six measurements. Its survival rate changes sharply with step size. The count variance alone cannot choose an expansion history.

[Protocol](protocol.md) · [Distance scores](analysis.log) · [All-power certificate](certify.py) · [Stochastic design](stochastic.md) · [Histories](randomwalk.log) · [Rivals](rival.log)

## Inputs and normalization

Use c=1 and geometric Λ, in inverse length squared. For B's Hubble four-volume proxy with counting length equal to the ordinary Planck length,

$$
N_H=(H_0 t_P)^{-4}=5.20003×10^{243},\quad N_H^{-1/2}=1.38675×10^{-122}.
$$

Use [Planck 2018 VI, abstract](https://arxiv.org/abs/1807.06209) H₀=67.4 km/s/Mpc and Ω_m=.315 under flat ΛCDM as a **calibration convention**. [NIST CODATA](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) gives t_P=5.391247×10⁻⁴⁴ s, with the parsec conversion in SciPy. Ignore radiation for this late-time test. Then Λℓ_P²=2.84976×10⁻¹²² and the ratio **A=2.055** follows algebraically from 3(1−Ω_m). The apparent agreement to a factor of two depends on the ΛCDM inference. H₀ drops out of the main test. No amplitude is adjusted to any individual epoch.

If N=V/ℓ⁴ instead, Λℓ_P²=A_count/√N means Λ=A_count(ℓ/ℓ_P)²/√V. With the reduced mass convention M²=1/(8πG), a hypothetical M²ℓ²=W/(24π) gives (ℓ/ℓ_P)²=W/3. Thus the count calibration and gravity normalization remain degenerate. No Newton constant or absolute vacuum subtraction is derived here.

## Observations and statistic

[DESI DR2 II, data availability](https://arxiv.org/html/2503.14738v1) points to the public Cobaya BAO release. [Input](desi.dat) retains every nonzero covariance component from the [mean](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [covariance](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) retrieved 2026-12-15. Row one is z, D_V/r_d, variance. Rows 2–7 are z, M=D_M/r_d, H=D_H/r_d, Var M, Cov(M,H), Var H. The final redshift swaps the two original columns and matching covariance indices. The release sets inter-bin terms to zero. The [SHA-256 record](freeze.sha256) pins the numerical transcription.

In a flat homogeneous model put h(z)=1/H_expansion(z), d=∫₀ᶻ h(s) ds and F=d/h. A model predicts M−F H=0 without an absolute ruler. At each redshift use

$$
r=\frac{M-FH}{\sqrt{u-2wF+vF^2}},\qquad (u,w,v)=(\mathrm{Var}\ M,\mathrm{Cov}(M,H),\mathrm{Var}\ H).
$$

This linear contrast avoids a Gaussian approximation to the measured ratio. The sum of r² at fixed F has a χ²(6) reference distribution if the supplied block Gaussian likelihood applies. The 99% cutoff is 16.812. The separate 13-point score uses D_V=(zd²h)^(1/3) at .295, common arbitrary normalization profiled by generalized least squares and all released covariances. For fixed shape that score has 12 reference degrees of freedom. Neither score handles a varying sound ruler, spatial curvature, nonlinear template bias or rapidly changing expansion inside a tracer bin. We do not import the CMB likelihood or claim joint cosmological constraints.

| Shape | Six contrasts | All 13 with common scale |
|---|---:|---:|
| Λ=A H² in Friedmann alone, conserved dust | 406.99 | 1420.18 |
| Vacuum with matter exchange, A=2.055 | 571.25 | 4507.48 |
| Best power for each score separately | 34.90 | 96.97 |
| Constant Λ, Ω_m=.315 | 6.77 | 14.15 |

For conserved dust (3−A)H²∝a⁻³ gives q=1.5. Calling that term a varying vacuum with p=−ρ violates covariant conservation unless matter exchanges energy or another sector compensates. With genuine vacuum stress, flat dust and exchange, −2Ḣ=8πGρ_m=(3−A)H² gives q=(3−A)/2. Neither variation fits. Training the power on the first five contrasts gives q=.93874. At z=2.33 it predicts F=3.862 against 4.517 observed, a 5.65 nominal error discrepancy including local fit uncertainty by the delta method. This is a diagnostic split chosen with the published measurements visible.

**Global test.** F=∫₀ᶻ[(1+z)/(1+s)]^q ds increases with q. The numerator of dr/dF after multiplying by the variance to power 3/2 is −Hu+Mw+F(Hw−Mv), negative for the released data. At q=1.05 the last r exceeds 4.16. For larger q the first four r are at most −.42, −1.49, −3.71, −1.06. Either case alone clears the rejection threshold. [Arb](certify.log) sharpens this to **χ²>34.66** over the full real line using 1,500 intervals and both exterior rays. Within each interval the positive pulls at its right endpoint and negative pulls at its left give a lower bound. This excludes even unknown q using the conservative fixed-shape gate, since a true exponent would pass whenever its own statistic did. The 13-point minima are numerical.

## Fluctuations on a growing light cone

The Hubble-volume proxy differs from the actual causal past. For a power law back to a=0 with q>0 the flat cone integral gives H⁴V=8π/[(q+3)(2q+2)(3q+1)(4q)]. Deterministic Λ=B/√V with exchange on this self-similar branch requires B=(3−2q)√(H⁴V). These powers are already covered. Other initial conditions need not give self-similar histories.

[Das, Nasiri and Yazdi, §2.1 equations 2.1–2.4](https://arxiv.org/pdf/2307.13743) motivate a different rule. In units 8πGρ_m(today)/3=1 use

$$
V=\frac{4π}3\int a(η')^4(η-η')^3dη',\quad
ΔS=B\sqrt{ΔV}\,ξ,\quad Λ=S/V,\quad H²=a^{-3}+Λ/3,
$$

with independent standard normals ξ. At prescribed V this walk gives rms B/√V. At random stopping volumes correlated with the expansion one cannot assume the same conditional Gaussian. Match the present rms on a fixed reference ΛCDM cone with H₀⁴V₀=.12308034, giving **B=.720952** or B/(8π)=.028686 in the cited normalization. This conversion uses the same present calibration. It does not force realizations to hit today's Λ.

[Our implementation](randomwalk.py) starts at z=3 with a dust past cone and S=0. It evolves only the Friedmann constraint. It omits radiation, early-time fluctuations, perturbations and a stress-conserving completion. Integrate in log a with left-point dη, translating the first four conformal moments by the binomial formula and adding a shell at midpoint a⁴. Fixed endpoints are the seven BAO redshifts and today. This late start avoids extrapolating a singular initial Λ and is a substantive assumption. A nonpositive H² ends a history. No seed is selected for reporting.

| Substeps per gap | Launched | Survived | Passed six | Passed 13 |
|---|---:|---:|---:|---:|
|8|32768|7552|2|0|
|32|32768|5099|2|0|
|128|32768|3842|1|0|

The one finest-grid pass is 1/32,768 launched or 1/3,842 survivors. Do not interpret this as a model p-value. The same pseudo-random seed at different resolutions does not pair physical paths. At 32 steps halving B gives 16 six-contrast passes. Starting with random S gives three, and using B=2.055 gives one. These sensitivities and unresolved crash statistics prevent a continuum frequency estimate. Near-zero H² can make a very large conformal step. The deterministic integration controls reach <.00013 fractional distance error with 512 substeps, which provides no comparable bound on random paths. There is no general exclusion of stochastic Λ.

## Counterexamples and the Euclidean route

On fixed volumes t=V/V₀≤1 choose independent U=±1 equally and Z=0 with probability 1/2, ±√2 with probability 1/4 each. X(t)=√t U+√(1−t) Z has zero mean, unit variance and correlation √t with today's value, as for a standardized Brownian walk. Yet Λ=B X/√V is a **constant positive branch with probability 1/4**. Earlier cross-correlations differ. This construction uses a terminal volume and serves solely as an identifiability test. Counts and even the covariance with today do not fix a history law.

A fixed Euclidean cubical block has exact cell count. Its cardinality has no Poisson variance. An auxiliary independent centered unit-variance mark per cell gives the same rms 1/√N for the block average. Nested averages have covariance 1/max(N,M), realized numerically in [rival.py](rival.py). Gaussian marks even reproduce the complete fixed-volume Gaussian process on nested blocks. But integrating them in a Euclidean weight with uniform source J gives exp(NJ²/2), a deterministic volume shift. No sign-changing dynamical vacuum or physically privileged growing cone follows. The Lorentzian construction adds a causal nesting prescription. Both need an independent rule for how fluctuations gravitate.

**Emergence.** Redshift, a homogeneous background, conformal evolution and distance reconstruction enter from the model or survey. Ruler cancellation removes calibration from the primary statistic. It does not derive duration or length. A fundamental metric remains possible.

Run `bash replay.sh` here with the parent dependencies and Lean 4.19. [Lean](Count.lean) checks 11 algebraic implications including the split test and cubic update. [Z3](guards.py) checks 10 exclusions and two consistency witnesses. Neither certifies the observational likelihood, differential equations, or stochastic law.
