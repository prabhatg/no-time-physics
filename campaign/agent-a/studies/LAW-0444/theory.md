# From exchange order to a conditional spatial metric

[Primary lock](gate.md) · [Prior comparison](review.md) · [Exact reductions](Work.lean) · [Solver](solver.py)

## H8 fails before fitting

Use the same marked event DAG for two tags. Each completed cell update takes a moving fast tag, a moving slow tag and a local store. Send the fast input and old store one site forward, and put the slow input in the new store. This is a permutation. A slow tag takes two updates per spatial hop. All inputs come from the previous cut, and distinct cells write distinct output slots. It is reversible, preserves total tag number, and the tag sector can be coherently superposed. The printed log is a diagnostic and is unnecessary for evolution. Adding record copies would need memory and a reset budget.

Disjoint maps commute. Any two linear extensions of this finite partial order differ by adjacent swaps of incomparable events. Thus the full marked history indexed by event is identical. In [the three-site ring](dynamics.py), all 216 layer-respecting schedules produce one record set. The general argument also allows interleaving layers when inputs are ready. The evaluation sequence is excluded from the records. If an observer logs wall-clock service order, invariance need not hold. Two swaps sharing the middle site give different results on a lone tag. This control tests whether ordering was actually observable.

An unwrapped tag moves at one or one half hop per layer, even at its first front. The term "independent" is defined by ports and predecessors, without assuming spacetime separation. Changing the routing, multiplying all time and length conversions by the same constant, or inserting a local mass rotation of any angle on another wire leaves disjoint commutation intact. The last change also varies a dimensionless frequency ratio. No numerical grain L, even as a ratio to a reference Compton length, follows. There is no metric degree of freedom obeying an Einstein equation in this example. Requiring all schedules on a given DAG to agree is weaker than comparing graph-changing rewrites with equivalent endpoints.

A continuous interacting counterexample strengthens this point. Use the two fields and potential of [the experiment](lab.md) with unequal gradient coefficients. The bracket below vanishes for disjoint lapse supports for any coefficients, yet at overlap its two weights are 1 and 16/25. No common shift can reproduce it. Equivalently, already the normal-normal relation required by the proposed gravitational constraint algebra fails. The independent-event condition tests the part of the algebra where the distinction disappears.

## H8+ adds a physical condition

What can make the old shared shift necessary? In a homogeneous isolated patch require **the commutator of a uniform and a linearly varying local advance to generate a conserved flow**. In energy language the energy centroid of a freely evolving isolated packet has constant velocity. This is proposed as an additional inertial principle. Total energy conservation alone does not imply it. We supply an affine chart of commuting port labels, canonical phases and momenta, a local energy split, common lapse calibration and a continuum derivative. Axes are not assumed orthonormal. The theory is for unconstrained physical amplitudes, not arbitrary metric or gauge components.

Let q map the spatial patch to a connected configuration manifold with positive metric G. Write $v=G^{-1}p$, $w_a=\partial_a q$. Use the fixed density
$$
H[N]=\int N\left[\frac12 G(v,v)+\frac12\sum_{ab}G(w_a,C^{ab}(q)w_b)+V(q)\right] d^dx .
$$
Assume smooth uniformly regular coefficients locally, $C^{ab}=C^{ba}$ self-adjoint in G and a strictly positive gradient form. No higher derivatives, odd velocity terms or extra reservoirs. Data are arbitrary smooth localized packets with vanishing boundary terms, or periodic data for the integrated current. The affine moment itself uses a nonperiodic chart. For a ring use the integral of the local current directly.

With $\dot q=\delta H[1]/\delta p$,
$$
\{H[N],H[M]\}=\int (N\partial_a M-M\partial_a N)G(v,C^{ab} w_b).
$$
Only derivatives of the smearing survive. Define $D^a=\int x^a h$ and $J^a=\{H[1],D^a\}=\int G(v,C^{ab} w_b)$. The integrated physical energy flux is $-J^a$. Require $\dot J^a=0$ on all data. Unlike [0289](../LAW-0289/ward.md) we do not impose $\dot D^a=c^2P_a$ or name its conserved charge. Unlike [0443](../LAW-0443/cone.md) we do not impose the shift bracket. The premise still uses more structure than a partial order.

### 1. A variable speed matrix must be parallel

Fix a,b. Let $C=C^{ab}$ and $T(X,Y,Z)=G(Y,(\nabla_X C)Z)$ with the Levi-Civita connection of G. T is symmetric in its last two arguments. The coefficient of terms quadratic in initial velocity in $\dot J^a$ is the sum over b of
$$
\int [T(v,v,w_b)-T(w_b,v,v)/2].
$$
Indeed $\nabla_t v$ is independent of v by the mechanical equations, $\nabla_t w_b=\nabla_b v$, and integration of $\partial_b G(v,Cv)$ gives the second term. Scale and localize v at fixed initial q, then vary the first spatial jets independently. Thus $2T(v,v,w)=T(w,v,v)$. Polarizing and cycling the three arguments gives $x=y+z$, $y=z+x$, $z=x+y$ for the three cyclic values. They vanish. This proves $\nabla C^{ab}=0$ entrywise.

### 2. Conversion removes independent cones

