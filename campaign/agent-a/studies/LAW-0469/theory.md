# Thermal stabilization versus activation

## One potential, three reservoirs

Set $c=\hbar=k_B=1$, $v=131.7/(2\sqrt{12})$ GeV, $\mu=0.93956542194/2.4$ GeV and $\rho=v/\mu=48.56$. The field amplitudes $f,s$ are in units of v and the radius in inverse $\mu$. Inherit the global complex rotation and one real neutral mode from [LAW-0467](../LAW-0467/thermal.md). The physical charge count is $\rho^2 q$. Assume rapid internal rotation equilibration. At fixed q the free energy in units $U=v^2/\mu$ is

$$
F_q=\frac{q^2}{2I}+\int d^3x\,\left[\frac{|\nabla f|^2+|\nabla s|^2}{2}+
\frac{m f^2}{2}-\frac{d f^4}{2}+\frac{f^6}{4}+
\frac{(l-f^2)s^2}{2}+\frac{s^4}{12}\right],\quad I=\int f^2d^3x.
$$

Average the cold polynomial over independent centered Gaussian fluctuations with variance x per real charged component and y for the neutral component in units of $v^2$. For instance the charged sixth moment gives $f^6+18xf^4+72x^2f^2+48x^3$. Drop field-independent terms. The three coefficients are

$$
m=1.5-8x-y+36x^2,\qquad d=1-9x,\qquad l=1+y-2x.
$$

The reference bath uses $x=y=T^2/(12v^2)$. The neutral-only bath takes $x=0$. A third estimate multiplies each massless variance by $6\sum_{j\ge1} z_j K_1(z_j)/(\pi^2j^2)$ with $z_j=j m_{\rm free}/T$ and cold masses $\sqrt{1.5}\mu,\mu$. We sum 400 terms. This free Bose correction shows sensitivity at $T\sim\mu$. It is not a self-consistent in-medium calculation. A deliberately frozen potential sets both variances to zero and retains noise. Running, chemical potentials, screening, mode depletion and overlap of bath and explicitly evolved modes are uncontrolled. View the Gaussian variance as an imposed contribution from unresolved degrees of freedom. Resolving the separation scale is essential before any cosmological use.

## A parameter-free ratio in the soft limit

On A let $\lambda=\Omega^2$ be the lowest eigenvalue of $-\nabla^2+l-f_A^2$ with unit eigenmode $\psi$. To fourth order in its amplitude a, elimination of the charged profile gives

$$
F_q-F_A=\frac{\lambda a^2}2-ba^4+\cdots,\quad
b=\tfrac12(f_A\psi^2,H_f^{-1}f_A\psi^2)-\int d^3x\,\psi^4/12 .
$$

Here $H_f$ includes $4\omega^2|f_A\rangle\langle f_A|/I$ and $\omega=q/I$. The relaxation term makes b positive at the cold points, as in [LAW-0468](../LAW-0468/escape.md). The saddle is at $a^2=\lambda/(4b)$. Approximate the cold b as constant and write $\lambda=\lambda_0+\alpha T^2/(12v^2)$, with $\alpha>0$. The coefficient follows from the cold profile. For the common bath, differentiating stationarity yields

$$
\alpha=-1-2(f_A\psi^2,H_f^{-1}(9f_A-18 f_A^3)).
$$

The direct neutral shift destabilizes A. The charged response more than compensates. [strip.py](strip.py) uses a quadratic fit in $T^2$ to the first four *linear mode* points for this derivative, with no saddle energies in the fit. At 12,375 it gives 7.91114. A frozen f would even give the wrong sign.

The thermal exponent $X=U\lambda^2/(16bT)$ is minimized at $T_*=2v\sqrt{\lambda_0/\alpha}$. For $z=T/T_*>0$,

$$
\frac{X(T)}{X_*}=\frac{(3+z^2)^2}{16z},\qquad
(3+z^2)^2-16z=(z-1)^2[(z+1)^2+8].
$$

Thus the minimum is unique and $\Omega_*/\Omega_0=2/\sqrt{3}$. The ratio concerns the undamped curvature frequency and the minimum of the exponent. A temperature-dependent prefactor, duration per temperature bin or damping can shift the maximum of the observed count distribution. A more general diagnostic is $4\,d\ln\Omega/d\ln T=1+d\ln b/d\ln T$ in the quartic approximation.

