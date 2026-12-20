# What a radial pulsation would send to Earth

[Independent implementation](starcheck.py) · [Numerical results](starcheck.log) · [Original equations](../LAW-0352/star.md) · [Review #747](https://github.com/prabhatg/no-time-physics/pull/747)

This is an exploratory challenge to the previous scalar source calculation. The twisted ring supplies no coupling to this star. Use the weak, constant, unscreened massless coupling $a_0$ in the Damour–Esposito-Farèse convention. Write $\epsilon=a_0^2=2\beta^2$ in LAW-0351 notation. This $a_0$ is unrelated to the random vacuum amplitude in the survey test.

## Independent check of the metric response

The reviewer saw the previous code and results. The new implementation shares the stellar assumptions and physical constants, with no imports from the old solver. Use a cold nonrotating 1.4 solar mass perfect fluid, the same [piecewise polytrope approximations](https://arxiv.org/abs/0812.2163) to SLy and APR4, a single fitted crust, adiabatic composition in equilibrium, and a GR background. Work to first order in the scalar field coupling and in fractional radial displacement. Neglect magnetic fields, damping, scalarization and backreaction.

Integrate the equilibrium directly in areal radius r, shooting in central enthalpy, with regular center expansion at 0.0001 km. Stop at enthalpy $2\times10^{-7}$. Write $N=e^\nu,L=e^\lambda,g=\nu'$, energy density e and pressure p. For displacement $\xi$ use $X=r^2\xi/N$, $J=-N^2L\Delta p$. The radial Sturm–Liouville equations in geometric units are
$$
X'=J/[(LN^3/r^2)\Gamma p],\quad
J'=-(LN^3/r^2)(e+p)[\omega^2L^2/N^2+g^2+4g/r-8\pi p L^2]X.
$$
Match X and J across joins, integrate inward from the regular surface limit and outward from the center, and solve the matching determinant on [.04,.09] inverse km. Check positive displacement at 101 points per piece. The bracket was chosen from the earlier frequencies, without an independent count of eigenvalues.

For $H=r^2N/L,W=r^2L/N,B=r^2NL$ and static scalar flux $F'=4\pi B(e-3p)$, use the **perturbed Komar identity** from the time-time Ricci equation in areal gauge,
$$
[\delta(Hg)]'=4\pi\delta[B(e+3p)]-\omega^2W\delta\lambda .
$$
Subtract the pressure contribution and variation of scalar flux. Integrate against regular u satisfying $(Hu')'=-\omega^2Wu$. With exterior lapse fixed, integration by parts gives a third source overlap
$$
\mathcal N=\int_0^R\left[(\omega^2Wu+u'(Hg-F))(\delta\lambda-\delta\nu)
-24\pi u B(\delta p+p(\delta\nu+\delta\lambda))\right]dr .
$$
The numerical lapse includes an integrated correction enforcing $\delta\nu(R)=0$. Match by a Wronskian to an outgoing Schwarzschild wave integrated **inward** from 50R and 100R with unit modulus and tortoise derivative $i\omega$. An arbitrary initial phase cancels. The real regular solution's exterior wave energy has logarithmic derivative bounded by $V/\omega$, so the absolute log-amplitude error from cutting off the exterior is at most $M/(2\omega b^2)$ at outer radius b, conditional on exact endpoint data. At 100R this is below 13 ppm. Interior and EOS errors are separate.

|Model|kHz|Full amplitude / static charge|Frozen metric / full|Power ratio of LAW-0352|
|---|---:|---:|---:|---:|
|SLy|3.01367|1.55709|1.14737|0.63517|
|APR4|3.49250|1.69101|1.13558|0.94243|

All four comparisons differ from the previous calculation by less than five ppm at 100R. The metric correction survives an independent rearrangement. It would be missed by computing the trace on an unperturbed background.

## Field, physical strain and luminosity

For a small peak fractional surface motion d and source distance D, the [far-zone scalar normalization](https://arxiv.org/pdf/gr-qc/9806022#page=5) gives
$$
|\delta\varphi|=|a_0|d|\mathcal A|/D,\quad
|h_b|=2\epsilon d|\mathcal A|/D,\quad
\langle P\rangle=\frac{c^5}{2G}\epsilon d^2(2\pi f|\mathcal A|/c)^2 .
$$
Thus a scalar field amplitude per unit coupling and a breathing strain per unit squared coupling are different readings. G is the Einstein constant, set to the laboratory value at leading order. All amplitudes below are peak values. Power is cycle averaged.

|Model|Amplitude in km|Field per abs(a₀)d at 10 kpc|Same at 40 Mpc|Strain per εd at 10 kpc|Same at 40 Mpc|W per εd²|
|---|---:|---:|---:|---:|---:|---:|
|SLy|2.14785|6.961e−18|1.740e−21|1.392e−17|3.480e−21|3.339e50|
|APR4|2.29239|7.429e−18|1.857e−21|1.486e−17|3.715e−21|5.108e50|

At the assumed $d=10^{-3}$ and [Cassini endpoint](../LAW-0351/gravity.md) $\epsilon=1.2040\times10^{-5}$, breathing amplitudes are $1.68$ and $1.79\times10^{-25}$ at 10 kpc, $4.19$ and $4.47\times10^{-29}$ at 40 Mpc. The corresponding powers are $4.02$ and $6.15\times10^{39}$ W. The 40 Mpc row uses a nominal GW170817 distance, neglecting cosmological corrections. No identification with an actual merger remnant is intended. Excitation, duration, antenna response, noise and redshift would be needed for a detection forecast. In GR these scalar observables vanish.

## Pulsar comparison and power

For PSR J1738+0333 use the [2026 PDG gravity review, Eqs. 21.68–69](https://ccwww.kek.jp/pdg/2026/reviews/rpp2026-rev-gravity-tests.pdf#page=20), corrected decay $-26.1\pm3.1$ and GR $-27.7^{+1.5}_{-1.9}$ fs/s. Take $P_b=.3547907398724$ days and masses 1.47 and .181 solar from [Zhao et al., Table 1](https://arxiv.org/pdf/2201.03771#page=4). For a nearly circular binary, [leading dipole timing](https://arxiv.org/abs/1205.1450) gives
$$
\dot P_b^{\rm dip}=-\frac{4\pi^2 G\mu}{c^3P_b}(a_p-a_c)^2,\qquad
a_p=a_0 Q/M,\quad a_c\simeq a_0 ,
$$
with reduced mass $\mu$ and $Q=F(R)$ evaluated at **1.47** solar masses. At fixed masses add the larger GR uncertainty and observational error in quadrature. Requiring the negative dipole shift to lie inside $1.60\pm1.96(3.636)$ fs/s yields $|a_p-a_c|\le.002325$. Thus the conditional screen allows $|a_0|\le.00654$ for SLy or .00635 for APR4, both weaker than the Cassini screen of .00347. This is a single-system compatibility test, with no joint mass, covariance, EOS or population fit. Neglect companion binding, drift and other non-dipolar corrections. Limits on an orbital dipole constrain a radial monopole only through the common assumed coupling. A screened or nonlinear charge law can break that connection.

For a two-sided Gaussian 5% test of zero, power at positive shift magnitude z in standard errors is $\Phi(z-1.96)+\Phi(-z-1.96)$. At the Cassini endpoint the J1738 shifts are .428 and .454 standard errors, giving **7.12% and 7.39% power**. Reaching 90% would require errors near .480 and .509 fs/s respectively, including systematics. The [previous drift test](../LAW-0352/records.md) has only .00184 standard errors at the same endpoint, treating the quoted width as one standard error. Its ordinary two-sided power is essentially the false-positive rate. At least 80% power would require about $5.91\times10^{-16}$/yr uncertainty or smaller. The old conjunction is more restrictive still. For true endpoint shift z and a signed negative-drift statistic, retention needs a value between 2 and $2+z$, so the chance of keeping it is $\Phi(2)-\Phi(2-z)\simeq0.000100$. These pulsar comparisons overlap in data. They do not justify empirical rejection, and parsimony remains the reason to deprioritize this extra coupling.
