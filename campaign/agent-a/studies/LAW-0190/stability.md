# Which vacuum supports the pair?

[Design](protocol.md) · [Pole calculation](pole.md) · [Finite-N tests](cost.log) · [Lean](Pair.lean) · [Z3](checks.py)

## One path measure

Use a periodic four-dimensional box of V corner sites, with unit coarse steps and half-grid compact U(1) links. A fine link carries charge-one transport. For each of two flavors there are N complex components. On every nonempty k-face put charged auxiliary centers and use the [LAW-0189 action](../LAW-0189/fields.md), with $h=.25$, weight $1.5\,2^k/81$ and normalized complex Gaussian center measure. Each squared difference uses one of the equally weighted corner-to-center shortest paths. Eliminating centers gives the same operator for every flavor and replica,

$$
 H_U=(m^2+1.5)I-K_U,\qquad
 K_U=\frac{1.5}{81}\sum_{S\subseteq\{1,2,3,4\}} 2^{|S|}B_S^\dagger B_S .
$$

The empty S contributes its canceling diagonal. Each $B_S$ averages the $2^k k!$ transported corner values. Jensen's inequality and translated incidence give $\|K_U\|\le1.5$, $H_U\ge m^2 I$. At trivial connection $H_0(k)=m^2+1.5[1-\prod_\mu (2+\cos k_\mu)/3]$. Denote $G_U=H_U^{-1}$ and $B_0=(G_0^2)_{xx}$. The gauge term is $N\beta_0\sum_f(1-\cos F_f)$, with β₀=2,4 and the induced-only control zero. No elementary speed is adjusted. The four axes are equally weighted by assumption.

## First attempt and its failure

Let $\rho_i=\|\phi_i\|^2$ and $O=\phi_1^\dagger\phi_2$ at each corner. An attractive contact $-g|O|^2/N$ stabilized by $g(\rho_1+\rho_2)^2/(2N)$ is bounded. That inequality says little about the phase. Let $I(y)$ and $J(y)$ be the normalized momentum integrals of the inverse and log of the free kernel at mass squared y. Set the bare mass squared $b=m^2-2g I(m^2)$ to realize the proposed symmetric saddle. A homogeneous flavor splitting x gives

$$
 V(x)=x^2/g+\sup_{y\ge x}\{J(y-x)+J(y+x)-(y-b)^2/(2g)\}.
$$

The supremum implements the repulsive density constraint. Its objective is concave. At $y=x$ the condensate density is $(x-b)/g-I(0)-I(2x)$. If this is nonnegative the maximum is there. Equivalently the density equation is satisfied by adding this nonnegative occupation to the zero mode. These are thermodynamic saddle statements. Even a single admissible x with lower V defeats the proposed unbroken global minimum.

At x=.3 all four checks admit the condensate. $V(x)-V(0)$ runs from −.05846 to −.04835. The largest 30-to-48-node change among [tabulated quantities](vacuum.log) is below $3.3\times10^{-7}$. The [independent density test](geometry/README.md) also varies the repulsive coupling on the calibrated branch. We exclude the conventional symmetric solution in these tests. The metastable bubble would have given appealing speeds.

## A local bounded completion

Instead use the positive mass m directly and introduce a **neutral complex field without kinetic term** σ on each corner. Add

$$
 \sum_x\left\{ N\left[\frac{|\sigma_x|^2}{g}+\lambda f(u_x)\right]-2\Re(\bar\sigma_x O_x)\right\},
 \qquad u_x=\frac{|\sigma_x|^2}{m^4}<1,\qquad
 f(u)=-\log(1-u)-u .
$$

Use flat area measure for σ on this open disk. The primary barrier coefficient λ=1 is a new physical premise. For fixed σ the charged block is positive since $\|\sigma\|_\infty<m^2$. Its diagonal entries are $H_U$ and its off-diagonal entries are minus S and its adjoint for $S={\rm diag}(\sigma)$. This site interaction preserves the positive slab transfer argument. It multiplies each outer slice by equal real positive square-root weights, leaving the midpoint factorization intact. No comparable assertion follows for an arbitrary nonlocal charged dressing.

Integrating the charged fields gives a change in effective action divided by N at fixed U of

$$
 \Delta=\sum_x[|\sigma_x|^2/g+\lambda f(u_x)]-
 \sum_{j\ge1}\frac1j {\rm Tr}\,[(G_U S G_U S^\dagger)^j].
$$

