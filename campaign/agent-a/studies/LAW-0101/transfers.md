# Clocks, gauge dynamics, thermal production and growth

The first two experiments separately challenge the boundary identity. The last two share a numerical particle distribution. No identification of a lattice length with the cosmological scale is assumed.

## Two clocks in a constrained gauge system

Use the dimensionless equation $(p_q+H)\Psi=0$ on the real line, so $i\partial_q\Psi=H\Psi$. The boundary reading q is a supplied parameter with a conjugate degree of freedom. It is distinct from both the proper time of the cosmology and the two internal clocks. A constant d in H multiplies every conditional wavefunction by $e^{-idq}$. This invariance needs no mass degeneracy. On a circle, only eigenvalues with $e^{-2\pi i(E+d)}=e^{2\pi i\theta}$ survive a fixed characteristic. That restriction need not be satisfied by this finite H.

[Code](relational.py) · [Raw readings](clock.csv) · [Refinement](relational.log)

A mobile unit charge on twelve sites has a fixed opposite charge at zero. At position x the link fields are $E_j=k-\mathbf1_{j<x}$ for integer k. Their divergence is $\delta_{jx}-\delta_{j0}$. One forward hop lowers only its crossed link. At the seam this also lowers k. Truncate $|k|\le L$ with no wrap of the electric field. Let D be the first difference on nine uniformly spaced z levels in [−1,1] and T the allowed forward hop. Use the following Hamiltonian with clock occupations taking values 0 or 1.

$$
H=.31D^\dagger D+.65z^2-.81e^{-.32 z}(T+T^\dagger)
+.105(1+\delta)e^{.62z}\sum_j E_j^2
+.8e^{.25z}n_A+1.17e^{-.1z}(1+.08E_0^2)n_B .
$$

The inertia, hopping, field stiffness and two clock gaps are supplied. They couple matter to a finite geometry coordinate and let both clocks act back on it. Initialize at x=k=0 with amplitudes $\exp[-z^2/(4\times .28^2)]$ and both clocks along plus x. Measure plus x and minus y ports on independent copies, the two reduced visibilities, charge return and transport to sites 4 through 8. At L=2 the full 2,160-dimensional sparse propagator and separate branch diagonalizations agree to $2.5\times10^{-14}$ in state norm after removing the phase. Energy drift is below $5\times10^{-14}$. All allowed hops satisfy the discrete Gauss law.

The initial L=1 cutoff changes readings by as much as .112. Increasing L from 2 to 3 moves them by at most .000073, and from 4 to 5 by less than $10^{-14}$. The final table uses L=5. Uniform d=0,.37,7 changes no conditional probability within $9\times10^{-15}$. In contrast, a 25% change of electric stiffness moves clock A's minus y probability by as much as .02546, clock B's plus x probability by .01393 and the far charge probability by .11361 on the six sampled q readings. Calibration of the gaps and the preparation and readout pulses remain independent inputs.

### Condition on a material record

An [exploratory calculation](memory.py) averages q uniformly on [0,13] at L=2 with a plus-x outcome of A. For distinct orthogonal q records, the conditional probability that B reads plus x is .498602 for every d. The corresponding far probability is .231497. To compare different q values coherently, provide an external constant-phase projection on the history register. Give the remaining pointer states overlap $\exp[-(q-q')^2/(2\sigma^2)]$. Evaluate the two-variable integrals with the phase $\exp[-id(q-q')]$ and divide by the probability of **both** selection and A.

| d | Probability of selection and A, infinite width | B given selection and A | Far given selection and A |
|---:|---:|---:|---:|
| 0 | .05394 | .51420 | .20858 |
| .37 | .04928 | .38511 | .19690 |
| 7 | .0001096 | .90165 | .02659 |

The large conditional effect at 7 costs almost all runs. The diagonal control traces over a durable record. The coherent test physically assumes a different measurement and a fixed phase standard across q. It is not the zero-width limit of the acceptance rate of the latter. Transforming the standard with the system cancels the apparent shift. [All widths](memory.csv) agree under 192 versus 320 node quadrature within $1.6\times10^{-14}$ at this flux cutoff.

## Fluctuating gauge fields and a local response

[Gauge implementation](gauge.cpp) · [Chain means](chains.csv) · [Blocks](blocks.csv) · [Diagnostic log](gauge.log)

On a periodic four-dimensional grid of side four take site radii $a_i=1\pm.1$ with equal binary measure. Write $H_i$ for normalized scalar orientation in SU(2) and $U_{ij}$ for link matrices. The Euclidean action is

$$
-1.45\sum_\square\tfrac12\operatorname{ReTr}U_\square
-.45\sum_{ij}a_i a_j\tfrac12\operatorname{ReTr}(H_i^\dagger U_{ij} H_j)
+.06J+d\sum_i a_i^4 ,
$$

where J counts unequal positive bonds. Use unitary gauge $H_i=1$ and integrate the links with a Haar-symmetric Metropolis proposal. The scalar radial measure is an assumption. This is an interacting lattice regulator with neither chiral fermions nor a derived metric action. It replaces the fixed links of LAW-0100 to test whether the volume argument survives the gauge integral.

