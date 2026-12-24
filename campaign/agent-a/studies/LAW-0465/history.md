# A wave remembers when it became unstable

## Expansion and the missing abundance

A uniform circular condensate slowly following the minimum at fixed comoving charge obeys, to leading adiabatic order,

$$
x_s=2/3,\quad n_s=(2/3)\sqrt{5/6},\quad a_s=1,\quad N=n/n_s=a^{-3},
\quad \frac{dx}{d\ln a}=-12xW/D .
$$

Indeed $dn/dx=D/(4\sqrt W)$, $d\rho/dn=\sqrt W$ and $\rho+p=n\sqrt W$. Hence $d(a^3\rho)=-p\,d(a^3)$. Negative pressure increases the energy of this comoving volume. There is no freely available heat bath. The isolated energy comparison uses the endpoint density and assumes no further work. A positive margin allows radiation but supplies no mechanism for it. The stress tensor is covariantly conserved on the prescribed background. Global matter energy in a time-dependent universe need not be constant.

The exact shift symmetry conserves $a^3 n_{\rm phys}$. With adiabatic visible entropy density $s$, the independent yield $Y_Q=n_{\rm phys}/s$ survives. Starting with zero net charge keeps zero net charge. Opposite signs could still form in pairs, in which case the absolute population requires an additional prediction. For one sign and capture fraction $f_c$,

$$
\frac{\rho_{\rm balls}}{s}=\mu f_c Y_Q \left\langle E/Q\right\rangle_{\rm charge}.
$$

Even fixing the distribution and capturing everything leaves a continuous family of abundances. At onset $s_s=\mu v^2 n_s/Y_Q$. In standard radiation with fixed species counts and Newton constant this fixes the onset temperature and $H_s\propto Y_Q^{-2/3}$ at fixed microphysics. Do not count $H_s$ a second time if the thermal history fixes it. Nor can it be eliminated by choosing where $a=1$. A subdominant condensate and negligible perturbations of the metric are assumed.

## Replace a snapshot with accumulated growth

For $H=H_sN^p$ and comoving wave number $\kappa$, the positive WKB exponent is

$$
{\cal G}(\kappa,x_f)=\frac{\mu}{H_s}
\int_{x_f}^{x_s}\frac{\gamma(\kappa N^{1/3},x)D}{12xWN^p}\,dx .
$$

Count zero growth outside the band. This neglects prefactors, oscillatory matching at entry and nonlinear saturation. [history.py](history.py) integrates between band crossings and maximizes over a finite wave-number interval. [Outputs](history.log) are per equal seed amplitude. The comoving charge proxy is $n_s(2\pi/\kappa)^3$. At the proposed endpoint the radiation peak has $\kappa=0.490724$ and exponent $0.0203707\,\mu/H_s$. Matter and constant H give charges 1298 and 1363 compared with 1277 in radiation. At $x=1/3$ radiation gives 1041, also energetically allowed. Formally continuing to zero in the linear calculation changes the three proxies to 1273, 916 and 677 respectively. A field already fragmented cannot use that continuation.

## A dimensionless prediction for slow onset

Let $\theta=H_s(t-t_s)\ll1$. Then $x=2/3-2\theta+O(\theta^2)$, $B=8\theta+O(\theta^2)$ and $\kappa\sim\sqrt\theta$. The low-frequency branch gives $\gamma\simeq\kappa\sqrt{8\theta-\kappa^2}/(2\sqrt{5/6})$. Integrate only after entry,

$$
{\cal G}\simeq\frac{\mu}{H_s}
\frac{\kappa(8\theta-\kappa^2)_+^{3/2}}{24\sqrt{5/6}},
\qquad \kappa_{\rm hist}^2\simeq2\theta,\qquad k_*^2\simeq4\theta .
$$

The integrated peak has wavelength $\sqrt2$ times the instantaneous one, or $2\sqrt2$ times the charge per cube. The maximum exponent is $(3/\sqrt{10})(\mu/H_s)\theta^2$. A required log gain $L$ therefore implies $\kappa_{\rm hist}^4\simeq(4\sqrt{10}/3)(H_s/\mu)L$. This limit requires a slow sweep **and** dominance of the exponent over the preparation prefactor. It supplies a scaling with the seed, not a universal fragment mass.

