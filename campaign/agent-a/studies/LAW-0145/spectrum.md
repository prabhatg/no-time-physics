# What survives the Wilson line?

## Vacuum and projection

Use the large-radius, classical bundle limit of the heterotic setup in [0144](../LAW-0144/geometry.md), with visible bundle the tangent bundle, hidden bundle trivial, fixed interior polarization, and no five-branes. Use a **new** order-three flat gauge holonomy. We neglect instantons, soft breaking, additional superpotentials and corrections to the stability and mass equations. Complex structure is held fixed. Matter multiplicities here count chiral superfields before breaking trinification. There is no assignment to measured low-energy families.

On two smooth cubic surfaces S,T with $A=-K_S$, $B=-K_T$, take the anticanonical hypersurface $X=(F=0)$ in $S\times T$. The representative calculation uses
$$\sum x_i^3=\sum y_i^3=0,\qquad F=\sum_{i=0}^3 f_i x_i y_i.$$
Take $f_i=1$ as a baseline. The generator acts with weights $(0,0,1,-1)$ on x and opposite weights on y modulo three. This is the Fermat construction of [del Aguila, Masip and da Mota, Eqs. 2–4](https://arxiv.org/pdf/hep-ph/9406364), after reordering coordinates and shifting all weights on each factor by opposite constants. The projection is of the [Greene–Kirklin–Miron–Ross type](https://inspirehep.net/literature/18667). The special coefficient and charge conventions are specified here.

Smoothness check for nonzero diagonal entries. Gradient dependence would require $f_i y_i=\lambda x_i^2$ and $f_i x_i=\mu y_i^2$ with nonzero multipliers, hence the two supports coincide and $\sum_{\rm support} f_i^3=0$. Positive real weights exclude it. Each cubic has three fixed points on its repeated-weight line. The isolated coordinate eigenpoints miss the surface. A fixed pair on X would require $f_0^3+f_1^3=0$. The residue is invariant. The surfaces are simply connected and X is ample, so Lefschetz and the free action give $\pi_1(Y)=\mathbb Z_3$ for $Y=X/\mathbb Z_3$. All comparisons with lower ranks in the code test only a linear map.

Write representations of $SU(3)_C\times SU(3)_L\times SU(3)_R$ as
$$27=L(1,3,\bar3)+Q(3,\bar3,1)+Q^c(\bar3,1,3).$$
The diagonal center acts trivially. Choose $(\omega I,I,I)$ with $\omega=e^{2\pi i/3}$. This has order three even modulo that center. It acts on $(L,Q,Q^c)$ with exponents $(0,1,2)$. In the 78 the three adjoints survive while $(3,3,3)$ and its conjugate have nontrivial phases. The surviving connected gauge group is $SU(3)^3/\mathbb Z_3$ with 24 generators. The flat connection has zero curvature. For this quotient $H^4(Y,\mathbb Z)$ has no torsion by the orbit-lattice calculation in [0144](../LAW-0144/rivals.md), so the torsion ambiguity in a flat bundle's degree-four class cannot shift the cohomological anomaly here.

## Counting twice

Use triples of multiplicities for characters $1,\omega,\omega^2$. The two nontrivial multiplicities happen to coincide.

1. Each cubic has Picard rank seven and topological Lefschetz trace $3-2=1$ on degree two, giving $(3,2,2)$. The cover has $(6,4,4)$ in $H^{1,1}$. Its Euler characteristic is −18. The equivariant holomorphic index of $TX$ vanishes on nonidentity elements because the action is free. With $H^0(TX)=H^3(TX)=0$ and $H^2(TX)$ dual to the divisor sector, $H^1(TX)$ exceeds $H^2(TX)$ by three regular representations, giving $(9,7,7)$.
2. The cubic polynomial space has $(8,6,6)$. Removing the defining polynomial and infinitesimal projective changes of coordinates together removes $(6,5,5)$, leaving $(2,1,1)$ per surface. The bilinear modulo F has $(5,5,5)$. Their sum again gives $(9,7,7)$. The [normal sequence](deformations.md) explains why these representatives suffice.

Retain products of geometric and gauge phases equal to one. For the conjugates use inverse phases.

| Sector | Copies | Conjugates | Required rank for no pairs |
|---|---:|---:|---:|
| L | 9 | 6 | 6 |
| Q | 7 | 4 | 4 |
| $Q^c$ | 7 | 4 | 4 |

The three separate net indices cancel the cubic non-Abelian gauge anomalies between nodes. The total of **14 bifundamental pairs** is not six complete 27 pairs. The [character calculation](projection.log) agrees with the published charged counts. This argument makes no use of the disputed neutral multiplicity.

## An independent gauge diagnostic

Let $p_i$ be pairs left after masses, in a four-dimensional unbroken supersymmetric window below all lifted pairs and above further breaking, with no additional charged fields. Each bifundamental contributes $3/2$ at each of its two nodes. Using [Martin and Vaughn, Eq. 2.2](https://arxiv.org/pdf/hep-ph/9311340) with $\beta(g)=b g^3/(16\pi^2)$, the three chiral families cancel the vector term −9 at each node. Thus
$$b_C=3(p_Q+p_{Q^c}),\quad b_L=3(p_L+p_Q),\quad b_R=3(p_L+p_{Q^c}).$$
For example $p_L=(b_L+b_R-b_C)/6$. Two differences alone lose any common increase in all three pair counts. The local candidate with two L pairs lifted has $p=(4,4,4)$ and $b=(24,24,24)$. Complete lifting gives $b=(0,0,0)$, identical differences. An independent **absolute** slope $-8\pi^2d(g_C^{-2})/d\ln\mu$ separates them. At one loop positivity of the inverse coupling in the first case requires $\ln(M/\mu)<\pi/[12\alpha_C(\mu)]$ across an unchanged window, with perturbative control deteriorating before the pole. No such window has been identified experimentally. [All 175 rank triples](ranks.csv)