Use free sites, a soft penalty $.04(n_+-128)^2$, and strict paired exchanges preserving 128 upper radii. Four seeds per case alternate cold and hot links. Each sweep proposes 1,024 link rotations and 256 site updates, with equal-site exchange attempts counted as unchanged. Discard 400 and retain 1,600 sweeps per chain, totaling 19,200 retained configurations. Gauge changes and explicit full-action differences agree with the local code within $10^{-8}$. The link acceptance is around .574. Reweight each chain at $d=\pm .045$ and separately by a penalty of .2 per upper site on the first temporal slice. The smallest importance-weight effective fraction is .423. This diagnostic does not correct chain autocorrelations.

| Ensemble | Mean volume change between offsets | Slice response to local penalty | Response of remaining sites |
|---|---:|---:|---:|
| Free | −5.051 ± .147 | −3.897 ± .077 | −.274 ± .185 |
| Soft | −.645 ± .009 | −2.925 ± .100 | +2.415 ± .105 |
| Fixed | 0 exactly | −2.924 ± .069 | +2.924 ± .069 |

Errors are standard errors of four chain estimates. [The log](gauge.log) also includes 100-sweep block estimates, hot and cold differences, and split-run drift. They do not bound common initialization or discretization effects. In a positive measure the derivative of mean V is minus its variance. At fixed total the slice count X and complement Y obey $\mathrm{Cov}(X,Y)=-\mathrm{Var}(X)$. The measured covariance is −14.529 ± .389. The shift-invariant result is an identity tested by dependent reweighting of the same configurations, not independent evidence for fixed cosmic volume. The local signal and its compensation are [additional checks](moments.log).

## Thermal crossover with the inherited portal

