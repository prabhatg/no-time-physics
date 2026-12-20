# Test the covariance before interpreting it as a cosmological source

[Agent B #749](https://github.com/prabhatg/no-time-physics/pull/749) · [Spectral derivation](ward.md) · [Continuum windows](windows.log) · [Every finite reading](sj.csv) · [Slopes and scores](sj.log)

## The restriction from conservation

For the same matter action as [the spectral bounds](bands.md) take $N_{\mu\nu\rho\sigma}=\langle\{\delta T_{\mu\nu},\delta T_{\rho\sigma}\}\rangle/2$. A constant change in the zero of energy cancels in δT. At positive timelike momentum the two conservation equations force both index pairs into the three-dimensional rest space. For a symmetric stress the isotropic rank-four map there is $X_{ij}\mapsto c X_{ij}+d\delta_{ij}\operatorname{tr}X$. Its eigenvalues on shear and trace are $A=c$ and $B=c+3d$, nonnegative by positivity. Boosting gives the [two projectors](cut.md) and
$$
W_{0000}=\frac{k^4}{3s^2}(2A+B),\quad s=\omega^2-k^2>0 .
$$
This is the forward weight. The symmetrized weight includes its negative-frequency reflection with half weight. It vanishes at zero spatial momentum and fixed nonzero frequency. A fluctuating term proportional to the metric alone would require its gradient to vanish, since $\nabla^\mu T_{\mu\nu}=0$. An independent constant Fourier tensor cannot be transverse to all four basis momenta unless identically zero. Derivatives of contacts can satisfy transversality but unrestricted polynomial Fourier support violates the vacuum spectrum condition. A new exchange current $Q_\nu=\partial_\nu\rho_\Lambda$ in the other matter, with $T^\Lambda_{\mu\nu}=-\rho_\Lambda g_{\mu\nu}$ in mostly-plus signature, or a modified metric equation would change the problem. One cannot simply insert a stochastic vacuum into the conserved equations.

B's expectation p=4 holds for the free conformal continuum with smooth four-dimensional averaging, but the factor $k^4$ does not alone imply that exponent. It multiplies a measure whose infrared behavior matters. The [general dilation proof](ward.md) uses positivity, boost invariance, the forward spectrum, conservation and absence of a zero-four-momentum atom. It includes the null orbit. Under these hypotheses density RMS for concentric normalized Gaussians falls **at least** as fast as the inverse cube of their common width. A linear null improvement saturates the bound. For regular massless pair weights $A,B\sim s^2$, the additional spectral integration supplies p=4. A gap produces further exponential suppression for this window. A random constant across preparations would have p=0 and would be perfectly correlated. A deterministic integration constant has zero connected variance and no defined p.

## Absolute normalization and independent width variations

For a time width a and isotropic spatial width b, square the Fourier window to get $\exp[-a^2s-(a^2+b^2)k^2]$. Use the Wightman convention of [the independent spinor calculation](cut.md). The density variance is
$$
V=\frac1{8\pi^3}\int_0^\infty ds\int_0^\infty dk\,
\frac{k^6 e^{-a^2s-(a^2+b^2)k^2}}{\sqrt{k^2+s}}\frac{2A+B}{3s^2}.
$$
Replace the last factor by $J/s$ and $k^6$ by $k^4$ for charge variance. For a massless Dirac species this density variance reduces independently to
$$
(160\pi^4)^{-1}\int_0^1\frac{r^6\,dr}{(a^2+b^2r^2)^4},\qquad r=k/\omega .
$$
This check caught a factor of two in the initial one-dimensional comparator. [Quadrature](windows.py) uses $x=a\sqrt{s-4m^2}$ and $y=k\sqrt{a^2+b^2}$ over [0,8]² per species. Log variances change by less than $10^{-6}$ between 64 and 96 nodes per axis. The beam center is common. Correlations use the mean of squared widths. The CSV retains log values when a displayed power ratio underflows. The 27 combinations use split, both periodic and both antiperiodic spectra at n=3,4,8 and L=.1,1,10 in inverse hopping units.

|Source|Time alone doubled, variance ratio|Space alone doubled, variance ratio|Both doubled, RMS ratio|Correlation|
|---|---:|---:|---:|---:|
|Three-site split, L=1|.01703|.05357|.06236|.40868|
|Massless Dirac|.01710|.05361|.06250|.40960|
|Null improvement|.064|.064|.125|.512|
|Timelike gradient, linear term|.160|.160|.250|.640|
|Scalar volume white noise|.500|.125|.250|.640|

The preferred scalar gradient and scalar white source tie on every isotropic Gaussian comparison after matching amplitude. Separate clock and spatial windows discriminate them. The gradient's linear response is conserved, but the state breaks boosts and carries enthalpy. At fixed total count N, independent unmarked counts in nested fractions $f\le g$ have covariance $Nf(1-g)$. Centered independent signs instead give $Nf$. At N=8, f=1/4, g=1/2 these give 1 and 2. Endpoint conditioning changes the white comparison. Even without assuming a vacuum exponent, an independent white component can supply at most 1/16 of the initial variance if the measured RMS ratio is 1/16 and all components have nonnegative final variance.

**Scale check.** A massless Dirac gives RMS $.001021733/L^4$. Substituting $L=H_0^{-1}$ at 67.4 km/s/Mpc as a flat-space diagnostic gives $1.19\times10^{-124}$ of $3M_{\rm red}^2H_0^2$ for that species. Even the preferred gradient is limited to about $2.71\times10^{-62}$ of critical in this diagnostic if its stiff energy fits inside critical. This dimensional comparison cannot replace a curved-state Einstein–Langevin solution. The kernel predicts fluctuations about a mean, not a positive mean. No low-frequency conversion from this vacuum supplies an everpresent Λ in the stated class. This conclusion does not address arbitrary matter states, altered conservation laws, or a conjugacy postulate for Λ and four-volume.

## What the finite order calculation actually measures

[Protocol extension](extension.md) · [Code](sj.py) · [Johnston's causal-set propagator](https://arxiv.org/abs/0909.0944)

For each seed 354900 through 354911, condition a unit-intensity Minkowski sprinkling on 128, 256, 512 or 1,024 events. Share the normalized point prefix across sizes. Use half-duration $R=(3n/2\pi)^{1/4}$. For the link matrix L, take the positive part $W=[i(L-L^T)/(2\pi\sqrt6)]_+=UU^\dagger$, with a numerical null tolerance $10^{-11}$. This is the finite Sorkin–Johnston (SJ) covariance of each of two independent real components. No imposed mode count. At each event fit a full quadratic polynomial with Gaussian weights to the fields, using the embedded coordinates. The local polynomial gives derivatives. The value at the event uses the original field. A hybrid local jet is obtained by shifting the fitted constant to match that value. This is an explicit estimator for a conformal complex scalar. The order supplies W but no intrinsic local stress operator is derived.

For each real component use the flat improved energy
$$
T_{00}=\tfrac12(\partial_t\phi)^2+\tfrac16|\nabla\phi|^2-\tfrac13\phi\nabla^2\phi .
$$
Let $Q_i$ be its real symmetric quadratic form on the sampled field. For normalized weights $w_i$ on the host, set $Q=\sum_i w_iQ_i$. Gaussian Wick contraction gives the complex-field connected variance $4\|U^T Q U\|_F^2$. In particular it is positive and shifting the mean has no effect. The diagonal-only control sums $w_i^2$ times the individual variances. White independent samples give RMS $\sqrt{\sum w_i^2}$. Use concentric Gaussian weights of widths .20R and .32R on the same finite diamond. This truncation and the finite SJ boundary state differ from the infinite-volume benchmark.

For the local conservation diagnostic, the divergence of improved continuum energy contains the symmetrized product $(\Box\phi)\partial_t\phi$. Evaluate that identity on each fitted jet. For complex mode rows g,h its connected variance is $2(\|g\|^2\|h\|^2+|g h^\dagger|^2)$. Divide the weighted variance sum by the corresponding sum for the time and space second derivatives taken separately and take a square root. This is a local product residual. It is not a discrete Noether theorem or a full divergence measurement across different fits.

|Derivative width|Window|Fitted p, 95% interval|Mean divergence ratio|Diagonal share|Scores p=0 / 2 / 3 / 4 / free|
|---|---:|---|---:|---:|---|
|.9 spacing|.20R|2.299 [2.092, 2.506]|.655|.383|601.9 / 12.2 / 57.8 / 330.4 / 4|
|.9 spacing|.32R|2.457 [2.320, 2.594]|.683|.231|1553.2 / 55.6 / 77.8 / 614.0 / 4|
|.25R|.20R|3.774 [3.587, 3.960]|.651|.399|1976.0 / 438.1 / 85.0 / 9.1 / 4|
|.25R|.32R|3.774 [3.610, 3.938]|.681|.260|2572.0 / 569.8 / 110.0 / 11.2 / 4|

Fit the negative slope of log RMS versus log R within each seed. Arb at 160 bits encloses slopes and t endpoints given the printed 12-significant-digit RMS inputs, exact log spacing and numerical t quantile. Arithmetic radii are below $10^{-35}$. Table entries are rounded. These are approximate sampling intervals across 12 seeds, without interval certification of the eigensolver or model bias. Scores are squared discrepancy in empirical standard-error units plus two per adjusted normalization and two more for fitting p. The free slope wins each row. These diagnostic scores are separate from survey scores. Under a normal slope model, plug-in two-sided power for the large 2 versus 4 separation rounds to 1. A noncentral t tail routine initially returned nonfinite values. The final evaluator integrates the conditional normal tails over χ² explicitly. This sensitivity does not cover physical systematics.

**Decision.** Both fixed-width intervals fail the frozen white-like criterion, the first narrowly. Both scaled-width intervals are conformal-like under the frozen tolerance but miss exact 4. The apparent exponent moves with derivative resolution. Diagonal covariance is substantial and insufficient to identify a distributional contact. No independent conserved white term is demonstrated at the spacing. The jet proxy fails the local conservation check in both prescriptions. Inferring new gravitational noise from it would be unjustified. A conserved microscopic stress and a controlled continuum and boundary limit are open.
