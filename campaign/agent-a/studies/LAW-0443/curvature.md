# Exploratory stress test after the flat-space result

**The unchanged spectrum fails on exact four-dimensional de Sitter space** if each eigenmode is a free, ordinary covariant Fierz–Pauli field with the same mass as on the flat background. [Higuchi (1987)](https://www.sciencedirect.com/science/article/pii/0550321387906912) excludes $0<m^2<2H^2/c^2$ in inverse-length units because of a negative norm. The massless state is a distinct gauge representation. See also [A LooKK at the Higuchi Bound (2026)](https://arxiv.org/abs/2609.16103) on constraints on gravitational towers.

For H>0, [our continuum](flux.md) has nonzero weight in every open interval above zero sufficiently close to the origin. At small HL/c the incompatible relative visible weight is approximately $\sqrt{2}dLH/c$. Its smallness cannot repair the norm. This is a failure of the specified extension, independent of detector sensitivity. It is not a theorem about all evolving universes or constrained higher-dimensional theories.

## An explicit modification, outside the primary lock

Add one internal component per site. Replace the column of commuting differences D by $(D_1,D_2,D_3,\eta I)^T$ and sum the antisymmetric squares over all six pairs. There is no fourth external coordinate. The yy block becomes $(A+\eta^2)I_4$ and the squared norm of the root coupling at each momentum becomes $\lambda+\eta^2$. Hence
$$
G_\eta(s)=\frac1{s[1+\chi(s+\eta^2)]},
\qquad Z_\eta=[1+\chi(\eta^2)]^{-1}.
$$
The divergence constraint can still be solved at zero energy. For $-\eta^2<s<0$ the bracket is strictly positive, with no additional pole. Hidden modes orthogonal to the coupling also have squared mass at least $\eta^2/L^2$. The band moves to $[\eta^2,2+\eta^2]$ in squared lattice units. On a fixed de Sitter background choose **by hand** $\eta=2HL/c$ to exceed the bound strictly. The massless state survives. Universal coupling to stress via x is still an input. This passes one necessary mass test. It does not prove nonlinear consistency.

A discriminator follows even on a flat test background with η held fixed. The massive density now vanishes as $\sqrt{m-m_{\min}}$ at a positive threshold $m_{\min}=\eta/L$. This follows by shifting the bare cubic density and dividing by E in the resolvent discontinuity. The relative potential tail changes from $1/r$ to a constant times $e^{-m_{\min}r}r^{-3/2}$. The derivative in the force must also be taken. This large-distance flat formula is not an observational prediction at a cosmological horizon. The [finite check](gap.py) tests the shifted Schur identity, exact zero mode and threshold on the four-shell reduction at noncosmological values chosen to expose numerical errors. [Results](gap.log).

This extension introduces a new coupling to curvature and a new internal component. It was added after observing the obstruction. It receives no predictive credit. A changing H makes the diagonalizing transformation time dependent and a background-dependent mass can alter the constraints. Deriving the extra component, or ruling it out, is part of the next problem.
