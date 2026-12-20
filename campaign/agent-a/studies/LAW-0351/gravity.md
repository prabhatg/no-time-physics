# A common scalar response from the lab to the sky

[Theory tests and fits](gravity.log) · [Evaluator](gravity.py) · [Source and ion](matter.md) · [Ranging and count sensitivity](transfer.log)

## Assumptions and the prediction

Use $(-+++)$, $c=\hbar=1$, constant reduced Einstein Planck mass set to one. Take
$$
S=\int\sqrt{-g_E}\,[R_E/2-(\nabla\phi)^2/2-V_0 A^2]+S_m[A^2g_E,\Psi],
\quad A=e^{\beta\phi},\quad \epsilon=2\beta^2<1.
$$
All clocks, binding and apparatus use the same Jordan metric $g_J=A^2g_E$. Fix $a_J=A=1$ today. Retain the previous independent recording law. This is an unscreened Brans–Dicke test with $2\omega+3=1/\epsilon$ for nonzero coupling. The dust solution has [prior art](https://arxiv.org/abs/1908.04735). No claim of a new gravity theory.

In flat FLRW write $Y=\dot\phi+2\beta H_E$. Combining Friedmann, Raychaudhuri and the sourced scalar equation gives
$$
\dot Y+3H_EY=2\beta(p_E+V)-V_{,\phi}.
$$
Hence in dust $a_E^3Y$ is constant. Select the zero mode as initial data. With $s=\epsilon/(1-\epsilon)$,
$$
A=a_J^{-s},\quad AH_J=(1-\epsilon)H_E,\quad
H_J^2=\frac{(1-\epsilon)^2}{3-\epsilon}(A^2\rho_J+V_0).
$$
Thus $E^2=H_J^2/H_0^2=1-B+B a_J^{-n}$ with $n=3+2s$ and $B=\rho_{J0}/(\rho_{J0}+V_0)$. Pressure drives the mode. An added Jordan vacuum term $\lambda A^4$ leaves a defect $-2\beta\lambda A^4$. Radiation, quantum vacuum stability, generic initial conditions and nonlinear sources are open.

Massless scalar exchange between slow particles adds $2\beta^2$ times the Einstein force. Photons follow the same null cones. Hence locally $G_N=G_*A^2(1+\epsilon)$, $\gamma=(1-\epsilon)/(1+\epsilon)$ and lensing relative to dynamics is $1/(1+\epsilon)$. In the wave zone tensor amplitude redshifts as $1/(a_J M_*)$ after removing radial dilution because its kinetic prefactor is $a_J^2 M_*^2$ with $M_*\propto1/A$. This uses short wavelengths, common EM and tensor speed, and independent source calibration. Modified generation or screening can spoil a standard-siren distance fit.

**Joint null test.** For $a=a_J$ and propagation ratio $R=d_L^{GW}/d_L^{EM}$,
$$
\frac{1-\gamma}{2\gamma}
= -\frac{\dot G_N}{2H_J G_N}
= \frac{\log R}{\log(1+z)}
=\frac{n-3}{2}=s,\qquad R=a^{-s}.
$$
The drift uses physical Jordan time. The log ratio is for $z>0$. At $\epsilon=10^{-6}$ predict $\gamma-1=-1.999998\,10^{-6}$, $\dot G_N/G_N=-1.379\,10^{-16}$/yr and $R(1)-1=6.9315\,10^{-7}$ at redshift one. GR sets all three deviations to zero.

**A separate, stronger postulate.** Constant $\ell/\sqrt{G_N}$ implies $\rho G_N^2=$ constant, for $\rho=\ell^{-4}$ the point intensity. Therefore equal Jordan four-volumes at redshift z and today must have mean count ratio $R^{-4}$. A constant intensity in Einstein volume gives precisely this law. A constant Jordan intensity gives unity. Neither fixes the normalization. In the vacuum limit $H_J$ is constant and the same test compares matched local diamonds. In dust restrict to short cells or integrate the intensity over each cell. Equal conformal coordinate domains alone have unequal Jordan volumes. In conformal coordinates a passive flat sampler with intensity $\rho_J a_J^4$ and rescaled standards preserves the entire order and count distribution. At the Cassini endpoint the relative change at z=1 is −33.38 ppm. Conditioning on the total gives a binomial split with $p=R^{-4}/(1+R^{-4})$. A normal approximation gives $3.77\,10^{10}$ combined events for two-sided 5% size and 90% power. That ignores volume uncertainty, correlations, selection and every systematic. No known event counter is demonstrated. This is an exploratory sensitivity calculation, independent of the failed [area normalization](scale.md).

## Distinguish a dynamical mass field from a choice of units

With $w=\log A$ and a Jordan affine null tangent, $R^E_{kk}=R^J_{kk}+2w''+2w'^2$. For positive field-space metric, Einstein dynamics with all other sources satisfying the null energy condition and $2|\nabla_\phi w|^2\le\epsilon_{\max}<1$, Cauchy gives $2w'^2\le\epsilon_{\max}R^E_{kk}$. Thus
$$
w''\ge(1/\epsilon_{\max}-1)w'^2-R^J_{kk}/2 .
$$
If the Einstein metric is flat, every null derivative vanishes, forcing a constant scale on a connected spacetime. A flat nondynamical background or a negative compensator escapes. On a Jordan null-vacuum segment $A^{-p}$ is concave for $p=1/\epsilon_{\max}-1>0$. Only a complete two-sided affine line forces a positive concave function to be constant. The de Sitter flat slicing is past incomplete and the tracker saturates the bound for $\epsilon=\epsilon_{\max}$ since $A^{-1/s}=a$ is affine on those rays. The Lean result checks the derivative criterion under its stated smoothness assumptions. No general exclusion of a metric rival follows.

## Growth and source comparison

Assume subhorizon cold dust, negligible scalar mass on the wavelength, quasistatic potentials and no extra clustering or anisotropic stress. With prime now $d/d\log a$, $v=B a^{-n}/E^2$, the growth equation is
$$
D''+(2-nv/2)D'-n(n-2)vD/2=0.
$$
Insert $4\pi G_N\rho_J/H_J^2$ to get the source, and multiply it by $(1+\gamma)/2$ for lensing. $D_-=E$ solves it and reduction of order yields $D_+\propto E\int_0^a dx/(x^3 E^3)$. The latter grows as $a^{n-2}$ in dust. Integration from $\log a=-14$ is a mathematical dust check with no radiation. Normalizing both solutions today, the independent ODE and integral agree to better than $10^{-6}$ at all 16 points.

A GR comparator with the same expansion and a smooth remainder needs present dust fractions $n(n-2)Ba^{3-n}/3$ from force and $n(n-1)Ba^{3-n}/6$ from lensing. At $B=.315,\epsilon=.01,a=.5$ these are .328090 and .324842. For any positive coupling even one source coefficient cannot match at two epochs with a constant dust fraction. The distinction becomes tiny in the allowed regime. Extra clustering and adjustable stresses defeat the exclusion. This predicts no dark abundance and fits no structure survey.

## Data and calibration

* [Cassini](https://doi.org/10.1038/nature01997) gives $\gamma-1=(2.1\pm2.3)10^{-5}$. Intersect the central 1.96σ interval with the model. This gives $\epsilon\le1.2040145\,10^{-5}$. This convention is a compatibility screen, with no truncation of a posterior or combined fit.
* [Lunar ranging](https://doi.org/10.3390/universe7020034) gives $(-5.0\pm9.6)10^{-15}$/yr. With supplied $H_0=67.4$ km/s/Mpc the analogous limit is $s\le1.728\,10^{-4}$. Assume local tracking, weak self-gravity and applicability of the fitted ephemeris parameter. Cassini is tighter here.
* Reuse [the previous compressed projection](../LAW-0350/data.md) of 1,590 Pantheon+ light curves and 13 [DESI DR2](https://arxiv.org/abs/2503.14738) BAO entries. [compress.py](compress.py) records source URLs, SHA-256 values, redshift cut, symmetrization and offset projection. The normal equations match the parent byte for byte. Use both full within-survey covariances and zero cross-covariance, independent SN offset and positive BAO scale. No sound horizon calculation, CMB constraint or absolute SN scale. The candle stress test takes $L\propto G_N^{-3/2}$, adding $7.5s\log_{10}(1+z)$ mag. A third fit profiles a free coefficient of the same template. Treat both as nuisance tests.

|Luminosity|B|GR χ²|χ² change at Cassini endpoint|
|---|---|---:|---:|
|Fixed|.315|1417.923|+.004410|
|Fixed|profiled|1416.139|+.001487|
|G proxy|.315|1417.923|+.006590|
|G proxy|profiled|1416.139|+.005156|
|Free slope|.315|1417.116|+.004850|
|Free slope|profiled|1413.267|+.000517|

The 21-point scans with local refinement over $\epsilon\in[0,.25]$ and the allowed subrange select zero in all six comparisons. Profile B in [.1,.5]. For fixed luminosity the best GR B is .304214. At .01 the profiled loss is 1.3591 and at .1 it is 26.606. The 64 to 128 grid changes in the logged Δχ² are below .01. A +2 parameter charge for one free coupling worsens the best comparison by two. This descriptive penalty is not a significance test at a boundary. A freely chosen expansion can copy the distances exactly and supplies a function. Passive order still ties the reference, with the prior stochastic grid loss 13.90 unchanged.
