# Deuterium from breakup to the optical clock

**Question.** Could a static response, an equal-time fluctuation and an energy-weighted oscillator sum predict the leading nuclear electric-dipole contribution to the electronic deuterium 1S–2S interval? Even taking all three as exact, the answer is **no**. One stress case admits a 2.400 kHz range. Two positive spectra with identical high-energy tails still differ by 630 Hz. This is a limitation on inference from summaries. Resolved spectroscopy can discriminate the spectra.

[Precomputation plan](nucleusplan.md) · [Arb calculation](nucleus.py) · [Output](nucleus.log). Run `python -B nucleus.py | diff -u nucleus.log -` here with python-flint 0.8.0. Arb uses 256-bit precision. The printed radii bound numerical rounding only. The plan predates scoring but the published benchmarks were known. The common-tail calculation below is exploratory.

## Physical inputs and independent comparison

[Hao et al., 2026 preprint, Eqs. 3–4](https://arxiv.org/pdf/2604.24220) report deuteron breakup measurements at SLEGS from 2.33 to 19.65 MeV. The forward Baldin sum in volume units is

$$
\alpha_E+\beta_M=\frac{\hbar c}{2\pi^2}\int_{E_{\rm th}}^\infty\frac{\sigma_\gamma(E)}{E^2}\,dE .
$$

Use MeV and fm², with 1 mb = 0.1 fm². Their extraction gives 0.719 ± 0.009 (statistical) ± 0.014 (algorithm) ± 0.023 (systematic) fm³. It includes 0.012 fm³ estimated from 19.65–780 MeV using earlier data. Finite beam width, unfolding, threshold coverage and the extrapolation matter. They subtract a pionless effective theory magnetic estimate of 0.082 ± 0.004 fm³, leaving **0.637 fm³**. Dropping the quoted tail alone would give 0.625. Skipping magnetic subtraction would give 0.719 for a different observable. The calculation uses reported integrals.

[Rodning et al., PRL 49, 909 (1982)](https://doi.org/10.1103/PhysRevLett.49.909) independently extracted 0.70 ± 0.05 fm³ from deviations from Rutherford scattering of deuterons by lead. Adding all SLEGS terms in quadrature gives 0.02867 fm³ and the methods differ by 1.09 combined widths. This passes the planned two-width consistency check. The scale assumes independent errors and gives no coverage guarantee for method or theory biases. Neither measurement isolates the entire scalar unretarded electric-dipole (E1) spectrum. Equating its static response to 0.637 is a modeling step.

## A single spectral measure

Use the spin-averaged connected ground-state transition strength $dS=\sum_{n\ne0}|\langle n|\mathbf D|0\rangle|^2\delta(E-E_n+E_0)dE$ including the continuum. The internal dipole in units of proton charge is $\mathbf D=\mathbf r/2$ for equal masses with relative coordinate $\mathbf r$. A calibrated external electric field couples as $-e\mathbf D\cdot\mathbf{\mathcal E}$. Sum Cartesian strengths, divide by three for an isotropic scalar response and use both frequency signs. In the polarizability volume convention (multiply the volume in m³ by $4\pi\epsilon_0$ for SI),

$$
m_j=\int E^j dS,\quad C=2\alpha\hbar c/3,\quad a=\alpha_E=C m_{-1},\quad
s=(2\alpha/3)m_0,\quad dP=\frac{dS}{E m_{-1}}.
$$

[Friar & Payne, Eqs. 1–2 and Table I](https://arxiv.org/pdf/nucl-th/0503045) give **10s** = 0.1882(4) fm². This is a potential-model input. Hold its central value fixed. The oscillator budget is $m_1=\lambda\,3(\hbar c)^2/(4m_N c^2)$. For a local commuting potential and relative kinetic energy $p^2/m_N$, one half the summed double commutator of each dipole component with the Hamiltonian gives this value at λ = 1, equivalent to 29.87 MeV mb integrated unretarded E1 absorption. Velocity dependence, isospin exchange and two-body currents complicate the physical identification. Values 1.5 and 2 probe sensitivity. No empirical determination of λ is assumed.

The internal lower endpoint is the rounded breakup energy $g=2.2246$ MeV. Laboratory photon threshold is $g+g^2/(2m_dc^2)=2.22592$ MeV by invariant mass conservation. A precision conversion would use the full recoil map and Jacobian, unequal masses, retardation, magnetic and higher multipoles and consistent current operators. The illustrative tail edge below uses the lab energy numerically in the internal variable. Rounded masses and constants follow [CODATA 2022](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf).

## Sharp range of the optical contribution

Write $m_e,m_r$ as electron and electron–deuteron reduced rest energies. For $f(E)=\log(2E/m_e)$ and $L=\int f dP$, [Friar & Payne, Eqs. 2–5, Table 1](https://arxiv.org/pdf/nucl-th/9702019) give the leading E1 term. Taking the 2S minus 1S difference gives

$$
\Delta\nu=\frac{7}{8}\frac{5m_e\alpha (m_r\alpha)^3}{\pi h(\hbar c)^3}\,a\,(19/30+L).
$$

Here $h$ converts to cycles per second. The coefficient is 8.46661 kHz/fm³. Their Nijmegen inputs 0.6328 and 2.9619 reproduce 19.2621 kHz against 19.26. The positive sign reflects increased binding of 1S.

Under $P$, let $\mu=\hbar c\,s/a$, $\tau=C m_1/a$ and $V=\tau-\mu^2$. Feasibility requires $V\ge0$, hence λ ≥ 0.72511 at the nominal inputs. For $V>0$ and $\mu>g$, put $z=\mu+V/(\mu-g)$ and $q=(z-\mu)/(z-g)$. Then

$$
q f(g)+(1-q)f(z)\ \le\ L\ <\ f(\mu).
$$

The quadratic interpolating $f$ at $g,z$ and matching its slope at $z$ lies below it because the interpolation error is $f'''(\xi)(E-g)(E-z)^2/6\ge0$. Its integral depends only on normalization, mean and second moment, matched exactly by masses $q,1-q$ at $g,z$. The lower endpoint is attained for positive measures allowing an atom at threshold. Physical breakup spectra have threshold suppression. Jensen gives the strict upper bound. Measures on $\{\mu-V/(H-\mu),H\}$ with the same mean approach it as $H$ increases without bound. These are sharp bounds under the stated moment and support assumptions alone.

| λ | Leading shift range, kHz, rounded | Width, Hz | Upper bound on static E1 tail ≥19.65 MeV, fm³ |
|---|---|---|---|
| 1 | 18.99163 to 20.28330 | 1292 | 0.04026 |
| 1.5 | 17.88323 to 20.28330 | 2400 | 0.10178 |
| 2 | 17.31278 to 20.28330 | 2971 | 0.13180 |

All admit 19.26 kHz. At λ = 1.5 the lower and upper one-width input cases for $a$ yield 17.334–19.608 and 18.435–20.948 kHz respectively. These are sensitivity examples. For edge $T>\mu$, the tail fraction is bounded by the smallest of $\tau/T^2$, $(\mu-g)/(T-g)$ and $V/[V+(T-\mu)^2]$. These follow from Markov applied to $E^2$, $E-g$ and $(E-x)^2$ with $x=\mu-V/(T-\mu)$. The last bound is attainable at $x,T$ when $x\ge g$. This fails for λ = 2, where the shifted mean bound is stronger. The measured total Baldin tail and the E1 tail are distinct quantities.

## Experimental discriminator

For λ = 1.5 compare the lower witness with $H=40$ MeV in the upper construction. They differ by 1660.56 Hz. The code reconstructs each $dS_i=P_i E_i a/C$ and checks all three moments to absolute error below $10^{-30}$ in the chosen units. At transfer $w=1$ MeV the scalar E1 response $a\int [1-(w/E)^2]^{-1}dP$ differs by 0.091015 fm³.

**Exploratory control.** Even assigning the entire published 0.012 fm³ high component to a shared E1 line at 40 MeV, the remaining conditional mean and variance permit the following pairs. Weights refer to $P$ with the shared line carrying 0.0188383. Calculations use unrounded values.

| Lower two energies, MeV | Corresponding weights | Shift, kHz | 1 MeV response, fm³ |
|---|---|---|---|
| 2.6000, 10.6794 | 0.668588, 0.312574 | 18.58766 | 0.71271 |
| 4.1105, 18.5000 | 0.908654, 0.072508 | 19.21797 | 0.67355 |

These discrete witnesses match the summaries only. The measured differential breakup data could already exclude them. A direct next test is to unfold E1-resolved strength with bin covariance and compare the inverse-energy-weighted fraction below 3.5 MeV, predicted here as 0.669 versus zero. A second test would extract the subthreshold E1 response from angle-dependent Compton scattering with elastic Born terms, magnetic response and recoil independently controlled. No sensitivity claim is made. The [measured D–H 1S–2S isotope shift](https://doi.org/10.1103/PhysRevLett.104.233001) has a 15 Hz experimental uncertainty for the **total**. Interpreting it requires independent radii, proton structure, QED, recoil and higher nuclear terms. Reusing a radius extracted from that shift would be circular.

**Emergence and scope.** Laboratory photon energies, reduced masses and $h$ set durations here. Charge calibration, scattering geometry and $\hbar c$ set lengths. Order counts alone supply neither. A fundamental metric reproducing the same records is allowed. These tests connect a nuclear response to clocks, measurement and electromagnetic normalization using established spectral physics. They do not determine the strong coupling, the nuclear Hamiltonian or a universal metric.
