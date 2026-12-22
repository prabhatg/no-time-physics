# Locality and power audit

The physical reviewer received the common white noise, thermal displacement prescription, gate timing and scale choices from the lead researcher. This audit uses independent quadrature and a separate causality argument. [Script](physical419.py) · [Outputs](physical419.log). The estimates are design checks, with no laboratory observations.

## The shared bath cannot be both exactly synchronous and local

Take one and the same component, for example the scalar clock field, at two fixed stations. A classical prearranged common fluctuation can have identical records everywhere without carrying a signal. A responsive quantum field cannot do so in general.

For any real gate f, perfect identical site fluctuations make the variance of the centered difference $B_x[f]-B_y[f]$ zero. By Cauchy–Schwarz its mean commutator with every test observable vanishes. Therefore any nonzero local mean commutator with a later witness at x is reproduced by the pump at y. Put y far enough away that the latter two gates are entirely spacelike. This violates microcausality. This argument alone needs neither thermal equilibrium nor white noise. In particular one cannot treat perfect site sharing and local response as independent knobs.

### A quantitative version for imperfect sharing

Assume the same stationary ground state or common thermal KMS equilibrium, local Hermitian fields at two point stations separated by R, unit white symmetrized auto spectra at all frequencies after scaling, zero means, and no DC atom. Normalize time by gate duration T. Let $f$ be real with support in [0,1], zero integral and $V=\int f^2>0$. Let $r=R/(cT)>1$ and $\rho$ be the symmetrized correlation coefficient of the two f readings. Then

$$
 |\rho| \le \min\left(1,\frac{1}{\pi\sqrt{18}(r-1)^{3/2}}
 \left[\frac{\pi\theta(r-1)}{\sinh(\pi\theta(r-1))}\right]^2\right),
 \qquad \theta=k_B T_{\rm bath} T/\hbar .
$$

Take the square bracket as 1 in vacuum. The proof applies separately to each matched component. Use scalar clocks at fixed sites for a direct application. A long distributed optical path needs an enlarged support analysis.

**Proof.** In vacuum the positive-frequency condition means that Hilbert transforming a real gate multiplies its state vector by a phase of ±i. More generally let $G_\theta$ act by Fourier multiplier $-i\coth(\omega/(2\theta))$ with transform convention $e^{-i\omega t}$. The zero integral cancels the singularity at zero, giving a square-integrable transformed gate. The KMS relation between the two ordered cross spectra gives their difference divided by their sum as the factor $\tanh(\omega/(2\theta))$, up to frequency convention. Multiplication by the inverse factor converts the antisymmetric correlation into the symmetric one. Hence

$$
 V |\rho|=|\operatorname{Im}\langle B_y[f] B_x[G_\theta f]\rangle|.
$$

For $I=(1-r,r)$ the part of the transformed gate in I is spacelike to all of the y gate. Its contribution to the imaginary part vanishes by locality. Smooth approximations and the white auto norm allow cutting the gate in $L^2$. Cauchy–Schwarz bounds the right side by $\sqrt V\,\|1_{I^c}G_\theta f\|_2$.

The convolution kernel is $k(t)=\theta\coth(\pi\theta t)$ in principal value, with vacuum limit $1/(\pi t)$. Expand the kernel as $\theta\operatorname{sgn}(t)[1+2\sum_{j\ge1}e^{-2\pi\theta j|t|}]$ and transform term by term in the odd distribution sense to recover the multiplier by the partial fraction series for coth. Its derivative magnitude is $(\pi t^2)^{-1}[\pi\theta t/\sinh(\pi\theta t)]^2$. Outside I, subtract $k(t-1/2)$ from $k(t-u)$ inside the convolution using the zero integral. All arguments of the derivative have magnitude at least $d=|t-1/2|-1/2\ge r-1$. The square bracket decreases with positive argument. Since $\int|u-1/2||f(u)|du\le\sqrt{V/12}$, the transformed gate is bounded by $\sqrt{V/12}/(\pi d^2)$ times the squared thermal bracket at r−1. Integrating the squared bound over both tails gives the result.

Even in vacuum r=4 gives .01444. For θ=1 it becomes 3.34×10⁻⁸. This is an upper bound for the stated equilibrium class. A finite measured band cannot certify white autos outside it. A local mediator can change its spatial spectrum and lose the original prediction for distant sites. A terrestrial cross-power bound based on complete sharing is then only a numerical benchmark. A violation would challenge the joint locality, spectral and state assumptions. It would not identify the origin of spacetime.

