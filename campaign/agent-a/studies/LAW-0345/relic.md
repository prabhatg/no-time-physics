# A hidden scalar tests the choice of curvature coupling

[Forecast](relic-plan.md) · [Numerical implementation](relic.py) · [All cases and checks](relic.log) · [Earlier mode matching and external calibrations](../LAW-0344/relic.md)

The two previous abundance fits survive a change in the expansion history to within 10% at conformal coupling. Neither survives replacing the matter coupling by 1/2. This is a transfer test at fixed parameters. It cannot select a coupling if the inflation scale, length and history can be fitted again.

## A common oscillator and two histories

Assume the stable real spectator, $m=\sqrt6\,\hbar c/\ell_k$, the local scalar completion, a de Sitter incoming vacuum and subsequent radiation epoch. Let $u=H\eta$, $p=k_{\rm com}/H$, $\mu=m/H$, $L=6\xi-1$. Primes denote u derivatives. The canonical oscillator is
$$
\chi''+[p^2+\mu^2 a^2+L a''/a]\chi=0 .
$$
This time-dependent response needs initial data beyond stationary work. The incoming positive-frequency Hankel order is $\nu=\sqrt{1/4-\mu^2-2L}$ with nonnegative imaginary part, including the normalization multiplier $e^{-\pi\,\mathrm{Im}(\nu)/2}$. The outgoing basis is the parabolic cylinder mode of LAW-0344 with μ replaced by μA. The particle number is the squared modulus of the Wronskian of incoming and outgoing modes after evolving the incoming solution through the transition.

For $u\le-d$ set $a=(1-u)^{-1}$, and for $u\ge d$ take $a=A(1+u)$. For d=0 use A=1. For d=.5 interpolate the slow roll parameter $\epsilon=1+u/d$. The conformal expansion rate $\mathcal H=a'/a$ obeys $(1/\mathcal H)'=\epsilon-1$, giving
$$
\mathcal H=\frac{2d}{d(2+d)+u^2},\qquad
a=\frac{\exp\big[\frac{2d}{s}(\arctan(u/s)+\arctan(d/s))\big]}{1+d},
\quad s=\sqrt{d(2+d)} .
$$
Now $a''/a=(1-u/d)\mathcal H^2$ matches both endpoints. $A=a(d)/(1+d)=.94303156$ matters. The radiation Hubble rate is $AH/a^2$, so the comoving entropy for thermalization with $g_*=106.75$ is
$$
S_c=\frac{2\pi^2g_*}{45}
 \left(\frac{90}{\pi^2g_*}\right)^{3/4}(\bar M A H)^{3/2}.
$$
With no subsequent dilution, the cold dark-to-baryon mass ratio is $mH^3\int p^2n_p\,dp/(2\pi^2 S_c\times8.17\,10^{-11}\,\mathrm{GeV})$. The radiation history and cold limit are imposed. No gravitational stress has been reconstructed from particle counts alone.

## Predictions and failures

The reference length comes from an earlier test point. The supplied H is close to a prior fit. Neither parameter is observationally selected by this calculation. The midpoint uses the earlier dark-matter fits to choose a trial length.

|Case|ℓ in 10⁻²⁵ m|H in 10⁹ GeV|ξ=1/6 abrupt|ξ=1/6 ramp|ξ=1/2 abrupt|ξ=1/2 ramp|
|---|---:|---:|---:|---:|---:|---:|
|Reference|1|6|293.2|226.2|23,785|2,805|
|Old μ=.1|8.01354|6.03167|5.400|5.346|3,975|899.9|
|Old μ=.3|7.19635|2.23887|5.400|5.125|939.3|186.7|
|Midpoint|7.5|6|6.323|6.252|4,206|949.1|

Only the two previous ξ=1/6 fits meet the joint 10% gate around 5.4. The transition is especially consequential for ξ=1/2. In the abrupt case the effective potential jumps by $-2L$. Matching high-p waves across it gives $|\beta|\sim |\Delta V|/(4p^2)$ for nonzero L by expanding the difference of the two frequencies divided by twice their geometric mean. Thus $p^4n_p\to L^2/4$. Particle number converges, but the high-momentum particle energy diverges logarithmically at any finite scale factor. Those abrupt ξ=1/2 entries are formal number comparisons only. A continuous potential with a finite jump in its derivative instead contributes $O(p^{-3})$ to the amplitude by one extra integration by parts. This fixes the particle-energy tail without guaranteeing a regular local stress at the joins.

The numerical quadrature corrects the abrupt number integral above P by $L^2/(4P)$ and adds no ramp tail. At p=24 the ξ=1/2 values of $p^4 n_p$ are .987–.990 abrupt and below .00030 on the ramp. On all 16 backgrounds doubling the cutoff from 12 to 24 changes the corrected answer by less than .257%, and doubling the node count per interval from 12 to 24 changes it by less than $1.1\times10^{-10}$ relative. The largest checked Wronskian imaginary-part error is below $10^{-11}$. These are convergence diagnostics. Tail and transition uncertainties are distinct. The mode functions use 256-bit ball arithmetic before double-precision matching and numerical evolution. No sampled-order ensemble enters.

## Refitting and observations

At fixed μ, ξ and history the ratio scales as $m^{5/2}$. The following inverse requirements make the ramp yield 5.4. They illustrate the freedom remaining after the transfer fails.

|μ|ξ|ℓ in m|m in GeV|H in GeV|r if pivot H equals H|
|---:|---:|---:|---:|---:|---:|
|.1|1/6|7.98e−25|6.06e8|6.06e9|5.97e−10|
|.3|1/6|7.05e−25|6.86e8|2.29e9|8.51e−11|
|.1|1/2|6.20e−24|7.79e7|7.79e8|9.88e−12|
|.3|1/2|2.97e−24|1.63e8|5.43e8|4.79e−12|

Assume standard vacuum tensors, $r=2H_*^2/(\pi^2\bar M^2 A_s)$, $A_s=2.10\times10^{-9}$ and $\bar M=2.435\times10^{18}$ GeV as in [LAW-0344](../LAW-0344/relic.md). A primordial r above $10^{-9}$ excludes these four fixed points **if** $H_*=H$. Even a monotonically decreasing H allows a larger pivot value. A separate tensor source also evades this test. Isocurvature requires density correlators, the reheating hypersurface and correlations with the adiabatic sector. The de Sitter spectator field power scales at low p as $p^{3-2\mathrm{Re}\nu}$ up to bounded modulation for imaginary order, from the small-argument Hankel expansion here. This blue spectrum by itself gives no bound on the final density contrast. The tensor comparison is the sharper calculable exclusion for the stipulated points. A forecast ranking observational sensitivity needs the missing isocurvature transfer.

Background expansion duration, comoving wavelengths, the action scale and conversion to metres are all inputs. A fundamental metric giving these records remains viable.
