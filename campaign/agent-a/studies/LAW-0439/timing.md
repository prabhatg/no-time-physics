# A residual orbital decay with zero extra angular momentum flux

## Projection to timing

Use the isolated, weak-orbit limit of [the exchange law](mechanism.md). Take G as measured, $k=GM$, semimajor axis a, period P, eccentricity e and $\eta=\mu/M$. Assume that in calibrated branches the usual conservative post-Newtonian timing model, kinematic corrections and tensor emission remain intact. This is an additive **radial** dissipation model. Finite-body tides, radius, spin and internal deformation are absent. Its radius independence is an assumption that could fail for neutron stars. It is distinct from GR horizon absorption.

For a small step the exported power is $CLh\dot r^2/r^3$ to leading order. At fixed h this follows by expanding the exact Q. A variable step uses the local h before time averaging. For the statically calibrated area version A, $C=\mu c^2,\ L=k/c^2,\ h=L^2/(cr)$. The extra loss is

$$
P_A=\frac{\mu k^3}{c^5}\frac{\dot r^2}{r^4}.
$$

For the revised volume hypothesis V multiply the integrand by $L/r$. With true anomaly f, $p=a(1-e^2)$, $r=p/(1+e\cos f)$, $\dot r=\sqrt{k/p}\,e\sin f$ and $dt=r^2df/\sqrt{kp}$. Integrate over one period. Writing $F(e)=1+73e^2/24+37e^4/96$ and $x=k/(ac^2)=(2\pi k/P)^{2/3}/c^2$, divide by the leading Peters–Mathews flux to obtain

$$
A=\frac{5 e^2(1+e^2/4)}{64\eta F(e)},\qquad
V=A\,\frac{x}{1-e^2}\,\frac{1+3e^2/4}{1+e^2/4}.
$$

For example the mean of $\dot r^2/r^4$ is $k e^2(1+e^2/4)/[2a^5(1-e^2)^{7/2}]$. The code independently integrates with eccentric anomaly, including the nonuniform time weight. Both losses vanish on a circular Kepler orbit. Since $\dot P_{\rm GR}=-(192\pi/5)\eta x^{5/2}F(e)/(1-e^2)^{7/2}$ at leading order, multiply by A or V for the extra derivative. The half-cost repair gives 4A. The uncorrected rule evaluated on an externally prescribed GR trajectory gives 8A in **power**. It cannot be scored self-consistently as a GR timing perturbation because its static force is doubled.

The central impulse preserves angular momentum, so $a(1-e^2)$ is unchanged by this channel to secular first order. A second falsifier does not need the clock normalization,

$$
\delta\dot e=\frac{1-e^2}{3e}\frac{\delta\dot P}{P}.
$$

Use only residuals after subtracting GR and conventional perturbations and take the smooth zero limit at e=0. Detecting excess period decay without this linked circularization would challenge the entire central, torque-free class.

## What the data say

[Reproducible input values and likelihoods](timing.py) · [Numerical output](timing.log). All data comparisons here are retrospective. The [protocol](gate.md) fixed the area rule. The two normalization repairs and V are explicitly exploratory.

|Binary|Observed corrected decay / GR|Calibrated area prediction|Difference in reported SD|Volume prediction|
|---|---:|---:|---:|---:|
|J0737−3039A/B|0.999963 ± 0.000063|1.00235991|38.05|1.0000000104|
|B1913+16|0.9983 ± 0.0016|1.05888281|37.86|1.0000002392|

