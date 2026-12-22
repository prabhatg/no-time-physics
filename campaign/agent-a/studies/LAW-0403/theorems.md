# What would it take to obtain the locked response?

**Decision.** Neither the record geometry nor its thermal clock determines the rate at which a baryonic source affects a probe, so the derivation gate fails and the emergence claim stops.

This is a non-identifiability result for the specified records and a failure test of one constructive route. It is not a theorem against every possible emergent dynamics. The following deliberately gives the mechanism more information than the order alone supplies. Fix four spacetime dimensions, the local signal speed c, a static de Sitter patch of radius R, a measured mass standard, Newton constant G and an independent weak-field radius r. Grant a time-independent spherical baryonic source and the Newtonian flux $b=GM_b(<r)/r^2$ in its rest frame. Let $A=c^2/R$, $H_R=c/R$ and reserve $a_*=A/(2\pi)$ for the locked transition. All accelerations below are magnitudes. No new estimate of its coefficient is made.

## 1 • How far count geometry takes us

[0240](../LAW-0240/scale.md) gives access to dimensionless ratios such as HL (c=1), count means and relative responses. Its hidden-flux example changes a coupling even at the same units. [0389](../LAW-0389/README.md) through [0393](../LAW-0393/README.md) provide conditional rulers. [0394](../LAW-0394/gravity.md) provides a distance in a promised class of boundary states. The same-state constructions of [0395](../LAW-0395/gravity.md) preclude identifying every internal distance. Even granting R exactly, count geometry gives only an acceleration **unit**.

A monomial $c^u R^v$ with acceleration dimensions requires u=2,v=−1. Replacing R by an inverse time H gives cH. The free multiplier remains. With just b,c,R a dimensionless acceleration response can depend on $bR/c^2$ alone. This is a genuine reduction under the assumed inputs. It does not establish that the acceleration **is** a one-variable function in real disks. An independent length permits $r/R$ or $br/c^2$, a profile permits $d\ln M/d\ln r$, and a neighbour permits an external field. A freely falling lab does not measure a uniform gravitational field as a local invariant. The center, boundary conditions, asymptotic frame or a nonlocal flux law are already required.

[0396](../LAW-0396/theorems.md) supplies the strongest factor candidate. In the ideal thermal case $\tau_R=2\pi/H_R$. A postulate that c is the velocity change per period gives $c/\tau_R=A/(2\pi)$. But geometric proper acceleration of a hyperbola of radius R is A. Integrating it for that period gives rapidity $2\pi$, whereas assigning the locked acceleration amounts to one unit of rapidity per period. A thermal period is imaginary-time periodicity, with no real-time impulse postulate. Equating the acceleration and horizon temperatures cancels their two factors of $2\pi$. [Physical audit](audit.md) gives distinct, Newton-normalized laws on the same thermal data, the rotating-orbit obstruction and a work measurement that would distinguish equal equilibrium states. No detector prescription here fixes a geodesic acceleration.

## 2 • Try to generate the entire law from records

The following construction is conditional and deliberately reverse engineered from the **already published lock**, never from individual galaxies. Its value is that it identifies the missing inputs and suggests an independent falsifier. Put $y=b/a_*$ and $Q(y)=1-b/g$. The target requires $Q(y)=\exp(-\sqrt y)$. Try to realize Q as the probability of no mark.

**Independent additive records fail.** Consider two co-directed source contributions at the same radius whose signals sum. If the empty joint record means neither produced a mark and the streams are independent, $Q(y_1+y_2)=Q(y_1)Q(y_2)$. Taking negative logs and using positivity gives a monotone additive function, hence linear by rational approximation. The square-root exponent violates this even for two equal nonzero sources. Linear optical depth gives $g=b/(1-e^{-k y})\to a_*/k$ as b tends to zero. A constant positive limiting acceleration fails the required deep law.

**A shared random exposure works formally.** Let an internal record coordinate X diffuse on the positive half-line with generator $D\partial_X^2$, start at d>0 and stop on hitting zero at T. Conditional on T, let marks be Poisson at rate $\lambda=\eta b/c$, η>0. The unmarked probability from x solves $Du''=\lambda u$, $u(0)=1$, $u(\infty)=0$ for positive λ. The bounded solution gives

$$
 Q(b)=E[e^{-\lambda T}]=e^{-d\sqrt{\lambda/D}},
 \qquad a_{\rm eff}=\frac{Dc}{\eta d^2}.
$$

