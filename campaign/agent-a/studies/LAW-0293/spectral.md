# What stable light requires of a local charged multiplet

**Analytical result with [Lean scalar certificates](Cone.lean).** Consider any finite set of complex spin-zero fields with a common electric charge on a stationary homogeneous 3+1 dimensional background. Set ℏ=c=1. With Hermitian matrices use

$$D(E,p)=A+|p|^2-E^2+2EB+2p\cdot T.$$

The conjugate pencil reverses E and p and complex conjugates the internal vector. Assume $D(0,p)>0$ for all p. The unit quadratic part gives the metric characteristics. One local realization uses covariant time and space derivatives shifted by $iB$ and $iT_i$ respectively, in phases with plane wave $e^{-iEt+ipx}$. Choose bare squared mass $A+B^2-\sum T_i^2$. Minimal electromagnetic coupling fixes the tree current. Positivity of the stationary quadratic energy follows by completing the canonical momentum square and using the assumed spatial positivity. This assumption alone need not give global stability on all perturbed reference backgrounds.

## Exact threshold with no preferred momentum sharing

For each unit internal vector u let a,b,t be its expectations of A,B,T and let $\mu_u^2=a+b^2-|t|^2$. Taking p=−t gives $\mu_u>|b|$. The lowest positive energy is the minimum of $b_u+\sqrt{\mu_u^2+|p+t_u|^2}$ over u. Each scalar quadratic is positive from zero up to its first positive root. Their common positivity interval ends at the minimum. No simultaneous diagonalization is used.

For total momentum K n take two independent unit vectors u,v and set $\Delta b=b_v-b_u$, $\Delta t=t_v-t_u$. The two shifted daughter momenta add to $K n-\Delta t$. The triangle inequality in four Euclidean coordinates (mass and three momenta) is saturated by distributing this vector in proportion to the two μ's. Minimize last over u,v. The exact free lower edge is

$$\min_{u,v}\left[-\Delta b+\sqrt{(\mu_u+\mu_v)^2+|K n-\Delta t|^2}\right].$$

No pair has energy **below** a metric photon anywhere up to K iff for every u,v

$$2K(|\Delta b|+|\Delta t|)\le(\mu_u+\mu_v)^2+|\Delta t|^2-\Delta b^2.$$

Indeed interchange u,v and choose the best direction before squaring. For positive spread the quotient of the right side by twice the spread is a trial cut. The infimum is the exact first cut. A strict violation gives on-shell energy equality elsewhere by continuity and growth at large opposite momenta. Actual decay requires a vertex. Restrict to allowed sectors if another quantum number is exactly conserved.

**Rigidity.** Closure at arbitrarily large K forces all expectations of B and each T to be constant. Polarization gives scalar matrices, hence a constant energy and momentum translation of ordinary relativistic dispersion. Lean proves the window equivalence and arbitrary-index expectation rigidity. Matrix polarization and minimization are analytical. Closure to finite K bounds each spectral diameter by $2(\|A\|+\|B\|^2)/K$ using $2\mu_u\mu_v\le\mu_u^2+\mu_v^2$.

**Bound insensitive to heavy spectators.** For orthogonal unit u,v write $L_j=\langle j|(A+B^2)|j\rangle$. Apply the window to the normalized superpositions $u\pm t e^{i\phi}v$ with real t>0. Align the phase with the off-diagonal entry of $B+n\cdot T$. The expectation difference has magnitude $4t|H_{uv}|/(1+t^2)$. Bounding the right side by twice the sum of L in the two trial states gives $2Kt|H_{uv}|\le L_u+t^2 L_v$. Optimize and average over ±n to obtain

$$K^2(|B_{uv}|^2+|T_{n,uv}|^2)\le L_u L_v.$$

In the [two-field example](vertex.md) this gives $K\le\sqrt{85}/2=4.610$ while the exact cut is 4. In the [previous isotropic family](../LAW-0292/repairs.md) the central and longitudinal superpositions with opposite satellite ratios ±1/M give $K=M/d=2+1/d$, saturating the old result.

