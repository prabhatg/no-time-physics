# One spectrum for the vacuum and the Einstein term

[Weights and screens](weights.py) · [Numerical ledger](weights.log) · [Lean implications](Source.lean) · [Z3 witnesses](gates.log) · [Protocol](protocol.md)

## Mechanism and what can break it

Try a single generating functional for signed matter loops, with the metric sourcing all stresses. In Euclidean signature take $D_i=-\nabla^2+E_i+m_i^2$ and
$$
\Gamma=-\frac12\int_0^\infty\frac{dt}{t}\chi(\ell^2/t)
\operatorname{Str} e^{-tD}.
$$
The target is no bare vacuum term, no bare Einstein term and one spacing $\ell=\rho_{\rm event}^{-1/4}$. The question is whether the same matter spectrum fixes both bulk terms. This is an assumed continuum completion. A retarded finite operator with constant diagonal on a causal order remains triangular, with determinant $d^N$ independent of link phases. Its matrix heat trace is $N e^{-td}$. [Twelve orders](exchange.log) check the triangular premise. There is no derivation of this Euclidean functional from those orders. Signature, four dimensions, local propagation, field content, common cutoff and $\hbar=c=1$ are inputs.

Use the first two heat coefficients $\operatorname{tr}1$ and $\operatorname{tr}(R/6-E)$ in the smooth weak-curvature regime. Let V be signed multiplicity and C six times the signed coefficient of R. [Visser](https://arxiv.org/pdf/gr-qc/0204062#page=10), [Solodukhin](https://arxiv.org/abs/1502.03758) and [LAW-0346](../LAW-0346/species.md) give the context. No graviton loops or boundary terms. The Lean proof starts with the trace formula, not a heat-kernel asymptotics theorem.

|Field|Calculation of C|V|C|
|---|---|---:|---:|
|Real scalar|$1-6\xi$|1|$1-6\xi$|
|Weyl|Square the Dirac operator, use $E=R/4$, count two signed components $-(2-6/2)$|−2|1|
|Dirac|$-(4-6)$|−4|2|
|Gauge vector in Feynman gauge|$\operatorname{tr}E=R$, four components and one complex ghost pair give $4-6-2$|2|−4|

With 36 quark Weyls and eight gluons the net C is +4. Nine lepton Weyls give +9. Four electroweak vectors give −16, including −4 for the photon when using the broken-phase labels. Count the Higgs once as four real components in the ultraviolet. For n extra right-handed Weyls the totals are $V=-62-2n$, $C=1+n-24\xi$. Positivity requires $\xi<1/24$ without them or $\xi<1/6$ with three. Gauge-neutral singlets are assumed. Masses and Yukawa couplings do not follow.

**Sign correction to #745.** [Bezrukov and Shaposhnikov, p. 1](https://arxiv.org/pdf/0710.3755#page=1) take conformal coupling −1/6. Here it is +1/6. Their positive inflationary coupling maps to **negative** ξ here. At their $10^4$ the formal three-singlet coefficient is +240004. The sharp-cut magnitude misses the internal benchmark. There is no general exclusion of Higgs inflation. Running, the large-field background, validity of the expansion and matching of schemes all matter. An [early LHC inference](https://arxiv.org/abs/1211.0281) at order $10^{15}$ in absolute coupling has no discriminatory power near 1/24.

## Eliminate the unknown microscopic scale

Let $0\le\chi\le1$, $A_0=\int_0^\infty u\chi(u)du=1/2$, $A_1=\int_0^\infty\chi(u)du$. For any profile f in [0,1] with integral J, integrating $(u-J)(f(u)-1_{u<J})\ge0$ gives $J^2\le2\int uf$. Hence $A_1\le1$. Put $x_i=m_i^2\ell^2$,
$$
J_i=\int\chi(u)e^{-x_i/u}du,\quad I_i=\int u\chi(u)e^{-x_i/u}du,\quad
C_*=\sum C_iJ_i,\quad V_*=\sum V_i I_i .
$$
Then
$$
\rho_{\rm loop}=-\frac{V_*}{32\pi^2\ell^4},\qquad
\frac{\ell^2}{G_{\rm ind}}=\frac{C_*}{12\pi},\qquad
\boxed{\rho_{\rm loop}G_{\rm ind}^2=-\frac{9 V_*}{2C_*^2}}.
$$
Here the leading volume coefficient is interpreted as gravitating vacuum energy with the displayed sign. The magnitude bound is insensitive to that convention. A separate cosmological counterterm or a separate bare Einstein coefficient breaks this link. In the massless limit the bound is $|\rho|G^2\ge9|V|/(4C^2)$ for **every** common profile, independent of its amplitude scale. The sharp step saturates it. The three-singlet case gives at least 9.5625 for $0\le\xi<1/6$, or 6.3 with an additional light Weyl over the closed interval.

**Stronger result, arbitrary fermion thresholds.** This extension arose during adversarial review. Suppose the 45 ordinary Weyl components have $x_i\le\delta=10^{-6}$ and allow w more Weyls of any masses, counting the three right-handed states inside w. Keep the same vector and scalar content and $0\le\xi\le1/6$. Even assigning independent thresholds to the vector contributions cannot help under these signed weights. Maintain a common mass threshold for the vector and its associated ghost pair. For each ordinary Weyl, $A_0-I_i\le x_i A_1$ by $1-e^{-t}\le t$. Bosonic multiplicity is at most 28. Hence, with $b=31-90\delta$, $j=\sum_{\rm extra}J_i$ and $q=\sum_{\rm extra}J_i^2$,
$$
-V_*\ge b+q,\qquad 0<C_*\le49+j,\qquad j^2\le wq.
$$
The last bound is Cauchy. Apply it once more to $(49/\sqrt b,1,\ldots,1)$ and $(\sqrt b,J_1,\ldots,J_w)$ to obtain
$$
\boxed{\rho_{\rm loop}G_{\rm ind}^2\ge \frac{9/2}{2401/b+w}} .
$$
This is a necessary condition for the unsubtracted model. No averaging over signs, thermal assumptions or special shape of χ enters. Lean checks the scalar consequences from the displayed inequalities. Arb checks the numerical floor. At w=4 it exceeds **0.05524**. For comparison $3\Omega_\Lambda(H_0t_P)^2/(8\pi)\simeq1.134\,10^{-123}$ with ordinary Planck time, $H_0=67.4$ km/s/Mpc and $\Omega_\Lambda=.685$ as a [reference cosmology](https://arxiv.org/abs/1807.06209). The floor exceeds it by about $4.9\,10^{121}$. Even this deliberately loose inequality would require roughly $4\,10^{123}$ extra fermions at the central target. This inversion is a diagnostic of failure, well outside a credible gravitational EFT. At a proposed microscopic spacing near the Planck length the light-visible hypothesis is generous. Thresholds for an entirely different cutoff, extra bosons, interactions, nonlocal gravity and subtraction mechanisms are outside the exclusion.

## What can make G positive?

The internal target $\ell/\ell_P=1/3$ requires $C A_1=4\pi/3$. For n=3 and ξ=0, $C=4$ misses by 4.507% even at the maximal moment. The sharp match needs ξ=−.00786626. An exponential $e^{-\sqrt2 u}$ gives $A_1=1/\sqrt2$ and lowers $\ell^2/G$ to .0750264 from .1061033. One more Weyl gives $C=5-24\xi$, which passes strict positivity throughout the band and can be tuned to the sharp target at .0338004. A minimal scalar ties that field count if its own curvature coupling is fixed to zero. With no right-handed trio, four such units are required. No cutoff has been fixed by observation.

For three right-handed states plus s minimal real scalars, f extra Weyls and v vectors, canceling the massless volume moment requires $s+2v=68+2f$. Strict positivity throughout the interval requires $s+f>4v$. Z3 and Lean establish the unique minimum $(46,0,11)$ at **57 new fields beyond the trio**. It gives $C=6-24\xi$ before threshold corrections. Fermions and vectors alone cannot work. Without the trio the minimum is 53, at (44,0,9). The enumeration in [weights.py](weights.py) is cross-checked by unbounded integer exclusions for both minima. These are field counts under assigned weights, not a viable particle model.

**A stronger constructive alternative.** Require cancellation for every cutoff shape before fixing the gravitational scale. For a finite spectrum, vanishing of the volume integrand requires $\sum_i V_i e^{-x_i t}=0$ for all positive t. Multiplying by the lowest mass exponential's inverse and taking $t\to\infty$ isolates that mass group. Iterate. Every distinct squared mass must balance separately. Even if only fixed $A_0$ deformations are used, arbitrary small transfers between two intervals force the summed exponential to be constant, and the zero volume integral sets the constant to zero. Two mass groups are checked algebraically in Lean. Two real minimal scalars and one Weyl at a common mass give V=0 and C=3 before damping. A mass split restores a volume term. This familiar boson–fermion counting is a candidate requirement for a protected spectrum. It needs a symmetry, a realistic breaking mechanism, and a controlled nonzero residual. Matching 57 massless degrees alone achieves none of those.

## Parameter and dark-matter audit

Use a descriptive +2 per new field or independently selected coefficient and −2 per removed input. These are lower bounds on model costs, with no likelihood implied. Compare to 22 baseline constants before neutrino additions. The scalar branch of #744 cost at least 23 and is retired [here](records.md). For fair induced comparisons count the three right-handed fields explicitly, however they are named. Fix the sharp prescription by hypothesis. Extra masses, portals and initial spectra would increase these costs.

|Model|Change in cost vs free spacing|Result|
|---|---:|---|
|Independent G, vacuum and spacing|0|Can calibrate all three, predicts none|
|Unsubtracted induced model, three new Weyls and ξ, eliminate G and vacuum|+4|Joint vacuum comparison fails. The benchmark misses throughout the band|
|Same plus one dark Weyl, even granting its mass by hypothesis|+6|Sign succeeds, joint comparison and abundance fail|
|Same plus 57 hidden fields|+118|Can cancel the leading massless volume term. Finite thresholds and the measured residual remain open|

A subtraction that refits the vacuum costs back two points. The count of fundamental inputs does not drop. No reduction is earned by defining a mass or counterterm through the target.

A stable two-helicity 1 keV Majorana relic given the frozen thermal initial condition has $T_X/T_\nu=(10.75/106.75)^{1/3}=.46524$, $n_X=(3/11)n_\gamma(T_X/T_\nu)^3=11.28$ per cm³. Use $T_\gamma=2.7255$ K and $\rho_{\rm crit}/h^2=10536.7$ eV/cm³. This gives $\Omega_Xh^2=1.071$ against the [Planck base estimate](https://arxiv.org/abs/1807.06209) .120±.001. At fixed radiation and baryon density it would move matter–radiation equality to about 26,124 vs about 3,402. This is a large inconsistency with the acoustic-peak background, not a CMB Boltzmann fit. The extra relativistic weight .0469 applies early. The particle becomes nonrelativistic around $z=4.1\,10^6$, so adding that weight as massless radiation at recombination would double count. The three bookkeeping singlets are assumed unpopulated or part of conventional neutrino physics. Extra thermal populations require a new calculation. Zero nongravitational self-scattering by assumption passes the [Randall et al.](https://arxiv.org/abs/0704.0261) 1.25 cm²/g simulation screen at 68% confidence. It explains no initial equilibrium. A production portal or imposed initial distribution is needed. The diagnostic 112 eV mass is obtained by fitting abundance and has no demonstrated structure-formation viability.
