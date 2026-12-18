# Two ways to restore selected gravity tests

## A local family with a hidden rest offset

**Proposal from the gravity reviewer, verified by [exact algebra](escape.py).** In [the action](atom.md) drop D and set the temporal connection to zero. Let $0<d<(\sqrt{17}-3)/4$, $L=1+d$, satellite mass $M=1+2d$, $g=2d$. Include positive target coefficients $\kappa_0=d/3-d^2$, $\kappa_B=d(7+5d)/3$ multiplying the corresponding densities times $\sum dX_i^2$. Bare squared masses are $1-d$ and $1-3d-2d^2$. The target stays positive and all principal cones remain metric. Rod perturbations couple through the spatial derivative and strain terms. Translation invariance gives recoil with finite F. This is a different benchmark from lattice matching.

Writing $W=\sqrt{L^2+p^2}$, the longitudinal determinant factors with positive roots $W\mp d$ and transverse satellites have energy $\sqrt{M^2+p^2}$. The lowest charge cannot emit a luminal wave while remaining a single particle by its strict subluminal velocity. Its centered boost residual is $-dp/W$. Nevertheless, the rest mass strain derivative is d, the squared mass gap derivative is three times the gap and the kinetic slope derivative vanishes. Thus both constituent accelerations equal one and the internal static redshift equals one. The moving kinetic Hessian is exactly that of mass L. After stretching, all three relative eigenvalues are $2/(\gamma L)$, so the leading internal gap dilates exactly as $1/\gamma$ at fixed speed. Yet absolute pair creation redshifts with coefficient L. The missing rest offset is measurable.

Compare the coordinate energy response at fixed canonical momentum to a metric particle of mass L. Both have the same momentum derivative. The lapse multiplies an energy smaller by d. Differentiating the rest and mixing terms supplies a proper strain response $d-2d(W-L)^2/[W(W-d)]$. The remaining difference at d=1/4 and W=2 is **−9/112**.

**Thresholds.** Strict convexity of W puts the lowest n-body energy at equal collinear sharing. The free photon and incident charged particle thresholds are

$$K_\gamma=2+1/d,\qquad K_3=\sqrt{[(2L^2-d^2)/d]^2-L^2}.$$

[Lean](Atom.lean) checks both squared inequalities and $(K_\gamma-2)(M-1)=2$. Moving the photon cut high collapses the satellite gap. At d=1/4 these thresholds are 6 and 12.18606. Compare 5.54768 and 11.65942 for parent B. Binding and dressing can shift free thresholds.

**Photon width.** Use the shifted two-body invariant $s=4d(K+d)$, $\beta^2=1-4L^2/s$, $W_{1,2}=K/2+d\pm K\beta u/2$, $E_i=W_i-d$, $U_i=W_i+L$, with u the polar cosine in the shifted center frame. Eigenvectors $(1,-p_1/U_1)$ and $(1,p_2/U_2)$ have squared norms $2W_i/U_i$. The transverse current before normalization reduces to $2p_T KM/(U_1U_2)$ from the gradient and mixing vertices. Including external residues and averaging azimuth gives

$$\Gamma/e^2=\frac{s\beta^3}{48\pi K}\frac34\int_{-1}^1(1-u^2)
\frac{(KM)^2}{4 E_1E_2 U_1U_2}\,du.$$

The collinear vertex vanishes. Above threshold the integrand is positive on the interior. [Arb](escape.log) expands the two inverse factors as geometric series in $u^2$ with ratios $0<b<a<1$. After 512 terms the normalized remainder is bounded by $a^{512}/[(1-b/a)(1-a)]$ before the constant prefactor. At d=1/4 the widths divided by $e^2$ at K=7,8,12 are respectively 0.0000330643, 0.0000658649 and 0.0001134744.

## A high-scale quartic term as suggested by B

**Assumed effective theory.** In the preferred foliation of a timelike Y gradient take a minimally coupled charged scalar with spatial covariant Laplacian $\mathcal L=-D_iD^i$ on the slices. Add $+|\mathcal L\phi|^2/\Lambda^2$ to the Lagrangian with positive time kinetic term. Covariantize the slice and vary Y, the metric and the gauge connection as dynamical fields, retaining the shift kinetic term. The field defining the foliation then receives the opposite source from the varying projector, with total stress conserved on shell. A rigid external projector would hide that momentum reservoir. This describes small perturbations in the preferred frame, with no proof of a nonlinear well-posed gravity completion.

