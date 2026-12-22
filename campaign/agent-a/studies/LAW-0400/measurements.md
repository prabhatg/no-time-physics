# Differential free fall from three published summaries

[Decision sheet](forecast.md) · [Independent interpretation check](independent.md) · [Code](fall.py) · [Numbers](fall.log)

**No positive detection. No finite model-independent bound on a species difference of curvature couplings.** These are recalculations from known results. We have not refitted satellite time series, balance harmonics or the ephemeris.

A minimal physical departure adds a composition response $q_i=\partial\log m_i/\partial u$ to a dimensionless scalar profile u after removing running units. Varying $-\int m_i(u)c^2d\tau$ in a static weak field at low speed gives $\mathbf a_i=-\nabla\Phi-c^2q_i\nabla u$. For an instrument channel normalized to its Newtonian acceleration let F be its signed scalar gradient divided by that acceleration with factor $-c^2$. For a common source and two bodies

$$
\eta_{AB}=\frac{2(a_A-a_B)}{a_A+a_B}
=\frac{(q_A-q_B)F}{1+(q_A+q_B)F/2}.
$$

Use the nonrelativistic model only within its sensitivity regime. A stellar or terrestrial profile needs a source solution, range and possible screening. The lunar parameter is the paper's signed Earth–Moon solar free-fall contrast including gravitational self-energy. It is **not** the Nordtvedt parameter. The torsion result already contains its terrestrial projection. No rescaling by surface gravity and no assumption of a single shared material coefficient.

## Data and likelihood

All figures in this table use $10^{-15}$ units. Last column gives the true absolute differential signal needed for 90% power at 5% two-sided size for one measurement.

|Native contrast and source|Estimate ± effective σ|Marginal 95%|Simultaneous 95%|90% power|
|---|---:|---:|---:|---:|
|[MICROSCOPE](https://arxiv.org/abs/2209.15487) Ti/Pt alloys, Earth|−1.50 ± 2.746|[−6.88,3.88]|[−8.07,5.07]|8.90|
|[Eöt-Wash table 3](https://arxiv.org/pdf/1207.2442#page=11) Be/Ti, Earth|30 ± 180|[−322.79,382.79]|[−400.92,460.92]|583.47|
|[Viswanathan et al. INPOP17a eq. 5 and table 6](https://arxiv.org/pdf/1710.09167#page=12) Earth/Moon, Sun|−38 ± 23.67|[−84.39,8.39]|[−94.66,18.66]|76.72|

MICROSCOPE uses $\sqrt{2.3^2+1.5^2}$, treating the systematic as independent Gaussian. Eöt-Wash already adds errors in quadrature. **Correction during audit** — our first pass used the entire corrected lunar ±71 as one σ. Table 6, column 3 explicitly labels the uncertainty 3σ, separately from outlier filtering. Use 71/3 as primary and carry the wider case below. The [physical audit](independent.md) gives the originally quoted widths. The summary posterior shapes and independence are approximations. No second reduction of any instrument is added.

With independent $y_i\sim N(\eta_i,s_i^2)$, the zero-vector statistic is 2.904 on 3 degrees of freedom, p=.4066. Simultaneous intervals use $\Phi^{-1}(1-.05/6)$. Neither trigger fired. Power at true displacement D is $\Phi(-z-D/s)+\Phi(D/s-z)$ with $z=\Phi^{-1}(.975)$. At $10^{-15}$ and ten times that the powers are .0653/.9537, .0500/.0504 and .0502/.0707 respectively. Even a forecast near unity for a large violation offers no leverage on a constant background.

Against independent normalized $N(0,\tau^2)$ alternatives, the zero/free factor for one row is $\sqrt{1+r}\exp[-(y/s)^2r/(2+2r)]$ with $r=(\tau/s)^2$. Multiply only for these independent alternatives. This is already a parameter penalty.

|Prior rms τ|Ti/Pt|Be/Ti|LLR|Joint|Joint using wider lunar error|
|---|---:|---:|---:|---:|---:|
|10⁻¹⁵|1.046|1.000|.999|1.044|1.046|
|10⁻¹³ primary|31.39|1.140|1.281|45.84|56.20|
|10⁻¹²|313.70|5.569|11.654|20,361|21,393|

The broad primary alternative loses mainly through unused prior volume, especially for Ti/Pt. The wider lunar convention gives p=.894. **Same-physics frame odds remain 1** under matched priors. A pure change of variables supplies no independent shift.

**Material control.** Use [0098's counterfactual](../LAW-0098/transfer-results.md) only as a direction with mean $(A,cA)$ in the first two rows. For $c=.007601/.002984$, weighted projection gives $A=(-1.480\pm2.744)10^{-15}$ and zero/free 31.53 at primary width. Taking extreme cross-combinations of the published sensitivity ranges gives c from 1.60 to 4.08 and factors 31.47–31.64. These endpoints are a stress test, without probabilistic weights. The original absolute pair would give $\chi^2\simeq1.18\times10^{24}$ if unscreened, a decisive scale mismatch. The measurements add little shape discrimination near zero. To see why a composition factor is necessary, a neutral mass with binding fraction u, gross response k and binding response k+j has net sensitivity $k-uj/(1-u)$. Different fractions reveal j even at zero charge. [Z3](checks.py) checks this toy model. No new nuclear calculation is implied.

## Transfer to ξ

Only under a supplied $\Delta q=C\Delta\xi$ and known effective $F_{\rm eff}=F/(1+\bar q F)$ does the individual 95% interval imply $|\Delta\xi|\le (|y|+1.96s)/|CF_{\rm eff}|$. These are conservative absolute endpoints. For LLR one must additionally assign the whole shift to that channel and exclude cancelling self-energy terms.

|Assumed absolute transfer|Ti/Pt|Be/Ti|Earth/Moon|
|---|---:|---:|---:|
|1|6.88×10⁻¹⁵|3.83×10⁻¹³|8.44×10⁻¹⁴|
|10⁻⁶|6.88×10⁻⁹|3.83×10⁻⁷|8.44×10⁻⁸|
|v²/M² as an artificial proxy|6.74×10¹⁷|3.75×10¹⁹|8.27×10¹⁸|
|Uncalibrated, possibly zero|Unbounded|Unbounded|Unbounded|

Scaling all responses inversely to the source amplitude preserves all accelerations. A constant profile hides even arbitrary non-universality. Minimal SM Higgs notation has one doublet coupling, with no independent Ti or Pt ξ. Using 246 GeV, reduced Planck mass $2.435\times10^{18}$ GeV and ξ=1/6 gives $1.70\times10^{-33}$ for a fractional Einstein coefficient change. It supplies no exterior gradient. Even the artificial transfer misses experimental sensitivity by about eighteen orders. A 125 GeV exchange has range about $1.58\times10^{-18}$ m. Today's macroscopic clocks and rulers cannot reach this Higgs effect. The optical lattice checks a principle of measurement only.