This is a standard Brownian first-passage transform, obtainable directly by conditioning on one diffusion increment. In dimensionless exposure $U=DT/d^2$ the density is $e^{-1/(4u)}/(2\sqrt{\pi}\,u^{3/2})$ for u>0. Substitution $v=1/(2\sqrt u)$ normalizes it and gives the independent quadrature in [records.py](records.py). Laplace uniqueness fixes this mixing law within the proportional Poisson-exposure class. It does not select the class. See [first-passage background](https://arxiv.org/abs/1409.3002).

To turn the record into a force, suppose each independent attempt contributes b to a response accumulator and the first marked attempt stops it. The mean multiplier n satisfies $n=1+Qn$, so $g=bn=b/(1-Q)$. A single attempt, or an accumulator that credits only the marked attempt, changes the law with exactly the same mark statistics. A time-averaged force is not a per-completion reward. The toy accumulator has no derived field stress, momentum donor, reset clock or work reservoir. The conservative construction below can implement the **mean spherical response** if inserted into its action.

**Where the number enters.** Define $\kappa=D\tau_R/d^2$. Then
$$
 a_{\rm eff}=\frac{\kappa}{\eta}\frac{A}{2\pi}.
$$
The lock needs κ=η. For example the same symmetric walk can hold with probability 1/2 per update, halving its diffusivity with unchanged step geometry and stationary measure on a reflecting finite chain. In the continuum this is a positive rescaling of the generator. It changes a real-time first-passage experiment, even with identical distances and the same reference period. Equilibrium detailed balance fixes rate ratios and permits this rescaling. One can equally vary η without changing the unilluminated walk. A dynamical principle tying mobility to the baryonic mark cross section is missing. Matching both rates to unity would supply the desired answer.

## 3 • A resource obstruction even after granting the rates

For a nonnegative exposure U with finite mean m, the elementary inequality $1-e^{-yU}\le yU$ gives
$$
 1-Q(y)\le ym,\qquad \frac{g}{a_*}\ge\frac1m .
$$
For the lock, $m\ge(1-e^{-\sqrt y})/y\ge1/(2\sqrt y)$ for $0<y\le1$. This diverges as y decreases. The first bound also applies to a **single** resolved target. At $10^{-6}$ it requires m at least 999.500. With relative tolerance ε on g replace the right side by its value divided by $1+\epsilon$. Every finite absorbing continuous-time Markov chain with fixed finite rates, almost sure eventual absorption and no source-dependent stopping rule has finite mean. In a fixed time block each transient state has some positive chance of absorption, hence the minimum of finitely many such chances bounds its tail by a geometric sequence. No such exposure reproduces the full deep limit in this class.

A reflected outer wall at $Ld$ with L>1 gives $Q_L=\cosh((L-1)\sqrt y)/\cosh(L\sqrt y)$ and $m=L-1/2$. At $y=10^{-6}$ the locked $g/a_*$ is .0010005. A wall at 100 gives .010084. A finite experiment can approximate a finite range, and moving the wall removes that floor. If attempts stop on the first mark as well as at absorption, the observed time per attempt can be finite at b>0. The **unmarked** exposure still has infinite mean. The proof is scoped to a source-independent exposure with marks proportional to b. It does not rule out nonlinear rates, critical dynamics of infinitely many records, or a different force principle.

The shared-time construction has a further prediction. Prepare two tagged co-directed sources using one exposure U, each with y=1. Their no-mark indicators have covariance $e^{-\sqrt2}-e^{-2}=.10778145$. Independent exposures instead give zero at identical single-source calibration. The marked-process test and a separate reciprocal force readout can distinguish different missing assumptions. Neither requires a galaxy catalogue.

## 4 • Even a conservative field does not force the answer

[Independent action counterexample](rival.md) grants the factor, both full asymptotic expansions, universal coupling, attraction, convexity, and the transition value and slope. A local conservative action in three spatial dimensions still differs by $4a_*/81$ at y=2. This attacks uniqueness even when a test-particle's mass cancels and momentum is conserved. Translation-invariant dynamics can provide recoil, while a prescription to boost the tracer alone has no such guarantee.

There is an additional geometry check. For $\Phi_b=(x^2+2y^2)/2$ in dimensionless planar coordinates, the Newtonian vector is $(-x,-2y)$. At (1,1), $\nabla|\mathbf g_b|=(1,4)/\sqrt5$, so the out-of-plane curl of $\nu(|\mathbf g_b|)\mathbf g_b$ is $2\nu'(\sqrt5)/\sqrt5$. The interpolation has nonzero derivative. A literal vector rescaling fails generic conservativity. This is not an objection to using the empirical *radial* rule in a plane of symmetry. A field completion must solve for geometry and boundary conditions. An exact spherical relation alone would still leave that step open.

## 5 • What is original here?

The horizon temperature, Milgrom's thermal inertia proposals, the Poisson transform, first passage and nonlinear potential actions are prior art. [Verlinde](https://arxiv.org/pdf/1611.02269#page=39), Eqs. 7.40–44, uses a saturated spherical relation $\int_0^r G M_D^2(r')/r'^2\,dr'= a_0 rM_b(r)/6$. Differentiation gives
$$g_D^2=(a_0/6)b[1+d\ln M_b/d\ln r],\qquad g=b+g_D.$$
The coefficient for a point source is $a_0/6$ with $a_0=cH_0$ in the late de Sitter approximation. Even **for the same radius**, the lock/Verlinde deep-scale ratio is $3/\pi$. Granting identical deep scales still gives $g/b=2$ for the additive law at transition versus $1/(1-e^{-1})$ for the lock. Extended sources add a profile term. [Lelli, McGaugh and Schombert](https://arxiv.org/abs/1702.04355) find tension with independent stellar mass-to-light estimates and an expected radius correlation absent in their analysis. Those published findings concern that prescription. They are not our score.

Our contribution to this campaign is the conditional first-passage reconstruction with its rate and finite-mean tests, joined to a compact counterexample at the action level. No claim of priority for the mathematical ingredients. [Lean](Work.lean) covers the finite algebra, product obstruction, exposure inequality and cost bound. [Z3 and symbolic replay](records.log) check the stated bookkeeping and the two backward equations. Brownian modeling, continuum dynamics and the interpretation as a force are separate premises.