## What physically drives the mode?

Subtracting three historical measurements in software does not apply a signed force. Randomly alternate a through source with an independently prepared two-segment source. At the relay terminate the first mode, account for its energy and momentum, and launch the replacement with matched photon number. Record dump heat and the new source work separately. Differential force is proportional to the reset profile only if the microscopic interaction during each branch has that profile. The original running mean weights final phase by **future** integration time. Using those weights as physical force envelopes requires a scheduled coherent control or a dynamical derivation. Change the stop time after launch as a check. A single-site oscillatory environment on a fundamental metric with identical forces, readout, switching apparatus and mode occupations duplicates the phase and the work statistics.

For a linear force on an oscillator, turning it on and off supplies work. A coherent displacement has increased energy $\hbar\omega |\alpha|^2$ for a thermal input. For n coincident identical drives the energy scales as $n^2$ if they add coherently in the same modes. For a coherent optical source average over its photon number and distinguish the second moment from the square of the mean. Dephasing interactions conserve carrier occupation. The displacement energy must come from controls or additional dynamics. A reverse displacement can recover it. It is not by itself heat irreversibly dissipated on each trial. The difference of energies in two branches differs from the energy of their difference. Include regulators and switching envelopes before quoting a work budget.

## Zero-temperature response estimates

These are conditional ideal forecasts for the synchronous mode, without claiming a local implementation. With p=.5 the signed gate D is log 2 on the first half and log[(2u−1)/u] on the second. In the positive-sine convention the vacuum coefficient at a delay s>1 is

$$
 K(s)=\frac2\pi\int_0^1\int_0^1\frac{D(x)D(y)}{s+y-x}\,dx\,dy .
$$

Multiply by $A t_P T\omega_a\omega_b Q_{ab}$ per unit pump. At s=2 the point-birth coefficient is −.00271764. The script integrates the logarithmic side after a fourth-power substitution. It also averages over uniform launch times by integrating the denominator analytically, using s=2+U−V where U and V are witness and source offsets in [0,1]. A real 10 W top-hat lasting T has spread births. Concentrating all photons at one instant with the same energy requires larger peak power. Relay source copies must reproduce the same offset distribution.

Use T=1 km/c, 1064 nm and $N=10\,\mathrm W\,T/(h\nu)=1.787\times10^{14}$ photons per illuminated path. Use a 429 THz clock and M=10⁵ atoms per group. One optical witness has four independent coherent phase samples of N photons each for variance 1/N. One atomic witness has three separate groups for variance 3/M. The clock as source would require M controlled excitation contrasts. The optical source uses N. Phase responses add linearly in this ideal small-signal calculation. A coherent source with response R per photon gives mean complex factor $\exp[N(e^{iR}-1)]$, justifying the linear phase for these tiny R.

For one long and one reset preparation per pair, one-sided size .05 with known sign and target power .90, the normal approximation requires $2m(z_{.95}+z_{.90})^2/\Delta^2$ accepted independent pairs for single-readout variance m and phase difference Δ. With broad optical pulses and instantaneous clock launches the optical pump on clock gives −3.856×10⁻¹⁴ rad at A=2.31760123×10⁻⁷, requiring 3.455×10²³ pairs. The optical-only and clock-only channels take 2.94×10¹⁴ and 6.15×10⁴² pairs respectively. Even the optical-only trial needs about 248 years at 8T per pair. Clock interrogation and readout cannot be assumed to attain that cadence. No losses, cumulative response tails, dead time or correlated errors are included. A steady pulse train requires a fitted response to prior randomized pulses, or verified fresh bath preparations. With independent single-trial success q the pair acceptance is q².

A reflected pulse gives a momentum impulse of 2.23×10⁻¹³ kg m/s. Applied at the start to a 1 kg free mirror it would produce gross motion of 1.48×10⁻¹⁸ m by 2T. The optical phase target is equivalent to 3.06×10⁻²¹ m. Shared additive motion cancels under perfect matching, but a small residual can overwhelm the signal. Exchange drive tags and dummy loads, inject force and frequency controls, and measure relay recoil, vibration, thermal lag, common laser response and timing leakage before interpreting any delayed phase. Neither a phase distance nor a recoiling mirror alone establishes emergent geometry.
