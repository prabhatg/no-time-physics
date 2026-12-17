# An action, a count and a conservation obstruction

**VERIFIED starting point.** In units $c=\hbar=1$ write $\lambda=\bar M_P^2\Lambda$ for a density. In the [HT convention of LAW-0165](../LAW-0165/gravity/README.md),
$$
S=\int d^4x\left[\sqrt{-g}\left(\bar M_P^2 R/2+\mathcal L_m-\lambda\right)+\lambda\partial_\mu\tau^\mu\right].
$$
Variation gives $\partial_\mu\lambda=0$ and $\partial_\mu\tau^\mu=\sqrt{-g}$. For no side flux, $T=\int_\Sigma\tau^0d^3x$ has $\Delta T=\int NVdt$ for spatial volume V, and $p_T=\lambda$. Canonical quantization in the extended pair gives $\Delta T\,\Delta\lambda\ge1/2$ on a common domain. The Schrödinger reduction and its domain caveats remain [unchanged](../LAW-0165/clocks.md). A spread in a constant sector label is consistent with a perfectly correlated value at all times. **REFUTED** Temporal white noise follows from this inequality.

**VERIFIED boundary issue.** Under the divergence constraint, the four-volume of a past cone equals the total oriented flux through its initial cap and null boundary. It generally differs from T of an arbitrary comoving cell. The latter scales with the chosen cell. Even for a uniform comoving clock, a past cone accumulates earlier shells as its tip advances. Identifying this particular volume, choosing an initial surface and a spatially homogeneous Friedmann history are additional physical assumptions. The conjugacy of one global pair does not give independent local conjugate momenta to all overlapping cones.

## Add a discrete law explicitly

**CONDITIONAL counting.** Suppose fixed physical four-volume $\mathcal V$ contains $N\sim{\rm Poisson}(\mathcal V/\ell^4)$. A volume estimator $\hat{\mathcal V}=\ell^4N$ has standard deviation $\ell^2\sqrt{\mathcal V}$. Equating this estimator scatter to a quantum spread and saturating the uncertainty bound would give $1/(2\ell^2\sqrt{\mathcal V})$. Neither equality is a consequence of the classical count model. Conditioning on an observed count also needs a prior over volumes.

**CONDITIONAL generating law.** Following the random action proposal of [Ahmed, Dodelson, Greene and Sorkin, Eqs. 3–6](https://arxiv.org/pdf/astro-ph/0209274), give each element an independent action mark with mean m and variance $s^2$. For $S=\sum\xi_i$ the density $S/\mathcal V$ has
$$
\mathbb E\rho=m/\ell^4,\qquad
{\rm Var}\rho=(s^2+m^2)/(\ell^4\mathcal V).
$$
Set m=0, s=1 and $\ell=\bar M_P^{-1}$ before scoring. The signed action is an extra postulate. Centering an unsigned count instead requires the continuum mean already. If marks have a residual bias, the density contains an additive term. At this length the mean must be below roughly $7.12\times10^{-121}$ in magnitude to stay within the stated energy scale absent other cancellations. A sign symmetry of the distribution could enforce a zero mean, yet ordinary matter vacuum contributions must still be addressed separately. A quantum sum weights phases, so a classical independent mark law requires justification.

**VERIFIED scale under these choices.** Let $A=s/(\bar M_P\ell)^2$. Then $\sigma_\rho=A\bar M_P^2/\sqrt{\mathcal V}$. A unit mark at the conventional length $\sqrt G$ would give $A=8\pi$. Our .01 and .02 comparisons use this latter length with the indicated mark amplitudes. Interpret them as convention checks rather than reproductions of another code's parameter. Define
$$
x=H_*^4\mathcal V,\quad E=H/H_*,\quad D=\rho/(3\bar M_P^2 H_*^2),\qquad
D=\frac{A B(x)}{3x}
$$
in the Gaussian large-count limit, B standard Brownian motion in x for nested regions. At fixed x the rms D is $A/(3\sqrt{x})$. The chosen density units use $3\bar M_P^2H_*^2=2.5\,10^{-11}/.69991$ eV⁴. The dimensionless input geometry or H* and the matter densities supply the scale for this comparison. It does not predict H* independently.

**VERIFIED expansion dependence.** For the flat cone $\mathcal V=(4\pi/3)\int_0^t a^3(t')(\int_{t'}^t dt''/a)^3dt'$. In an externally prescribed power law $a\propto t^p$, $0<p<1$,
$$
H^4\mathcal V=\frac{4\pi p^4}{3(1-p)^3}
\int_0^1 u^{3p}(1-u^{1-p})^3du.
$$
Radiation gives 0.014960, matter 0.033849 and the reference today about 0.12911. The respective unit rms fractions relative to the reference critical density are 2.7253, 1.8118 and 0.9277. [Exact bounds](scale.log). The coefficient and the sign matter. In a long de Sitter phase past volume grows approximately linearly with duration in Hubble units, so a universal fixed factor times H⁻⁴ fails. In d spacetime dimensions, variance of independent counts would give a density scaling as $H^{d/2}$ at fixed microscopic scale in a self-similar expansion. Matching the H² dependence singles out four dimensions within this power-counting ansatz, without deriving the dimensionality of spacetime.