The trace is nonnegative because the product is similar to $X X^\dagger$ for $X=G_U^{1/2} S G_U^{1/2}$, with norm less than one for X. The Neumann expansion in $K_U$ gives $|(G_U)_{xy}|\le(G_0)_{xy}$ entrywise by the triangle inequality on charged paths. For any j, expand the trace into closed walks. Each walk has $2j$ factors $|\sigma_{x_i}|$. Bound their product by the arithmetic mean of $|\sigma_{x_i}|^{2j}$. Cyclic summation and translation invariance of the dominating walk give

$$
 {\rm Tr}\,[(G_U S G_U S^\dagger)^j]\le a_j\sum_x u_x^j,\quad
 a_j=m^{4j}(G_0^{2j})_{xx}.
$$

These numbers decrease because $0<m^2G_0\le I$. In particular $a_1=m^4B_0$ and $a_2<1$ on a nontrivial periodic box. With $\kappa=1/g-B_0>0$ and $\lambda\ge a_2$,

$$
 \boxed{\Delta\ge\kappa\sum_x|\sigma_x|^2+(\lambda-a_2)\sum_x f(u_x)} .
$$

This holds for arbitrary gauge fields and nonuniform σ. The separate difference $2\,{\rm Tr}\log H_U-2\,{\rm Tr}\log H_0$ is a sum of nonnegative closed-loop costs. The [plaquette lower bound](induced/README.md) makes its gauge content explicit. Thus the flat trivial-link, zero-σ configuration minimizes the large-N action, including the Wilson-free case, with gauge degeneracy allowed. The finite-volume bound uses **that volume's** $B_0$. The main calibration uses its vacuum limit. A small thermal box can reverse the margin, as [actually observed](axis/README.md). Statements about vacuum propagation use boxes large enough to retain the positive margin, N large at fixed m and a subsequent continuum scaling. No uniform finite-N saddle expansion is assumed.

## An exact finite-N cost of the same barrier

Let $C=(N/V)\langle\sum_x|\sigma_x|^2\rangle$. For $\lambda>a_2$, integrate by parts under a common radial scaling $\sigma\mapsto\sqrt t\,\sigma$. The Jacobian is $t^V$. The action bound removes the surface term at the disk edge. This can also be done on each radial ray before averaging directions, since the coefficients of the effective action on the ray are nonnegative. The gauge weight is unchanged. With $T_j={\rm Tr}[(G_USG_US^\dagger)^j]$, the result is

$$
 V=N\left\langle\sum_x|\sigma_x|^2/g-T_1+
 \sum_{j\ge2}\left(\lambda\sum_xu_x^j-T_j\right)\right\rangle.
$$

Keep only j=2 above the quadratic term. Jensen over sites and the field distribution gives

$$
 \boxed{1\ge\kappa C+\frac{(\lambda-a_2)C^2}{N m^8}},\qquad C<Nm^4.
$$

In the flat Gaussian limit the normalized covariance is $\Gamma^{-1}$, with $\Gamma=1/g-B(P)$ on real Euclidean momenta. Positivity of the bubble implies $C_{\rm Gauss}\ge g$. Thus retaining even 90% of this **lower bound** requires $N\ge(\lambda-a_2)(.9g)^2/[m^8(1-.9g\kappa)]$ as well as the disk bound. This is a necessary condition for a particular local fluctuation, **not** a lower bound on the number of species for every possible bound state. The local term includes contact power. A narrow infrared feature could carry only a small fraction of it.

| m | Required N from disk | From radial bound, λ=1 | From radial bound, λ=2a₂ |
|---|---|---|---|
| .1 | 7.90×10³ | 6.50×10⁷ | 112 |
| .05 | 1.11×10⁵ | 1.29×10¹⁰ | 1.36×10³ |
| .025 | 1.60×10⁶ | 2.65×10¹² | 1.75×10⁴ |
| .0125 | 2.34×10⁷ | 5.62×10¹⁴ | 2.32×10⁵ |

The softer barrier is exploratory, evaluated in the vacuum limit. It retains the saddle bound with a mass-dependent input. The disk condition still dominates it. The [one-cell integral and matrix controls](cost.py) check the scaling identity directly and the cycle bound in finite phase-weighted matrices. The latter have a flat face symbol with arbitrary phases on the coarse entries, a larger mathematical class than actual half-link backgrounds. They only test the domination argument. The finite-N estimate, together with the elementary photon residue $1/[N(\beta_0+Z_\gamma)]$, makes an extrapolation to finite-strength electromagnetism hazardous.
