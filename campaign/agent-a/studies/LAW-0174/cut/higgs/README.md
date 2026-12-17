# A fitted Higgs curvature coupling meets the scalaron

**VERIFIED algebra.** [B #381](https://github.com/prabhatg/no-time-physics/pull/381) recovers the two free-field matches already in [LAW-0173](../../../LAW-0173/ledger.log). In Lorentzian signature −+++, $R_{\rm dS}=12H^2$, write the gravitational term as $(M^2-\xi h^2)R/2$, where $h^2=2\mathcal H^\dagger\mathcal H$. Conformal coupling is +1/6. The heat prescription gives $M_{\rm ind}^2\ell^2=(W_0-24\xi)/(24\pi)$ with $W_0=1$ or 4. At $\ell=1/M$ the solutions are −3.099926 or −2.974926. We supplied the target to fix ξ. No order computation of this parameter is implied.

**REFUTED in the stated inflationary benchmark.** Growth of the Planck coefficient with h checks the sign of the tensor kinetic term. It does not ensure a stable Higgs. With positive R and negative ξ the curvature mass squared is negative. The fitted coupling drives the field away from the assumed small-Higgs scalaron branch. A separate stability mechanism would be needed.

## One-loop transfer

**CONDITIONAL.** Identify the regulator fit with an MS-bar coupling at $\Lambda=\sqrt{4\pi}\,M$ by convention. Take $M=2.435\times10^{18}$ GeV and also test Λ=M. This is an illustrative identification of two different prescriptions. A power-sensitive, finite gravitational threshold is not a logarithmic running observable. Loop-level matching across gravity or any heavy threshold is uncomputed, especially above M. The sterile comparison assumes three extra light Weyl fields with negligible Yukawa interactions.

**VERIFIED within the stated ODE.** Use the top-only one-loop SM beta functions, with quartic $\lambda h^4/4$, ordinary hypercharge $g'$ and derivative with respect to $\ln\mu$. See [Buttazzo et al.](https://arxiv.org/abs/1307.3536) for gauge, Yukawa and quartic evolution, converting the GUT normalization and log scale, and [Herranen et al., Eqs. 7–8](https://arxiv.org/abs/1407.3141) for the external curved-space coupling. Set
$$
I(\mu)=\int_{\mu_0}^{\mu}\frac{12\lambda+6y_t^2-\tfrac32g'^2-\tfrac92g^2}{16\pi^2}\,d\ln\mu',\quad
\xi(\mu)=\tfrac16+[\xi(\Lambda)-\tfrac16] e^{I(\mu)-I(\Lambda)} .
$$
Use the [Martin benchmark, Eqs. 3.1–3.6](https://arxiv.org/abs/1503.03782) at $\mu_0=173.34$ GeV. These inputs predate the study and are a reproducible example. No new experimental fit. At the main cutoff $e^{I(\Lambda)}=1.1059844$. A separate backward integration evolving ξ directly agrees within $10^{-7}$. The gauge running also agrees with its closed form. Integration agreement checks numerics with common beta functions. The conformal value is fixed for this truncation. The flow does not select either negative value.

| **CONDITIONAL** input | ξ at cutoff | ξ at 173.34 GeV | ξ at $\sqrt{R_J}$ | $m_h^2/H_E^2$ for the inflation perturbation | growing exponent |
|---|---:|---:|---:|---:|---:|
| SM, main cutoff | −3.09993 | −2.78689 | −3.26272 | −39.69 | 4.969 |
| SM and three steriles | −2.97493 | −2.67387 | −3.13149 | −38.09 | 4.845 |
| SM, cutoff M | −3.09993 | −2.76602 | −3.23848 | −39.39 | 4.946 |

**CONDITIONAL precision.** [All twelve cases](rg.log) include ±1% top Yukawa stress tests. In these one-loop trajectories λ first crosses zero between $1.54\times10^7$ and $1.07\times10^9$ GeV, central $8.90\times10^7$. The running-coupling zero is not a physical vacuum decay scale. Matching, higher loops, gravitational corrections, gauge-invariant stability criteria and the top input matter. At the curvature scale the central λ is −.03225, with both variations also negative. The linear curvature instability near zero does not depend on λ being negative.

## Stability is a second measurement

**CONDITIONAL derivation.** Add the Jordan-frame term $M^2R_J^2/(12m_s^2)$. Write the auxiliary conformal factor as $Y=1-\xi h^2/M^2+R_J/(3m_s^2)$ on the auxiliary equation of motion. In the Einstein frame the kinetic factor of h is $1/Y$ and
$$
U=\tfrac34 m_s^2 M^2(1-Y^{-1}+\xi h^2/(M^2Y))^2+V_H/Y^2 .
$$
Linearize the h coordinate at zero, ignore the tiny electroweak mass and neglect radiative terms except using the running couplings. With forward Einstein e-fold s,
$$
h''+(3-\epsilon_H-\partial_s\ln Y)h'+\frac{3\xi m_s^2(1-Y^{-1})}{H_E^2}h=0 .
$$
Use $H_E^2\simeq m_s^2(1-Y^{-1})^2/4$, $\partial_s\ln Y\simeq-4/[3(Y-1)]$, $\epsilon_H\simeq4/[3(Y-1)^2]$. The [earlier scalaron pivot](../../../LAW-0173/pivot.py) has $Y=74.1405854865$, $m_s=3.17269660190\times10^{13}$ GeV, $H_E=1.56495181088\times10^{13}$ GeV. Evaluate ξ at $\sqrt{R_J}=4.70\times10^{14}$ GeV. Taking $\mu=H_E$ as an alternative yields −3.30502 instead of −3.26272. The table uses the coefficient of h in this coordinate equation, not an exact covariant isocurvature eigenvalue. Its positive growth exponent is the larger characteristic root holding slow background coefficients fixed. The unstable solution grows by approximately $e^{4.969}$ in one e-fold while linearization holds. A further positive contribution of at least $39.69H_E^2$ is required just to neutralize the central mass at that epoch. Full nonlinear evolution, initial state and decay probability are unresolved. Compare [the Starobinsky vacuum survival calculation](https://arxiv.org/abs/2207.00696), which finds a positive lower bound near .1 under its assumptions. Its bubble statistics cannot simply be extrapolated to a strongly tachyonic regime.

**VERIFIED sign check.** Conventional [large-coupling Higgs inflation, Eq. 3](https://arxiv.org/abs/0710.3755) uses $1+\xi_{\rm HI}h^2/M^2$. Thus $\xi_{\rm HI}=-\xi$ in our convention. The fitted value is on the positive-$\xi_{\rm HI}$ side. The usual smooth quartic plateau normalization $\xi_{\rm HI}\sim49000\sqrt{\lambda}$ needs a much larger magnitude for positive λ near .1. The assumed running here does not furnish that positive plateau. The sign by itself excludes neither all Higgs inflation nor all modified scalaron histories.

**CONDITIONAL present-day check.** At $v=246.647$ GeV and ξ evaluated at $\mu_0$, the tensor coefficient shifts fractionally by $-\xi v^2/M^2=2.86\times10^{-32}$. The gravitational mixing contribution alone for universal external masses gives short-distance force ratio $2\xi^2v^2/(M^2-\xi v^2+6\xi^2v^2)=1.59\times10^{-31}$, further multiplied by $(1+m_hr)e^{-m_hr}$ for nonrelativistic probes. A 125.09 GeV Higgs has range $1.58\times10^{-18}$ m. Ordinary Higgs Yukawas give separate direct interactions. Neither treating h as massless today nor attributing the whole Planck mass to its classical vacuum expectation value is valid here. The cosmological instability tests a different physical regime.

**VERIFIED replay.** [Design](protocol.md) hashed before scoring, [code](rg.py) and [log](rg.log). Run bash replay.sh here using the parent packages. Seven Z3 exclusions check algebraic signs and bounds conditional on their hypotheses. Arb encloses the UV values. ODE scores are floating-point and no solver certifies the UV theory or cosmology.