To retain the turning point, set the final sweep depth to $\theta_f$, $r=\kappa/\sqrt{\theta_f}$, $Y=\mu\theta_f^2/H_s$ and $\tau=\theta/\theta_f$. Eliminating the fast radial response in the small-depth limit gives a linear density contrast $u$ with

$$
u''=0.3Y^2r^2(8\tau-r^2)u,\qquad
u(0)=1,\quad u'(0)=-i\sqrt{0.3}\,Y r^2 .
$$

Primes now use $\tau$. The initial traveling mode fixes both quadratures. The Airy solution and direct integration agree to relative $10^{-8}$ at the tested peaks. For gains $10^3,10^5,10^8$ the ratios are 0.7310, 0.7075 and 0.7255. The near match in the middle is accidental at finite gain. A different incident phase pair can change it.

## Check without projecting out the radial mode

[passage.py](passage.py) evolves the homogeneous radius and complex Fourier coefficients for both real quadratures. Use $\mu t$ as time, $a=\sqrt{1+2(H_s/\mu)t_{\rm norm}}$, $w=n_s/(a^3 f^2)$ and $\mathcal H=a'/a$. Set $f_s=\sqrt{2/3}$ and $f'_s=-(H_s/\mu)/f_s$. The exact test-field equations in rotating axes are

$$
 f''+3\mathcal H f'+(W-w^2)f=0,
$$

$$
\begin{aligned}
 R''+3\mathcal H R'-2w T'-S T+(K-B)R&=0,\\
 T''+3\mathcal H T'+2w R'+S R+K T&=0,\\
 S=-2wf'/f,\qquad K&=\kappa^2/a^2+W-w^2 .
\end{aligned}
$$

Prepare the frozen slow traveling eigenmode with common fractional drift $f'/f$. Normalize $2R/f+(T'-f'T/f)/(wf)$ to unit initial charge contrast and stop when its largest absolute transfer reaches $10^5$. This is a transfer function, so a sufficiently small input is understood. [151 and 301 modes](passage.log) at relative ODE tolerances $10^{-8}$ and $10^{-10}$ give the following refined peaks.

|$H_s/\mu$|Endpoint $x$|Physical $k/k_*$|Charge proxy|
|---:|---:|---:|---:|
|0.003|0.30212|0.80792|862|
|0.001|0.44723|0.75785|1,724|
|0.00025|0.55564|0.73024|4,461|

Thus the supplied expansion rate moves even the linear scale. Changing the logarithmic threshold or weighting modes by initial power also changes the selection. No cosmological likelihood follows.

## Nonlinear control with identical energy, momentum and spectrum

[quench.py](quench.py) independently tests the simpler static box at $x_c$. It evolves the full complex field with fourth-order spatial differences and a fourth-order symplectic composition. The side is three peak wavelengths, periodic. Seed only real radial velocity with RMS 0.005, using 15 independent Fourier pairs with integer squared length 9. Phases all zero versus uniform pseudorandom phases with seed 465 preserve the entire initial power spectrum, uniform charge, energy and zero momentum. On the lattice the dispersion has small directional errors shared by both preparations. Translation invariance of the continuum does not guarantee exact continuous momentum on the lattice.

Smooth the charge over one inverse mass using a Gaussian. At normalized time 60 the RMS contrast at 36, 48 and 60 sites per side is 0.92934, 0.93019, 0.93048 for aligned phases and 0.72497, 0.72547, 0.72568 for randomized phases. At 72 the RMS values come close again. The time 60 comparison is exploratory. The [six runs](quench.log) conserve mean charge to relative $2\times10^{-11}$ and have sampled energy drift below $2.1\times10^{-5}$. Grid and step were refined together. A single random realization cannot estimate a population variance.

The raw number of local maxima above 1.5 times the mean at time 60 changes from 54 to 80 to 102 in the aligned case. [Exploratory counts](peaks.txt) have columns grid, phase flag, time, count. Exact ties are sensitive to discretization and floating point, so these counts are excluded from the replay assertions. A periodic, possibly overlapping pattern with no sink cannot be identified with separated vacuum balls. A charge partition needs persistent objects, charge flux across boundaries and convergence after dilution. These remain open.