The same mode sets a cold Euclidean exponent $X_Q\simeq\rho^2\lambda_0^{3/2}/(3b)$, whence $X_*/X_Q\simeq\sqrt\alpha/(6\rho)$. The 12,375 soft predictions are 0.7383 GeV, 39.93 and 4,136 for $T_*,X_*,X_Q$. The nonlinear thermal results on the same mesh are 0.7412 GeV and 39.55. Both errors are below 1%, well inside the 15% goal. The cold field solution instead gives about 4,500. This discrepancy matters because a small error in X can cause a large change in probability. For a narrow peak the integral over log temperature is approximately the peak rate divided by H times $\sqrt{4\pi/(3X_*)}$, since the log-temperature curvature is $3X_*/2$. The reported probabilities use direct quadrature.

## Numerical path and two-way evolution

[Code](cool.py) uses $r f,r s$ with zero endpoints. Newton continuation from the cold solutions includes the global charge constraint through a bordered banded solve. The residual target is $10^{-9}$. The [mode check](modes.log) at five combinations of temperature and charge finds one radial negative eigenvalue for C and none for A or B among the tested modes. At 12,375 and 0.74 GeV the radial minima are 0.00398, −0.00797 and 0.290 for A, C and B. Angular momenta 1 and 2 were checked. The near translations have small lattice offsets. Following C assumes the cold connection persists. We did not certify a global minimum barrier, rule out fragmentation or integrate fluctuation determinants.

Let $\nu=\mu/(2\pi)$ in energy units. From C define $k_+=2\nu\exp[-U(F_C-F_A)/T]$ and $k_-=\nu\exp[-U(F_C-F_B)/T]$. The two signs count twice in the forward direction. These rates yield the intended equilibrium ratio $2\exp[-U(F_B-F_A)/T]$ if the intrawell entropy factors are equal. They are postulated transition-state rates. In $\xi=\log(4\ {\rm GeV}/T)$,

$$
\frac{dp_B}{d\xi}=\frac{k_+(1-p_B)-k_-p_B}{H},\qquad
H=1.66\sqrt{75}\,T^2/(1.22\times10^{19}\ {\rm GeV}).
$$

This constant-degree radiation example supplies its own clock and neglects changes in entropy degrees of freedom. For each midpoint use the exact constant-rate propagator. Integrate 2,048 logarithmic bins down to 0.05 GeV. At 12,375 the forward integrated hazard is 0.447 and the reverse log hazard is below −115,000. An 8,192-bin replay changes the very small reverse log hazard but leaves the forward probability unchanged at printed precision. If cooling starts at 0.5 GeV it gives just 0.00212 conversion. Stopping at 0.8 GeV gives 0.0793. The exposure must span the relevant temperatures.

|Step, outer radius, temperature intervals|10% charge|50% charge|90% charge|
|---|---:|---:|---:|
|0.16, 32, 40|12330.18|12394.80|12436.59|
|0.08, 32, 40|12326.47|12391.04|12432.81|
|0.04, 34, 80|12325.54|12390.11|12431.87|

The 106-unit width is 0.86% of the central charge. We invert the log forward hazard on 50-unit knots and re-solve the nominal thresholds directly. Reverse rates are negligible there. Decreasing the rate by 100 puts the interval at 12485–12597. Increasing it by 100 puts it at 12172–12274. These intervals are disjoint. Changing H inversely has the same effect. An overdamped one-mode Kramers estimate with unit dimensionless mobility replaces each attempt rate by $\nu\sqrt{2}\lambda(T)$ from the curvatures $\lambda,-2\lambda$. At 12,375 this moves conversion from 35.3% to 0.242% on the 0.08 grid. The 50% point then lies between 12,500 and 12,600. See [rate control](instrument.log).

|Bath at 12,375|Optimal T in GeV|Minimum X|Frequency ratio|Conversion from A|
|---|---:|---:|---:|---:|
|Common|0.741|39.53|1.15585|0.361|
|Neutral only|2.091|14.00|1.15540|Near unity|
|Free mass correction|0.827|31.23|1.11968|Near unity|
|Frozen coefficients|4.000, upper boundary|4.12|1|Near unity|

The finite-mass rival explicitly breaks the quadratic temperature law. It is a test of assumptions with identical cold calibration. Precision of the numerical inversion is not physical precision.