At $m,p\ll\Lambda$ use $E^2=m^2+s-s^2/\Lambda^2$, $s=p^2$, with positive energy in the retained band. A local first-derivative positive satellite pencil cannot give this slope and curvature by spatial mixing alone. For an isolated lowest rest root the inverse complement is positive. The reduction of the unit kinetic coefficient in each direction is a squared mixing norm in that inverse. Vanishing for every direction forces the linear mixing to annihilate the rest vector (no diagonal drift). In the parent diagonal temporal class that vector then decouples at all momenta. This argument presumes a common metric principal block and the parent rest basis.

With normalized time direction, no extra strain potential, and fixed proper Λ, H, both free accelerations and leading rest R are one. [Lean](Atom.lean) gives $E E'-p=-2p^3/\Lambda^2$. The equal-mass Coulomb clock has $\beta=-1/8-m^2/(2\Lambda^2)$ in the notation of [motion](motion.md), χ=0. Its S coefficient is $1/2-10m^2/(3\Lambda^2)$. Thus $C=1-20m^2/(3\Lambda^2)$ and a residual binding-dependent acceleration survives at this order. These are tree matches. Lower derivative terms are allowed radiatively.

**Revised forecast.** The charge cannot emit a luminal wave within the monotone low band because $0\le E'<1$ there (square the inequality for $s/\Lambda^2<1/2$). It cannot split into three equal-species charges there either. $E(p)/p$ strictly decreases, so summing energies at momenta no larger than the initial magnitude costs more by the triangle inequality. A larger daughter already costs more by monotonicity. Photon conversion does open. For fixed K, opposite transverse momenta or backward motion can only raise the energy in the monotone domain. Write the collinear shares x and 1−x, $y=x(1-x)$, $t=K^2/\Lambda^2<1/4$. At equality subtract the two mass shells to get $E_1/K=x-(2x-1)(1-2y)t/2$. Both daughter energies are positive. Conversion is kinematically possible when

$$m^2\le\frac{K^4}{\Lambda^2}\max_{0\le y\le1/4}
\left[y(1-3y)+\frac{t}{4}(1-4y)(1-2y)^2\right].$$

The expression is strictly concave, with derivative $1-6y-2t(1-2y)(1-3y)$. Its interior maximum increases with t. [Exact and Arb](quartic.log) give $K_\gamma/\sqrt{m\Lambda}=1.8539208$ at Λ/m=100 and 1.8611381 at 10000. The limit is $12^{1/4}$ at $y=1/6$, with small share 0.211325. The equal-share value 2 misses the first cut. The covariantized one-photon vertex has a transverse factor $1-(p_1^2+p_2^2)/\Lambda^2$, nonzero just above threshold for noncollinear momenta in this domain.

**Conditional scale only.** Demand closure to a [1.42 PeV photon](https://arxiv.org/abs/2210.14817), with an unchanged photon dispersion and a charged scalar mass set to 0.511 MeV. To leading order this requires $\Lambda\gtrsim K_{\rm obs}^2/(\sqrt{12}m)=1.1391\times10^{24}$ eV. This is a proxy, with no source likelihood, path length or electron spin matching. No universal minimum follows. The EFT requires higher terms suppressed through the crossing.

**Causality cost.** The truncated polynomial is unstable if extrapolated arbitrarily far. A positive rival uses $E^2=s+m^2[1-s^2/(m\Lambda+s)^2]$ through functional calculus of the same covariant spatial operator. It matches the quartic only for $s\ll m\Lambda$. Here $E>p$ and $0\le dE^2/ds\le1$ for Λ≥m [Z3](gates.log). The group speed is less than one. Energy and momentum forbid both channels at every finite momentum by triangle inequalities and the Lipschitz bound. However, the resolvent of the spatial Laplacian has a Yukawa tail. A compact displacement can have nonzero acceleration arbitrarily far away immediately. Asymptotically unit speed does not restore strict causal support. Neither repair demonstrates a positive local curved theory with all the desired properties.