## Why the centered kinetic slope cannot hide curvature

Assume a simple lowest root of each sign at rest, $c+m$ and $c-m$, and zero drift. Both endpoint matrices are positive semidefinite. Put $C=B-cI$ and $D_\pm=D(c\pm m,0)$. For the positive normalized kernel vector u,
$D_-=D_+-4mC$ implies $b=\langle C\rangle_u\le0$. Write P for the orthogonal complement, $R=(P D_+P)^{-1}$ there and $z=2PT_n u$. Expand the Schur complement on a ray. The coefficient α of $p^2$ in $(E-c)^2$ obeys

$$\alpha(m-b)=m(1-z^\dagger Rz).$$

Thus α≤1. Equality requires b=0 and z=0. Positivity then gives $D_-u=0$ and $Cu=0$. Zero drift supplies the remaining diagonal entry of $T_n u=0$. The ray is an exact shifted hyperbola on this branch up to a crossing. Reverse B and T for the antiparticle. This extends the parent slope obstruction to noncommuting temporal mixing. It does not exclude all higher-derivative systems.

**Quantitative check.** Let $E-c=m+q p^2+O(p^3)$, $q=\alpha/(2m)$, $w=2PCu$, $M=2PT_nP$, $N=2P(C-m)P$. Expanding the inverse heavy block through second order gives the quartic coefficient Q in centered energy squared,

$$(m-b)Q=-bq^2-m\|R^{1/2}(qw-MRz)\|^2+m z^\dagger R(I+qN)Rz.$$

The identity in the last term comes from the spatial principal part of the heavy block. It is needed even with B=0. Put $D=2(\|A\|+\|B\|^2)/K$, so $\|C\|,\|T_n\|\le D$ by the opposite rest signs and zero drift. For $g=1/\|R\|>4mD$, the complementary block of $D_-$ has gap at least $g-4mD$. Its zero Schur complement gives $-b\le4mD^2/(g-4mD)$. For $0\le\alpha\le1$,

$$|Q|\le\frac{D^2}{m^2(g-4mD)}+
\frac{(D/m+4D^2/g)^2}{g}+
\frac{4D^2(1+D/m)}{g^2}.$$

This is an inverse-square bound for fixed masses, norms and gap. It weakens near degeneracy. It requires kinematic closure, a stronger premise than long-lived light.

## Beyond the quadratic model

**Conditional analytical extension suggested by the mathematical reviewer.** Assume a tempered, microcausal two-point commutator with nonempty support in the union of a positive spectrum and the reflection of an opposite-charge positive spectrum. Assume every such pair satisfies $E_+(p)+E_-(q)\ge|p+q|$. For each direction n one can insert a constant $c_n$ between $\sup_q(n\cdot q-E_-(q))$ and $\inf_p(E_+(p)-n\cdot p)$. In an isotropic problem a single constant works by rotations. Shifting the energy origin then gives the spacelike spectral gap needed by [Bros and Epstein, Property C](https://arxiv.org/abs/hep-th/0204118). Their theorem constrains isolated shells and spectral edges, not arbitrary resonances.

For anisotropic support use ±axis i, $b_i=(c_i+c_{-i})/2$, $t_i=(c_{-i}-c_i)/2$. On that plane the gap is $|E-b_i|<|p_i-t_i|$. Smear transverse momentum against any smooth compactly supported test function in a small ball. The projected commutator remains causal in 1+1 since spacelike separation in the projection is spacelike for all transverse separations. The translated gap is uniform. Under the two-dimensional Property C hypotheses any further open gap times such a ball propagates along the translated boost orbits. Arbitrary smears recover support invariance. Center the spatial axes at t. For a smooth isolated graph use the following test. Tangency gives $(E-b_i)E_i=p_i$. Cross differentiation forces $(b_i-b_j)E_{ij}=0$. Different centers would require $E_iE_j=0$ on an open set, impossible. Hence a common b and ordinary shifted shell follow there. This reasoning assumes a smooth exposed branch. It gives no conclusion for a charged infraparticle without the required local interpolating field, or a detector probing only selected transitions.