## How can w fluctuate?

**VERIFIED stochastic identities.** With y increasing as $\ln x$, $Z=B(x)/\sqrt x$ obeys $dZ=-Zdy/2+dW_y$ and has correlation $\exp(-|\Delta y|/2)$ in the unconditioned model. Thus $dD=-Ddy+A\,dW_y/(3\sqrt x)$. At prescribed volumes the covariance is $A^2/[9\max(x_i,x_j)]$. For increasing redshift on a fixed background the reverse process is Brownian in $1/x$, including conditional on a supplied present density. [Exact probabilities and a rival matching all two-epoch distributions](risk/README.md).

**REFUTED classical w(z) as an ordinary function.** Brownian D is continuous but nondifferentiable. At positive D a conserved effective pressure would formally give $1+w=D_{,\ln(1+z)}/(3D)$ in the differentiable limit. Use the finite-window ratio of log increments in the [probability audit](risk/README.md). At positive endpoints its sign can change in adjacent windows. A zero or sign change of D itself invalidates a positive-fluid logarithm. A smooth interpolation, stress correlation time or detector window must be specified to predict a smooth crossing or CPL parameters. A fluctuating effective density is distinct from an intrinsic vacuum equation of state $p=-\rho$.

**VERIFIED physical obstruction.** With minimally coupled conserved matter, $T^{\rm vac}_{\mu\nu}=-\rho g_{\mu\nu}$ has divergence $-\partial_\nu\rho$ even distributionally. It must be constant in Einstein gravity. In an exchanging homogeneous model with $p_{\rm vac}=-\rho_{\rm vac}$, $d\rho_m+3H(\rho_m+p_m)dt=-d\rho_{\rm vac}$. The rough increments then cancel from total density for regular matter enthalpy. This defeats the rough-expansion prediction below. Keeping matter fixed and imposing the first Friedmann equation, as in our scores, requires another stress prescription. One formal conserved effective component has $p_{\rm eff}=-\rho-\tfrac13 d\rho/d\ln a$ in the distributional sense. It needs a physically controlled perturbation and regularization theory. The numerical experiment is a conditional expansion closure. No solution of the unmodified HT action has been obtained this way.

**VERIFIED early-time obstruction under a further assumption.** Suppose positive expansion extends to x approaching zero, and $M(x)\sqrt x$ remains bounded for $M=(\rho_m+\rho_r)/(3\bar M_P^2H_*^2)$. The law $E^2=M+A B(x)/(3x)$ cannot hold throughout for nonzero A almost surely. Multiplying by $\sqrt x$ gives a bounded term plus an OU process sampled for infinite log time. On equally spaced log steps the Gaussian recursion has contraction and independent innovations, hence is stationary ergodic and visits any fixed negative tail infinitely often. Equivalently use the Brownian iterated-logarithm law at zero. The bound holds for standard early power laws, but could fail for a different feedback asymptotic. This is a continuum extension obstruction. A finite first element, delayed start, different initial state or regulated model changes it. The tests start at a stated finite redshift.

## The previous kinetic ledger as a falsifier

**VERIFIED conditional contrast.** For the canonical field of [LAW-0166](../LAW-0166/ledger.md), $D'=2E^2 v^2\ge0$ in increasing log redshift and every linear channel has $2E^2O_i'O_j'/D'=c_ic_j$ where defined. Smooth expansion gives zero quadratic variation. Here sign changes are possible and the applicable consistency condition is [the variation law](inversion.md). Pure gravity coupling gives the following direct vacuum contributions.

| Observable | CONDITIONAL prediction | What challenges a sole-source explanation |
|---|---|---|
| Polarization | β=0 after ordinary propagation terms | Reproducible achromatic, redshift-dependent rotation after calibration and foreground controls |
| Electromagnetic clock | d ln α=0 | Nonzero dimensionless drift across independent transition families and transfer links |
| Mass-ratio clock | d ln μ=0 | Confirmed nonzero drift after nuclear and α sensitivities are separated |
| Spin and free fall | No new derivative spin term and η=0 for ideal unpolarized probes | Sidereal spin splitting after magnetic control or a reproducible matched-source composition effect |
| Event records | No new intrinsic T619 variance | An independently measured residual correlated with volume after motor, link, reset and common redshift effects |

**UNRESOLVED scope.** A nonzero result challenges sufficiency of this closure for that channel. A decoupled stochastic sector could coexist with new matter physics. Nulls alone cannot distinguish an ordinary constant from this law. See [local counters and spatial rivals](local/README.md). A gravity-induced change in proper paths or in photon transfer is possible. The vacuum does not give an atom a local register of T.