The previous instantaneous 40 GeV initial state never crosses the electroweak transition. Replaying its fixed-mass approximation gives $\omega_s=0.120000$ by calibration. Use the inherited $v=246.22$ GeV, $m_h=125.2$ GeV, $N=80$, $\lambda=5.3641184\times10^{-11}$ and $m_s=\sqrt{\lambda/2}v=1.27514$ MeV unchanged in all new histories. The cold density parameter is $\omega_s=\Omega_s h_0^2$, with $h_0=.674$. [Planck's cold matter value](https://arxiv.org/pdf/1807.06209#page=16) .1200 ± .0012 is a model-dependent calibration. The [electroweak lattice crossover](https://arxiv.org/abs/1508.07161) gives a reference 159.5 ± 1.5 GeV. We assign this scale to the origin curvature of a smoothed radial model. This is a phenomenological surrogate for the crossover, without reproducing the lattice susceptibility definition.

Let $j=.01m_h^2$, $\lambda_H=(m_h^2-j)/(2v^2)$, $b(T)=(\lambda_Hv^2-j)(T/T_c)^2\exp[(60/T_c)^2-(60/T)^2]$ in GeV units. Take

$$
F=\frac{\lambda_H}4(\phi^2-v^2)^2+\frac j2(\phi-v)^2
+\frac{b(T)}2\phi^2-\frac{\pi^2}{90}T^4\left(86.25+20.5\frac{T^4}{T_c^4+T^4}\right).
$$

The smoothing term and bath interpolation are inputs. The free energy is written for a radial coordinate. It does not specify a gauge-invariant microscopic origin for its linear term. Evolve the homogeneous overdamped field from its initial positive minimum. Use $P=-F$, $s=-F_T$, $\rho=F+Ts$ and $3M_P^2 H^2=\rho$. The equations

$$
\gamma T\dot\phi=-F_\phi,\qquad
\dot\rho=-3H(\rho+P),\qquad
\frac{d(sa^3)}{dt}=a^3\gamma\dot\phi^2
$$

give the production history. The third equation follows from the first two. Solve implicitly on a cooling grid ending at 2 GeV. The initial trapezoidal energy discretization gave a spurious negative entropy drift of .000166 at 2,048 intervals for the 500 GeV start. This falls by four on doubling resolution. [Raw diagnostics](raw.csv) are retained. The adopted integrator uses the equivalent positive entropy form with implicit relaxation and midpoint H. At γ=1 the microscopic relaxation is so fast that the solution agrees with equilibrium to numerical precision. An exaggerated γ=$10^{13}$ changes final comoving entropy by +.000188 and lowers the hot density from .255273 to .255106. This case tests sensitivity and is not an estimate of a physical friction coefficient.

For a bath excitation of mass $M=\sqrt{F_{\phi\phi}}$ use the inherited decay width with v replaced by φ and Higgs mass by M. Write $x=M/T$, $y=p/T$ at production. In the relativistic daughter approximation the differential number injected per volume and time is

$$
\frac{dC_{\rm dec}}{dy}=\frac{\Gamma M T^2}{\pi^2}
\exp[-y-x^2/(4y)].
$$

Its y integral uses $x K_1(x)$. Above the crossover include a second, massless symmetric-phase contact approximation with $C_{\rm coll}=4N\lambda^2 T^4/(256\pi^5)$ and normalized spectrum $y e^{-y}$. The four scalar components each have an identical-particle initial factor 1/2 and two daughters. Integrate $C\,a^3\,d\ln a/H$ divided by final comoving entropy. Redshift y by $aT/(a_f T_f)$ to the common final coordinate q. Omitting contact production gives the separate decay column. This piecewise approximation ignores thermal widths, coherent scattering interference, detailed plasma kinetics and backreaction. See [relativistic freeze-in](https://arxiv.org/abs/1908.05491).

| Initial GeV | Decay density | Contact density | Total | Mean q |
|---:|---:|---:|---:|---:|
| 40 | .122941 | 0 | .122941 | 3.2434 |
| 80 | .232406 | 0 | .232406 | 2.6771 |
| 200 | .254996 | .000087 | .255083 | 2.5623 |
| 500 | .254997 | .000276 | .255273 | 2.5618 |

[All histories](history.csv) · [Table of controls](thermal.csv) · [Momentum shells](bins.csv). The peak on the fine momentum nodes stays below .000015 and final energy fraction below .000003. The massless contact approximation gives an infrared occupation growing as the inverse momentum, so the sampled maximum is not a uniform bound. Thermal screening, finite masses and Bose enhancement would be needed to resolve this tail. The largest hot density shift on varying the smoothing term or crossover scale is .00051. The 500 GeV case exceeds the adopted cold density by a factor 2.13 even without contact production. This disfavors this combination of coupling, mass, cosmic history and assumed relic stability. It gives no model-independent bound on reheating. Greater uncertainty than the calibration error comes from the thermal model. Both earlier neutrino minima remain failed controls. A common rescaling by φ multiplies Dirac masses, leaving the inherited electron fractions .76793 and .0000508 unchanged, outside [NuFIT's interval](https://arxiv.org/pdf/2410.05380#page=8). No new flavor fit was attempted.

## Linear response with the same particles

Pass all 224 shells per preparation into [the late expansion solver](growth.py). Use $p_i=q_i T_0 (3.91/86.25)^{1/3}/a$ with $T_0=2.34865\times10^{-13}$ GeV. The inherited flat cell has reference Hubble unit 67.4 km/s/Mpc, baryon density .0224 and radiation .0000418 in physical density units. Each shell contributes energy $\sqrt{p_i^2+m_s^2}$ and pressure $p_i^2/(3\sqrt{p_i^2+m_s^2})$ times its diluted number. With $E=H/H_{\rm ref}$ and densities in reference critical units, $E^2=\rho+l$. Starting at $10^{-8}$ solve for the endpoint A and l from

$$
\int^{A} a^2 da/E=.25,\qquad l+\frac{\int^{A} a^2(\rho-3P) da/E}{4\times .25}=1.
$$

The one-constraint comparison instead takes the new 40 GeV value $l=.70367806$ for all cases and determines only A. This shared l is additional input. The last column below is independent of any extrapolation to a present observer.

Use subhorizon linear dust growth with smooth radiation and negligible particle pressure. Set D and its derivative in $\ln a$ both to .02 at $a=.02$. For periodic perturbations with zero spatial mean the volume and integrated curvature constraints receive no linear contribution from a finite Fourier mode on the stipulated slices. No new local scalar degree of freedom appears in this model. Assuming conserved matter and the Einstein equations, the growth equation with primes in $\ln a$ is

$$
D''+(2+E'/E)D'-\frac{3\Omega_m}{2a^3 E^2}D=0 .
$$

| Initial GeV | Constraints | l | D at .8 | D′/D | Proper duration | Comoving null range |
|---:|---:|---:|---:|---:|---:|---:|
| 40 | Either | .70368 | .68528 | .65976 | .73067 | 2.47767 |
| 80 | Two | .55265 | .73777 | .79921 | .59015 | 1.93726 |
| 80 | One | .70368 | .72486 | .76144 | .58051 | 1.92108 |
| 200 | Two | .52412 | .74446 | .81896 | .57017 | 1.86426 |
| 200 | One | .70368 | .72983 | .77524 | .55956 | 1.84678 |
| 500 | Two | .52389 | .74452 | .81912 | .57001 | 1.86369 |
| 500 | One | .70368 | .72987 | .77535 | .55956 | 1.84620 |

[Endpoints](growth.csv) · [Growth histories](series.csv) · [GR audit](growth.log). The clock integrates $da/(aE)$, and the light path $da/(a^2 E)$, over .02 to .8. The maximum estimated $kv/(aH)$ at the initial growth slice is below .000002 at $k=.1$ per Mpc. A second calculation uses $d(a^3 E\,dD/da)/da=3\Omega_m D/(2a^2 E)$ with the independently evaluated cold GR background. The worst relative difference is below $1.1\times10^{-11}$. A matter-only test gives $D=a$. Equality with matched GR is expected and does not validate the dust approximation. This is neither a radiation-era Boltzmann transfer calculation nor a prediction of a measured fluctuation normalization. A comparison across different initial temperatures would require a reason to hold the same boundary data fixed across histories. No such pair of universes is observed.
