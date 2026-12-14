# Conditional extension of the geometry F-term test

Assume the local holomorphic effective theory has one differentiable superpotential $W(z,u)$, with z the varying complex-structure moduli and u the bundle variables. Require that $W_u=0$ and its linearization encode bundle integrability, including the compensating variations in the [Atiyah calculation](motion.md). This assumption excludes an independently added bundle potential or a mismatch between physical fluctuations and the deformation complex.

Along either pure nonzero $a_{16}$ or $a_{23}$ family let z be fixed and $u=u(t)$. Then $W_{uu}u'=0$. For each geometry velocity $\nu$ the compensator v obeys $W_{uu}v+W_{uz}\nu=0$. By Hessian symmetry,

$$\frac{d}{dt}(\nu^T W_z)=(u')^T W_{uz}\nu=-(u')^T W_{uu}v=0.$$

Thus the geometry gradient is constant on the connected pure branch and equals the base value by continuity. If $W_z=0$ at the base, it remains zero there. This argument is valid even when a compensator has a pole at the base. It requires no canonical normalization. It does not prove isolation or stabilization. For supergravity one also needs the Kähler-covariant F terms, which coincide with the holomorphic equations at $W=0$. The value of W is constant on the same family because $W_u=0$ and z is fixed. Flux, higher corrections, other moduli and a nonzero base W require separate physics.

## Joint family at 0111

There is a second argument conditional on the standard cyclic deformation pairing. In a trivialization of the resolved complex the geometry derivative of the integrability residual at fixed cochain is $U\alpha$, with $U=\partial_z d$. The base differential squares to zero throughout the parameter family and the product uses fixed monomial composition. An alternative extension of the chosen representative adds a twisted exact term. Assume the mixed Hessian on a bundle tangent is the Serre pairing of that tangent with this obstruction class, as in the classical holomorphic Chern–Simons model. Derivatives of the pairing multiply a zero residual on shell.

For the four directed cochains $a_i$ and each of ten spanning variations, both $a_i$ and $U a_j$ map A to B and vanish on B. The [cochain check](triangular.log) verifies both ordered products vanish, including all Koszul terms. For any curve in the four-plane this gives
$$\partial_t W_z = \mathrm{Tr}(\dot\alpha\, U\alpha)=0.$$
Hence the complex-structure F terms retain their base values throughout the small joint family under this pairing assumption. This does **not** assert that $U\alpha$ is exact for a mixture. The vanishing of a pairing on four tangents is weaker than vanishing of the full Atiyah obstruction. A physical mixed Hessian with an additional term would invalidate this extension.