Take v=0 and vary q along only coordinate b. With parallel coefficients, the gradient contribution to $\dot J^a$ vanishes for a one-direction periodic profile stretched to arbitrarily long wavelength in the limit. It scales as inverse wavelength squared after integrating one period, whereas the potential term is independent of wavelength. Thus every closed target-space loop must obey
$$
\oint dV(C^{ab}dq)=0 .
$$
We use arbitrary periods, or long packets with constant ends and negligible transverse boundary per unit volume. Small loops imply the one-form is closed. Covariant differentiation and self-adjointness give $[G^{-1}\nabla^2 V,C^{ab}]=0$ at every point. Noncontractible loops can also test global periods. In one spatial dimension the parallel gradient contribution is exactly an integrated derivative.

Suppose there is **no nontrivial parallel orthogonal splitting** preserved by the raised Hessian everywhere. Spectral subbundles of a parallel self-adjoint matrix are parallel, with constant eigenvalues. A nonscalar $C^{ab}$ would give the forbidden splitting. Therefore
$$
\boxed{C^{ab}=g^{ab}I,\qquad
\{H[N],H[M]\}=P[g^{ab}(N\partial_b M-M\partial_b N)]}
$$
where $P[\xi]=\int p_i\xi^a\partial_a q^i$. Conversely with constant positive g this J is a linear combination of translation charges and is conserved. With the chosen Poisson convention P acts on q as a positive spatial derivative. The principal symbol is $\omega^2=g^{ab}k_a k_b$ for every amplitude. Masses and group velocities at finite wavelength need not agree.

**Two concrete tests of irreducibility.** For $G=I$ in the lab example, the Hessian at (0,0) is diag(16,25), making every commuting symmetric matrix diagonal. At (1,1) the off-diagonal entry 2 forces equal diagonals. Alternatively a two-dimensional target with nonzero sectional curvature somewhere has a curvature endomorphism proportional to a rotation at that point. A parallel symmetric C must commute with it and hence is scalar, even for constant V. A coordinate cross term alone is insufficient. Rotate a pair of uncoupled quartics and their unequal speeds through 45 degrees. The potential now looks mixed but the rotated projections are still parallel and preserved.

### 3. What geometry does this buy?

A measured squared-frequency form Q(k), after removal of mass, determines $g^{ij}=[Q(e_i+e_j)-Q(e_i-e_j)]/4$ for i≠j. Axis measurements alone miss this. Identity and the matrix with unit diagonal and 1/2 off diagonal in two dimensions give axial values one, yet $Q(1,1)$ is 2 versus 3. With a clock scale and calibrated port covectors the inverse matrix gives a continuum travel-time ruler. It is not a shortest-hop metric and no meter follows. A prescribed clock conversion and the same g on fundamental spacetime give identical readings.

This derives the matter part of **one** bracket in a uniform patch. For a fixed background, a general spatial transformation of q,p alone leaves uncanceled stress terms in the mixed bracket because the background has not been transformed. There is no dynamical spatial metric or Hamiltonian constraint setting H to zero. A uniform energy shift is invisible to the argument. Even changing $h\mapsto h+\epsilon\partial_x^2 F(q)$ leaves all affine moments and the unforced dynamics unchanged for localized packets. A curved lapse instead changes its coupling by $\epsilon\int N''F$. For $F=x_\mathrm{field}^2 y_\mathrm{field}^2$ pure-channel tests miss this, while a cosine lapse and overlapping fields can resolve it if an apparatus couples to that specified local density. A density convention alone is not a force. Thus the result gives neither Einstein dynamics nor universal coupling to a gravitational source.

## Strong tests beyond the classical derivation

**Resonant collisions.** For canonical free particles $E_i^2=m_i^2+c_i^2 k^2$ the physical current per particle is $E_i\partial_k E_i=c_i^2 k$. Two distinguishable species with incoming k,−k and outgoing −k,k conserve energy and momentum for any masses. The current changes sign. A nonzero elastic reflection matrix element forces $(c_1^2-c_2^2)k=0$ if this charge is conserved and additive on separated particles. At the frozen masses and k=5 the currents are ±9/5. In the free degenerate block the first-order commutator $[H_0,J_1]$ vanishes whereas $[V,J_0]$ need not. A regular local density improvement by a divergence giving a total time derivative cannot change the diagonal free current in this block. This extends the [0289 resonance argument](../LAW-0289/ward.md) to interspecies exchange. Singular improvements, a background carrying recoil, bound states, vanishing amplitudes, or a non-additive asymptotic charge evade it. No claim of protection to all loop orders.

**Derivative counterexample.** In 1+1 set $u=\dot x,v=\dot y,r=x',s=y'$, $W=us-vr$ and
$$
\mathcal L=(u^2+v^2-r^2-s^2+\kappa W^2)/2-\lambda y^4[2+\cos(x/f)] .
$$
Compare κ≥0 to κ=0. This separate pump family has the same static energy, homogeneous motion and vacuum quadratic response for all κ. The velocity Hessian is identity plus a positive rank-one term and energy is the sum of positive kinetic, gradient, wedge and potential terms. The potential has no fixed orthogonal decomposition, as seen by its diagonal Hessian at x=0,y≠0 and a mixed Hessian at $x=\pi f/2,y\ne0$. Nevertheless $\pi_x r+\pi_y s=ur+vs=-u\mathcal L_r-v\mathcal L_s$. The **full common matter shift and conserved integrated current** survive. On a rolling patch $x=Ut,y=0$, the linear speeds are one and $\sqrt{1-\kappa U^2}$. At $\kappa U^2=0.36$ the second is 0.8. Prepare compact initial data matching the patch and read before edge arrivals. Work in the hyperbolic branch, including the stated timelike patch. The background stores energy $U^2/2$ per length. This is a characteristic split on a prepared state, not a split of the vacuum cone or proof about ultraviolet fronts. It defeats extension to arbitrary derivative interactions.