[Kramer et al. (2021)](https://doi.org/10.1103/PhysRevX.11.041050) determine masses using periastron advance and Shapiro shape, with corrections including spin. Inputs rounded to 1.338185 and 1.248868 solar masses, e=0.087777023 and P=0.1022515592973 days. [Weisberg & Huang (2016)](https://arxiv.org/abs/1606.02744) use 1.438 and 1.390 solar masses, e≈0.617133 and P≈0.322997 days. Use the ratios from those particular analyses. They include model-dependent corrections. We used the leading flux ratio for the excess on top of the reported GR baseline. We did not compare a leading-order absolute GR rate directly to precision timing. At these x the leading approximation is useful for testing large departures. It does not suffice to establish a part-in-a-billion residual.

With $y\sim\mathcal N(1+\lambda A,\sigma^2)$ the log Bayes factor for the point prior λ=1 against the point prior λ=0 is $[(y-1)^2-(y-1-A)^2]/(2\sigma^2)$. These are summary likelihoods conditional on the transfer, not raw times-of-arrival fits or model-selection odds for all emergent theories.

* A gives log factors −723.58 and −716.29. Inflating both quoted errors tenfold gives −7.24 and −7.16 individually. The residuals then fall below the original five-error rule. Half cost fails even with tenfold errors. No combined significance.
* The unconstrained Gaussian one-sided 95% upper amplitudes are 0.0282 and 0.0158 relative to A. Fisher information $(A/\sigma)^2$ is 1403 and 1354. At 1% upper-tail size, nominal power against A rounds to unity in each case. Errors in inclination, Galactic correction and conservative theory would need joint inference for a definitive new bound.
* V gives log factors −0.000097 and −0.000159. These shifts are too small to decide. For 1% size and 99% power a one-sided single-ratio test would need SD below $V/(2\Phi^{-1}(0.99))$, or $2.23\times10^{-9}$ and $5.14\times10^{-8}$. No evidence credit for fitting the exponent after seeing the area failure.

## Additional controls

* [J1738+0333](https://arxiv.org/abs/1205.1450) has $e=(3.4\pm1.1)\times10^{-7}$ and intrinsic derivative $(-25.9\pm3.2)\times10^{-15}$ versus GR $-27.7^{+1.5}_{-1.9}\times10^{-15}$. At central inputs A adds a fraction $9.2\times10^{-14}$. With independent Gaussian errors and a symmetrized 1.7 theory error, the nominal log likelihood shift is about $-3.5\times10^{-13}$. Essentially no sensitivity.
* The [DE430 lunar fit](https://ilrs.cddis.eosdis.nasa.gov/docs/2014/196C.pdf) reports outward tidal recession $38.08\pm0.04$ mm/year. A adds about $-4.6\times10^{-17}$ mm/year for the nominal Earth–Moon orbit. Tidal spin exchange dominates. This is a scale comparison, not a measured residual or a separate likelihood.
* [GWTC-4 parameterized tests](https://doi.org/10.3847/2041-8213/ae907a) cannot be translated into a likelihood for an eccentricity-dependent radial force by setting one universal phase coefficient. [GW200105 work](https://arxiv.org/abs/2503.15393) motivates an illustrative 9+2 solar-mass system at e=0.145 and 20 Hz. In the leading orbit-averaged model up to 100 Hz we obtain 757.208 cycles for GR, 757.711 for A and 757.222 for V. Faster circularization can slow the later chirp. This is not a waveform fit. No strain-level Bayes factor is claimed.

## A high-leverage future target

For an exploratory one-year example take nonspinning $10^6+10$ solar masses, initial e=0.35 and twice the orbital frequency 1 mHz. The $1/\eta$ scaling sharply amplifies the residual. The code evolves $\dot f=-f^2\dot P/2$, standard Peters eccentricity loss plus the torque-free term, and $\dot{\cal N}=f$. The frequency-domain version uses $d{\cal N}/df=-2/(f\dot P)$. A circular analytic control agrees within $10^{-6}$ cycle.

|One-year leading-order forecast|GR|V|
|---|---:|---:|
|Twice orbital frequency, mHz|1.0420|1.2560|
|Eccentricity|0.33989|0.000890|
|Cycles of the second harmonic|32,209|38,363|

The size and sign of this effect make it worth attacking. At the starting frequency $x\simeq0.062$, so relativistic eccentric motion, spin, self-force, harmonics, environmental perturbations, parameter degeneracies and breakdown of a universal two-body clock matter. These numbers specify a toy comparison and are not a LISA sensitivity estimate. The full frequency doubling run in the log reaches very small eccentricities. Values deep below measurable e have no physical precision. A persistent eccentric signal could refute V if the discrepancy survives a relativistic treatment. The next experimental task is a blinded waveform injection and recovery with these initial conditions fixed, then with all nuisance parameters free.
