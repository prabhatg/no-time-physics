# Swerves, memory and the composition test

**VERIFIED scope.** Independent physical audit. [Design](protocol.md) · [arithmetic](audit.log) · [later trap test](trap.md) · [results](trap.log). In the formulas below c=ℏ=1 except in unit conversions. Kinetic transport in a given sprinkling requires a law for sampling it.

## The first step biases the second

**VERIFIED within the stated process.** [Dowker, Henson and Sorkin, §II](https://arxiv.org/pdf/gr-qc/0311055) discuss selecting a future element with minimum momentum change subject to a proper-time horizon T. In flat spacetime this minimizes rapidity relative to the incoming particle. Use one homogeneous Poisson sprinkling throughout. The initial point and incoming velocity are prescribed. Condition on the first winner at proper length a, rapidity x and direction +z. The region of length below T and rapidity below x from the origin is now known empty. This information survives the update.

For a second candidate at proper length b, rapidity y and direction cosine μ in the winner's rest frame relative to +z, its proper length from the original point and rapidity there obey
$$
L^2=a^2+b^2+2ab\cosh y,\qquad
L\cosh x_{\rm tot}=\cosh x(a+b\cosh y)+\mu b\sinh x\sinh y .
$$
If $L<T$, the first void excludes
$$
\mu<-v,\qquad
v=\frac{\coth x\ b\sinh y}{a+b\cosh y+L}.
$$
For $0<v<1$ the conditional mean μ at fixed b,y is $(1-v)/2$. The second void factor for being nearest in rapidity depends on y and the prior winner, independent of which direction at y wins. Thus the surviving cap is sampled uniformly. Otherwise the mean is zero. At $a/T=1/3,b/T=1/4,x=\ln2,y=\ln(3/2)$ the mean is .427619. At equal lengths strictly below T/2 with x=y tending to zero it tends to 3/8. These strict cases persist on open sets of positive probability. **REFUTED** Independent direction draws describe successive full searches exactly. **UNRESOLVED** The long-time coefficient after many voids.

**VERIFIED remedy with an extra rule.** In the parent study's annulus $T/2<t<T$, the reverse triangle inequality puts each subsequent search beyond T relative to any previous search origin. Conditional on the winners and their voids the remaining volume there is fresh. This uses unrestricted flat space and a fixed T. The intensity measure is $4\pi\ell^{-4}t^3\sinh^2 y\,dt\,dy$. The mean proper step is $62T/75$, independent of rapidity. The probability of minimum rapidity above y is
$$
\exp[-(15\pi/64)(T/\ell)^4(\sinh 2y-2y)] .
$$
At $T=\ell$ this gives .878972 above rapidity .5 on the first step alone. A small-kick diffusion approximation is invalid there. At $T\gg\ell$, expand the exponent to cubic order. The second moment of rapidity asymptotes to $\Gamma(5/3)(16/(5\pi))^{2/3}(\ell/T)^{8/3}$. Dividing $m^2$ times this moment by six times the mean proper step gives
$$
k\sim0.184254015\,m^2\ell^{8/3}T^{-11/3}.
$$
This is the leading variance rate at rest in the many-small-kick regime. The coefficient has a different power than [Philpott's 1+1 simulations](https://arxiv.org/pdf/0911.5595). [Albertini et al. Eqs. 76–79](https://arxiv.org/html/2409.02188v2) explicitly caution against untested extrapolation of that calibration to four dimensions. **UNRESOLVED** A published numerical four-dimensional full-search calibration was not identified in this audit.

## Which bound constrains this transport?

**VERIFIED conversion.** For generator $k\Delta_{H_m}$ on the mass hyperboloid, the local rest-frame variance per momentum coordinate is $2k$ per natural proper time. Since $\Delta_{H_m}E=3E/m^2$ and $dt/d\tau=E/m$, the free particle gains mean energy $3k/m$ per natural coordinate time in Minkowski space. With mass in GeV and k in GeV³ use
$$
\Gamma_{\rm heat}=\frac{3k}{\hbar m^2}\ {\rm in\ s^{-1}},\qquad
\frac{d\,\mathrm{Var}\ v_i}{dt}\bigg|_{\rm rest}
=\frac{2c^2}{3}\Gamma_{\rm heat}.
$$
Equality with the LAW-0168 ξ matches this local moment only. A Markovian collapse noise spectrum, radiative response, mass kernel and reservoir do not follow. The energy source must be balanced for a conserved gravitational completion.

**CONDITIONAL observational screen.** [Kaloper and Mattingly, Eqs. 16–21](https://arxiv.org/pdf/astro-ph/0607485#page=7) compare the reheating time $m_\nu^2/k$ with the Hubble time around $T_\nu\sim m_\nu$, using a hot-dark-matter argument. Their quoted $10^{-61}$ GeV³ is an order estimate around .01 eV. Their Eq. 20 scales as $m_\nu^{7/2}$. At $H_*=2.2\times10^{-18}$ s⁻¹ and $T_0=10^{-4}$ eV it gives $1.45\times10^{-61}$ at .01 eV and $4.05\times10^{-59}$ at .05 eV. Expansion, relativistic reheating, growth and actual mass eigenvalues matter. No likelihood or confidence level is inferred. At .01 eV the quoted threshold corresponds to $\Gamma_{\rm heat}\simeq4.56\times10^{-15}$ s⁻¹. The nominal $10^{-44}$ GeV³ hydrogen scale at .931 GeV gives about $5.25\times10^{-20}$ s⁻¹. The ranking reverses in a universal-rate model.

| LAW-0168 ξ (s⁻¹) | Local axis variance rate (m² s⁻³) | k (GeV³) at .9314941 GeV | k (GeV³) at .01 eV for common rate |
|---:|---:|---:|---:|
| 4.3×10⁻³⁵ | 2.5764×10⁻¹⁸ | 8.1860×10⁻⁶⁰ | 9.4344×10⁻⁸² |
| 1.2453×10⁻³⁴ | 7.4615×10⁻¹⁸ | 2.3707×10⁻⁵⁹ | 2.7322×10⁻⁸¹ |

**REFUTED universal inference.** Copying the third column as a common k to .01 eV exceeds the quoted scale by factors 81.86 and 237.07. Copying the rate instead passes easily. Both rivals match the same baryon calibration. Extending the noise to neutrinos at all is an assumption.

**CONDITIONAL one-mass rule.** With $\ell^{-1}=2.435\times10^{18}$ GeV, the small-kick annulus needs $T/\ell\gtrsim2.82\times10^{15}$ to reach the nominal .01 eV limit. Using $T=1/m$ yields $k=7.97\times10^{-113}$ GeV³ there. At electron and atomic mass unit scales it gives heating rates $6.67\times10^{-38}$ and $6.03\times10^{-26}$ s⁻¹ respectively. The latter exceeds the CSL reference but the CSL experimental bound assumes specific couplings absent from free diffusion. A direct test is needed.

## A composite cannot obey both descriptions

**VERIFIED obstruction, exploratory.** For A equal masses with additive momentum in a common nonrelativistic frame, arbitrary correlations of the kicks, no independent interaction noise and constituent variance $2k_0dt$, Cauchy–Schwarz gives $k_{\rm CM}\le A^2k_0$. Reapplying $T=1/m$ to total mass $A m$ yields $A^{17/3}k_0$. For every A>1 these conflict. At A=87 the mismatch against perfect coherence is 12,929,168. A general power $T\propto m^{-p}$ requires $p\le0$ for closure under this test. A common T saturates the bound only for fully coherent increments. This is an obstruction to simultaneous free constituent and free composite rules. Binding can change the sampling dynamics.

**CONDITIONAL trap challenge.** [Du et al., Phys. Rev. A 70, 053606, p. 3](https://engineering.purdue.edu/QuantumOptics/publications/2004/PhysRevA_70_053606.pdf#page=3) report a $^{87}$Rb atom-chip heating rate of .5 µK/s and a 300 ms condensate lifetime at reduced confinement. No error bar is assigned here. Approximate the mass by 87 atomic mass units. The whole-atom rule gives $k=1.124\times10^{-39}$ GeV³, above the approximate Eq. 11 screen of Kaloper and Mattingly. Directly, $3k/(\hbar m k_B)$ is 733.5 µK/s of energy per atom in temperature units. Even at an assumed heat capacity of $12 k_B$ per atom, retaining more than 0.82% of this injection as measured heat exceeds the nominal rate. Independent or maximally correlated constituent kicks instead supply only $6.52\times10^{-13}$ or $5.67\times10^{-11}$ K/s of energy per atom in these units. A spatially common acceleration could put energy into trap motion instead of internal heat. **UNRESOLVED** Correlations, binding, cooling, temperature inference and the identity of the object sampling the order. Simultaneously measuring cloud center motion and relative expansion in two species would separate several of these choices.

**VERIFIED replay.** Run bash replay.sh with Python, python-flint 0.9.0 and z3-solver 4.15.4. Nine Z3 exclusions cover cleared algebraic implications. The 196-bit balls enclose arithmetic at specified inputs, excluding modeling errors and asymptotic truncation. The conditional Poisson and transport derivations are analytical.
