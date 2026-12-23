# Can a local rotation set the rest mass?

## One rotation per reduced Compton area

The rotation per infinitesimal area has dimensions of inverse length squared. Test a strong extra identification in the [signed Einstein exterior](gravity.md). Put one invariant unit of rotation on a particle's reduced Compton area,

$$
\left(\frac{mc}{\hbar}\right)^2=\sqrt{\left|\frac{\mathrm{tr}(M^2)}{3}\right|},\qquad
mc^2=\hbar c\,(H^2+2w^2)^{1/4}.
$$

Here $H=\Lambda/3$, $w=GM_{\rm source}/(c^2r^3)$ and the second equality is for the spherical exterior. The gap uses a gauge-invariant quadratic trace. It is not a positive squared norm on complex curvature. For instance $N=vv^T$ with $v=(1,i,0)$ has $N^2=0$ and zero trace. $M=HI+tN$ has unchanged trace square for every $t$. A null tidal disturbance can be invisible to this mass prescription. A Hermitian norm would require a preferred internal frame.

In the illustrative isolated Earth exterior at $R=6,371,000$ m the predicted energy is **$9.7181\times10^{-19}$ eV**. The [CODATA 2022 electron energy](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) is $510998.95069\pm.00016$ eV. The uncalibrated reduced Compton length is $2.03\times10^{11}$ m, much larger than the scale on which the field varies. A localized particle interpretation already fails the scale test. Under a purely formal local identification, a Gaussian electron summary gives $\ln B=-5.10\times10^{18}$ against a flexible multiplier with log-uniform prior $[10^{-30},10^{30}]$. The prior integration costs 25.89 nats relative to the best fit. This extrapolation has no calibrated remote tail or microscopic localization theory. The useful diagnostic is the missing factor **$5.2582\times10^{23}$** in energy. For the rest of this test allow that single fitted multiplier. It cannot affect a logarithmic response.

## Change the orbit, not just the units

Adopt the most forgiving universal interpretation in which all local matter actions are $-\int m(r)c\,ds$ and rods and clocks rescale together. The metric seen by such point probes is $\tilde g=\Omega^2g$ with $\Omega=m(r)/m(R)$. Light follows the unchanged null cone. The calculation uses external curvature, no self-field of the probe, no screening and no nonmetric forces. A satellite or atom whose own interior curvature dominates needs a separate finite-body theory. That theory is absent.

Write $g$ in Kottler form with $f=1-2\mu/r-Hr^2$, $\mu=GM_{\rm source}/c^2$. The two relevant dimensionless gradients are

$$
q=\frac{d\ln\Omega}{d\ln r}=-\frac{3w^2}{H^2+2w^2},
\qquad y=\frac{rf'}{2f}.
$$

A static clock read in the common exterior coordinate time has rate proportional to $\Omega\sqrt f$. Just above the ideal Earth the predicted upward fractional gradient is $-2.3544\times10^{-7}$ per metre, while $\sqrt f$ alone gives $+1.0927\times10^{-16}$. In the lower-minus-upper convention [Zheng et al.](https://arxiv.org/abs/2207.07145) measured $(-12.4\pm0.7_{\rm stat}\pm2.5_{\rm sys})\times10^{-19}$ per cm. The ideal model predicts $+2.3544\times10^{-9}$ per cm. This scale comparison assumes atomic transitions track the gap. Local apparatus and crustal tidal gradients preclude treating this ideal exterior as a laboratory likelihood.

**A dimensionless veto.** Set $c=1$, $A=\Omega^2 f$, $B=\Omega^2/f$, $C=\Omega^2 r^2$. At a radial turning point in the equatorial plane let $\beta^2=C\dot\phi^2/(A\dot t^2)$, the squared local tangential speed. The geodesic equation gives

$$
\ddot r=\frac{A\dot t^2}{Br}[(1+q)\beta^2-q-y].
$$

Throughout a weak source-dominated vacuum with $w>H$ and $r>3\mu$ we have $q<-1$ and $y<1$. The bracket is $(1-y)-(1+q)(1-\beta^2)>0$ for every timelike speed. A circular orbit would need $\beta^2=(q+y)/(1+q)>1$, about 3 near Earth. More generally there is **no maximum of the coordinate radius** in that interval. Even if the physical circumference decreases with $r$, an orbit confined to a compact subinterval cannot oscillate without both kinds of turning point. The first integral with fixed energy and angular momentum excludes an asymptotic circular endpoint too.

|Radius divided by Earth radius|Gap relative to surface|Required squared speed in units of c²|
|---:|---:|---:|
|1|1|3.0000|
|2|.353553|3.0000|
|4|.125000|3.0000|
|7|.053995|3.0000|

[Gravity Probe B](https://ilrs.cddis.eosdis.nasa.gov/missions/satellite_missions/past_missions/gp-b_support.html) at about 642 km altitude and [Galileo](https://www.esa.int/articles/about-us/directorates/resilience-navigation-and-connectivity/navigation/galileo/what-is-galileo) near 23,222 km supply concrete counterexamples to this unscreened test-body prescription in a weak Earth exterior. [Code and parameters](mass.py) · [Output](mass.log). The contradiction is kinematic. No Gaussian precession score exists for the excluded branch.

## Exploratory extension · orbit and spin from the same gradient

Soften the postulate to $\Omega=(m_{\rm trial}(r)/m_{\rm trial}(R))^\alpha$. Then $q=\alpha q_{\rm trial}$. On the weak branch with $1+q>0$ a circular orbit requires $q+y>0$. At fixed exterior mass a positive exponent is limited to about $4.22\times10^{-10}$ at the GP-B altitude by existence alone. Fitting the source mass from orbital motion can hide this effect at **one** radius. Spin transport supplies another reading if gyroscopes follow $\tilde g$.

For a circular geodesic set $T=dt/d\phi=\sqrt{C'/A'}$. Parallel transport gives $S^{t\prime}=-TA'S^r/(2A)$, $S^{\phi\prime}=-C'S^r/(2C)$ and $S^{r\prime}=[-TA'S^t+C'S^\phi]/(2B)$ where primes on spin denote orbital angle and primes on metric functions denote radius. Eliminating the other components gives a radial spin oscillator with

$$
K^2=\frac{C'^2}{4BC}(1-\beta^2)
=(1+q)(1-3\mu/r),\qquad \Delta\chi=2\pi(1-K).
$$

This is a rotation per revolution, independent of an absolute clock. At $H=0$, eliminate the orbit-derived mass using $b=\beta^2$ to get $K^2=(1+q)^2(1-b)/[1+2b-2q(1-b)]$. Four direct transports at exaggerated compactness reproduce the cosine of the return angle within $10^{-10}$. The unit law is outside the timelike domain of this calculation.

At fixed measured local speed, for $|q|\ll b\ll1$, $1-K\simeq3b/2-2q$. The relative template slope in $\alpha$ is $-4q_{\rm trial}/(3b)$. Inserting the GR value of $b$ at GP-B and assuming the same projection and orbital calibration gives slope $3.16\times10^9$, Fisher information $1.30\times10^{24}$ and a nominal 95% interval $[-1.92,1.51]\times10^{-12}$ for $\alpha$. **This is a sensitivity estimate**, conditional on an independently measured local speed, circular spherical orbit, universal spin transport and unchanged data reduction. It is not a published bound or a replacement for a fit to raw ranging and attitude data. The fit cannot be extrapolated to $\alpha=1$.

The calculation supplies no particle hierarchy, rest energy in a general vacuum or mechanism that makes a stable mass insensitive to external curvature. The trace alone is constant in Einstein vacuum but leaves the absolute scale problem.
