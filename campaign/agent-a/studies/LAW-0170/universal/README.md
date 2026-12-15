# How much does composition force?

**REFUTED as a general implication.** Lorentz covariance of the equations, addition of momenta and local conservation of total stress do not classify the interaction as minimal gravity or a gauge current. Below, a single local action gives mass-independent test-particle acceleration, scalar recoil, and a velocity dependence outside that pair of minimal couplings. **UNRESOLVED** A stronger theorem requiring universal response of arbitrary internally moving, tightly bound relativistic bodies, clock rates and all light propagation. The example uses an external preparation of scalar initial data. It makes no claim to derive that preparation from the element count.

## A sharper composition bound

**VERIFIED under the given hypotheses.** Use one projected impulse component on a common short time bin $dt$ in the slow center frame. Write $k(X)=\mathrm{Var}(I_X)/(2dt)$ and scale covariances by the same denominator. Take the union impulse to be the sum, including interaction momentum where needed. This requires no change in the constituent kicks under binding and no independent interaction kick. Exact mass additivity in this calculation neglects binding mass or includes it as an additive part. See [LAW-0169](../../LAW-0169/diffusion/README.md) and [Agent B #370](https://github.com/prabhatg/no-time-physics/pull/370) for the starting claim.

For n equal pieces with k=1, let r be mean off-diagonal covariance. Then $k_n=n+n(n-1)r$. Positivity gives $-1/(n-1)\le r\le1$. Equal pair covariances realize every value in the interval because their matrix has eigenvalues $1-r$ and $1+(n-1)r$. The lower power bound $p\ge1$ in $k_n=n^p$ needs $r\ge0$. The upper bound $p\le2$ needs no sign assumption. At p=1 the average cross term vanishes, which alone does not imply independence. At p=2 the equal-piece impulses coincide almost surely after subtracting their means. Equal marginal velocity variance alone does not guarantee coherent free fall.

**VERIFIED stronger statement.** Suppose any finite collection of disjoint pieces can coexist, and every subset has variance f of its total mass alone, with f locally bounded. The marginal law of each piece must be unchanged by adjoining another. For disjoint masses x,y the covariance is
$$
K(x,y)=\tfrac12[f(x+y)-f(x)-f(y)].
$$
Covariance of an impulse sum with a third is additive in each argument. Local boundedness makes both Cauchy equations linear, by continuity at zero and rational approximation. Explicitly, an additive function bounded on an interior interval is bounded near zero by taking differences, and scaling the argument by any large integer proves continuity. Thus $K(x,y)=bxy$ and $f(m)-bm^2$ is additive. The only possibilities are
$$
f(m)=am+bm^2.
$$
On unlimited masses positivity requires $a,b\ge0$. Conversely independent increments in mass with variance a per unit mass, plus one common acceleration with variance b, realize the covariance. On integer mass units the same proof uses induction only. If mass has a finite cap M, b can descend to $-a/M$. At that limit subtract each piece's mass fraction of the whole independent impulse from its original impulse. This conserves the total exactly and induces negative cross terms. Cauchy–Schwarz gives positivity for every intermediate b.

**REFUTED unrestricted power window.** For all groupings on unlimited mass, a nonzero exact pure power must be either 1 or 2. Intermediate log slopes occur in mixtures. For example, p=3/2 fails even the three-equal-piece identity $f(3)=3f(2)-3f(1)$. Conversely, allowing geometry to matter, let each bond carry independent centered momentum flux $Z_i$ of scaled variance 1/2. Site i receives $Z_i-Z_{i-1}$. Any contiguous block has only its two boundary fluxes, hence k=1 at all lengths (p=0). A pair separated by a gap has k=2. The impulse transfer is locally balanced at each bond. This is a covariance counterexample in the medium frame, not a relativistic field theory. The scalar example below handles covariance of the dynamical equations.

## Covariant scalar countermodel

**CONDITIONAL trial.** Use signature −+++, $c=\hbar=1$. For a dynamical massive scalar with random smooth Cauchy data and massive probes use
$$
S=-\frac12\int[(\partial\phi)^2+\mu^2\phi^2]\,dV
-\sum_i m_i\int f(y_i)d\tau_i,
\quad n_\mu=\partial_\mu\phi/\Lambda^2,\quad
y_i=n_\mu u_i^\mu,\quad f(y)=1+\epsilon y^4 .
$$
Here Λ is a field scale, independent of vacuum density. Randomness is in a state such as a mixture of incoming wave packets. That state need not be invariant under boosts. The laws contain no preferred constant vector. The coupling is local and homogeneous of degree one in the unnormalized worldline tangent with a quartic directional dependence. For context on nonquadratic point-particle kinematics see [Schreck](https://arxiv.org/abs/1405.5518). The calculation here uses a dynamical gradient, not a fixed Lorentz-breaking coefficient.

**VERIFIED exchange identity.** Write $B=f-y f'$, $H=u^\alpha u^\beta\nabla_\alpha n_\beta$, and use dots for proper-time derivatives. Variation of the particle action gives canonical momentum $m(Bu_\mu-f'n_\mu)$ and, since the Hessian is symmetric,
$$
\nabla_u(Bu_\mu)=\dot f'n_\mu,\qquad
[B-f''(n^2+y^2)]\,a_\mu=f'' H(n_\mu+y u_\mu).
$$
This follows from $\dot B=-y\dot f'$ and $\dot y=H+a\cdot n$. The acceleration is transverse and independent of the mass or label of a test particle. Co-moving particles at identical field values and gradients have exactly additive action and impulse. The same holds to monopole accuracy for a cold small body with negligible internal velocities and binding contributions.

Define δ as the invariant spacetime delta at the worldline. Variation in φ and the metric gives
$$
(\Box-\mu^2)\phi=-\nabla_\mu J^\mu,\quad
J^\mu=\sum_i m_i\int f'u_i^\mu\delta\,d\tau_i/\Lambda^2,\quad
T_{\rm p}^{\mu\nu}=\sum_i m_i\int B u_i^\mu u_i^\nu\delta\,d\tau_i .
$$
Away from endpoints $\nabla_\mu J^\mu=\sum_i m_i\int\dot f'\delta\,d\tau_i/\Lambda^2$ is generally nonzero. Therefore $\nabla_\mu T_{\rm p}^{\mu\nu}=(\nabla_\mu J^\mu)\partial^\nu\phi=-\nabla_\mu T_\phi^{\mu\nu}$. Recoil is automatic. These identities can be read for smooth pressureless streams before caustics, replacing the worldline sum by a smooth number flow, to avoid evaluating a singular field on its source. Work on the regular weak-coupling branch and use the test limit for the trajectory calculation. Covariant, translation-invariant binding interactions add their own stresses. They need not preserve the free single-body sampling law. Differently moving constituents couple to the fourth velocity moment, which no total second moment specifies in general.

**VERIFIED discriminator at leading order.** At one event take $n_\mu=(1,0,\pm1,0)$ with equiprobable signs and only $\partial_t n_t=1$ in chosen inverse-length units. A free local scalar jet of this form is available by taking the indicated first derivatives, spatial and mixed second derivatives zero, and $\phi=-\Lambda^2/\mu^2$ in those units. Smooth initial data can be cut off away from the probe. Use velocities $u^\mu=\gamma(1,\pm v,0,0)$. The transverse response is
$$
a^y=\frac{\pm12\epsilon\gamma^4}{1-15\epsilon\gamma^4}.
$$
Take the same prepared scalar state across velocity comparisons. The sign of the state reverses the response, so compare a state-tagged acceleration or its covariance with the rest probe. A smooth velocity-independent connection contributes at most constant plus quadratic in γ after averaging both x-velocity signs, since $u^y=0$. A minimal Lorentz force at fixed charge-to-mass ratio adds a linear term. This statement uses the reference proper time in a locally inertial background and first-order perturbations. A change of worldline parameter adds a longitudinal term which disappears from the transverse projection at this event.

At positive state sign normalize the leading coefficient by $12\epsilon$. Matching γ=1,5/4,5/3 fixes the competing polynomial to $1175/144-35\gamma/2+1489\gamma^2/144$. At γ=13/5 it misses by $8211/625$. The negative state gives the opposite signed residual. Correlating with the rest probe gives the same polynomial test after normalization for zero-mean linear stochastic fields with the same preparation. A local effective metric independent of velocity and a minimal gauge force cannot jointly reproduce this test.

**UNRESOLVED scope.** This construction permits a nonminimal coupling, and keeps total stress conservation while abandoning exact effacement of relativistic internal motion. It gives one universal law for massive probes, without imposing the Einstein equivalence principle on all laboratory physics. For example, two counterstreaming beams would sample a different average fourth moment than a single rest body. If universal means a single velocity-independent metric for every matter field, linear variation already couples through total stress by definition. If one postulates a minimally coupled Abelian potential, gauge invariance forces a conserved current by integration by parts. Neither extra postulate is implied by conserving total momentum. Even then gauge-dependent preferred preparations, negative correlations and unobserved recoil require separate checks. A smooth scalar ensemble alone does not establish stationary long-time diffusion, a microscopic UV completion, or the source of cosmic fluctuations.

**VERIFIED replay.** [Protocol](protocol.md) · [script](audit.py) · [output](audit.log). Run bash replay.sh with Python, SymPy 1.14.0 and z3-solver 4.15.4.0. Twelve exclusions and two witnesses test cleared constraints. The exact bond construction and polynomial fit are independent symbolic checks. The covariance functional equation, field variation and continuum assumptions are analytical.
