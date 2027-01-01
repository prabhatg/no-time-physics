# A charge-eight composite delays motion without interference

[Decision](composite-gate.md) · [Checks](composite.py) · [Output](composite.log) · [Earlier rotor](../LAW-0509/loops.md)

The lead supplied the charge penalty and proposed a pinned compensator. This independent review derives its coefficients and tests whether the change in the electromagnetic vacuum as a charge moves can repair them. The contact interaction and the bound on the overlap of vacua with different stiffnesses are exploratory results. This model is a control for the separate phase-interference construction.

## The local law and the protected order

Let an oriented link carry an integer n and let Q be its signed divergence at sites. An elementary move changes one link by one unit with amplitude $-g$ in either direction. Add diagonal costs $u\sum_e n_e^2/2+\Delta\sum_x F(Q_x)/2$, where $F(0)=0$, $F(\pm8)=1$ and all other nonzero charges have F=2. Use $r=g/\Delta\ll1$, $u=O(\Delta r^4)$ and bounded background electric flux in the local expansion. Fix a compensating −8 at a distant site. The charge-eight state near either end of a test link costs $\Delta/2$ apart from the compensator and field. The unperturbed E here denotes the site energy alone.

Moving 8 units from a to an adjacent b needs at least eight changes because each changes $Q_a$ by at most one. At order eight every change must lower $Q_a$ and raise $Q_b$, hence the path is unique on a simple graph. After j changes the charges are $(8-j,j)$ with energy $2\Delta$ for each $1\le j\le7$. Thus the projected matrix element is $-t_8 S_e^8$ or its adjoint, with
$$t_8=\Delta r^8 (2/3)^7.$$
There is no lower-order off-diagonal sequence to fold into this term. This is a local matrix element between link states. The vacuum dressing and the finite-volume static bias are separate questions. For a unit transfer out of a charged vertex into a neutral neighbor the total leading probability in the two virtual one-step configurations is $2r^2/(3/2)^2$, or .00222 per incident bond at .05. The bare eight-charge occupation fluctuates. The suppression is from the number of units moved and a supplied binding rule. There is no cancellation among histories. A low-energy unit assignment to this composite makes a microscopic unit an extra particle of charge $e/8$ with site cost Δ and first-order hopping between neutral sites. Neither Fermi exchange nor the removal of this sector follows.

For a vacuum square there are 16 orders with denominators $(2,2,2)\Delta$ and 8 with $(2,4,2)\Delta$ for each orientation. Since no proper subsequence of a square is closed, the term is $-K\cos(\mathrm{curl}A)$ with $K=5\Delta r^4$. An intermediate boundary at a site already bearing ±8 costs $\Delta/2$ instead of Δ. Summing all 48 orders for each of 81 signed corner assignments gives the following coefficients for the specified F. The last three are local bare matrix elements for prescribed occupations. An embedded many-charge sector can have extra degeneracies.

| Number of charged corners | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $K/(\Delta r^4)$ | 5 | 212/27 | 352/27 | 608/27 | 40 |

The defect thus increases the 12 adjacent plaquette stiffnesses by a factor $k=212/135$. These changes occur at the same order as bulk magnetic stiffness. Treating the moving charge as coupled to a completely homogeneous vacuum misses them.

## A stronger obstruction from second order

Take any even on-site energy E with a target charge q, $b=E(1)-E(0)>0$ and $d_\pm=E(q\pm1)-E(q)>0$. The second-order diagonal corrections per bond, divided by $g^2$, are $-1/b$ for an empty bond, $-\sum_{s=\pm}1/(b+d_s)$ for one occupied end, and $-\sum_{s=\pm}1/(2d_s)$ for opposite charges. Differences at fixed number of well-separated charges cancel the one-site energies. When opposite charges become neighbors the connected contribution is
$$V^{(2)}_{+-}=-g^2\sum_{s=\pm}\frac{(d_s-b)^2}{2 b d_s(b+d_s)}\le0.$$
Equality requires both $d_s=b$. This follows by subtracting twice the one-occupied bond correction from the sum of the empty and doubly occupied ones. The expression assumes distinct single-link intermediate states and that the diagonal corrections have the indicated denominators. Other degenerate channels must be diagonalized as well.

For the chosen F both $d_s=\Delta/2$ and $b=\Delta$. The sign of either occupied endpoint drops out. The connected contribution is $-\Delta r^2/3$ **even for like charges**, overwhelming both the nominal $O(\Delta r^4)$ static Coulomb term and $O(\Delta r^8)$ translation at small r. At r=.05 its magnitude exceeds $t_8$ by a factor 364,500,000. The isolated site energy shifts by $-2\Delta r^2$ in a cubic bulk. Two adjacent sites shift by $-13\Delta r^2/3$. Worse, the flat large-charge cost makes a merged charge 16 at a single site degenerate at zeroth order with two 8s of the same sign. Its local second-order shift is $-6\Delta r^2$ relative to unoccupied bonds, inviting aggregation. Raising the penalties above |Q|=9 removes this specific bare degeneracy without altering the separated eighth-order hop, the single-defect plaquette enhancement or the second-order contact. The contact calculation does not prove a thermodynamic phase.

## Independent compensated doublet

Freeze two equal incoming flux paths of four units each terminating at a pinned compensator, oriented so the sources at a and b have charges $(4+n,4-n)$. The connecting link's electric energy is $un^2/2$. Reflection $n\mapsto-n$ exchanges the two endpoints exactly. At g=0 the minima are $n=\pm4$ at small u. In the odd block n starts at 1. The even block includes zero with a $-\sqrt2g$ first coupling. All other couplings are $-g$. Positive-definiteness bisection of the two tridiagonal blocks with 75-digit arithmetic resolves the half-splitting even when ordinary binary64 subtraction is unreliable. Cutoffs 18 and 24 agree within $10^{-25}$ of the splitting. This tests a restricted active edge, without assuming any charged continuum dispersion.

| r | Half splitting / Δ | Ratio to leading $t_8$ |
|---:|---:|---:|
| .005 | $2.2860\,10^{-20}$ | .999889 |
| .01 | $5.8502\,10^{-18}$ | .999556 |
| .025 | $8.9059\,10^{-15}$ | .997227 |
| .05 | $2.2610\,10^{-12}$ | .988970 |

Extra .02 and .04 checks are in the transcript. The nonzero gap permits coherent exchange in this restricted apparatus, with period $h/(2t_8)$ to leading order. An unequal bias larger than the splitting suppresses the transfer. The external pinned fluxes, symmetry, preparation, clock and readout are physical inputs.

## Does the field following the endpoint freeze it?

In the harmonic, noncompact, static-endpoint approximation let C be lattice curl, B the positive matrix $C^T C$ restricted to the transverse subspace with harmonic zero modes removed, and $B_x$ the same matrix with the affected squares' weights multiplied by k for an endpoint at x and the distant compensator. Put $P_x=\sqrt{B_x}$ and $M=(P_a+P_b)/2$. The vacuum in A coordinates has precision $P_x\sqrt{K/u}$. Let h be the transverse projection of the unit link. The microscopic $S_e^8$ inserts the phase $\exp(i8h\cdot A)$ between these oscillator states. Integrating the Gaussians gives the factor
$$
D W=\frac{(\det P_a\det P_b)^{1/4}}{(\det M)^{1/2}}
\exp\left[-\frac{8^2}{4}\sqrt{u/K}\ h^T M^{-1}h\right].
$$
The oscillator widths change through D, and W measures displacement. The static longitudinal energy must still be included. The three noncontractible zero modes are omitted throughout, a fixed background convention. A compact global flux sector could impose additional conditions.

**Bound uniform in volume within this approximation.** Use a common reference $B_*$ containing the fixed compensator and the four enhanced squares touching both positions. The remaining differences each add at most eight positive rank-one terms. Therefore $B_*\le B_x\le k B_*$, and the determinant ratio of $P_x$ to $P_*=\sqrt{B_*}$ is at most $k^4$. Let $z_i$ be logarithms of the generalized eigenvalues of $(P_b,P_a)$. By square-root monotonicity and min-max,
$$|z_i|\le(\log k)/2,\qquad \sum_i |z_i|\le8\log k.$$
Indeed the positive logs sum to at most $\log\det(P_b/P_*)$ by replacing the denominator with $P_*$. Reverse a and b for the negative logs. Thus $-\log D=\frac12\sum_i\log\cosh(z_i/2)\le\sum_i z_i^2/16\le(\log k)^2/4$. The independent uniform-field reviewer suggested using this quadratic cosh bound.

With $\alpha=8^2\sqrt{u/K}/(4\pi)$, $M\ge\sqrt B$ and cubic symmetry give
$$
-\log W\le \pi\alpha G_L,\qquad
G_L=\frac{2}{3L^3}\sum_{p\ne0}\frac{1}{\sqrt{4\sum_i\sin^2(\pi p_i/L)}}
\le\frac12+\frac7{6L}.
$$
On each centered integer shell of maximum coordinate magnitude j there are at most $24j^2+2$ points with denominator at least $4j/L$. Sum through $\lfloor L/2\rfloor$ and use $1/j\le1$. For $L\ge4$ with nonoverlapping compensation region and the observed α, $DW>.933$. A volume-driven loss of overlap by a factor of a thousand is excluded here. This argument is for a one-link translation with fixed distant compensation, not for overlaps of sectors with distinct net charge.

### Finite volumes, order of limits and matching

To check the same expression directly the script appends a common longitudinal and harmonic positive block to the matrices. That block cancels from D. For the unit edge $a=(0,0,0)$ to $b=(1,0,0)$ and $m=\lfloor L/2\rfloor$, put the compensator at $(-m,m,m)$ modulo L. The homogeneous check compares the transverse variance by FFT against the Fourier sum. The static bias is the **longitudinal contribution alone** $\tfrac u2(Q_a^T G Q_a-Q_b^T G Q_b)$, G the scalar graph inverse on zero-mean functions, $Q_x$ the compensated source. The full bias could also include oscillator zero-point and higher-order changes.

| L | Vacuum change D | Displacement W | DW | Absolute longitudinal bias / $t_8$ at r=.05 |
|---:|---:|---:|---:|---:|
| 4 | .97512 | .99467 | .96992 | 4.68 |
| 5 | .97484 | .99453 | .96951 | 0 by reflection |
| 6 | .97475 | .99445 | .96934 | 1.39 |

At fixed generic separation d the Coulomb gradient is of order $u/d^2$ in the large-volume bulk, versus $t_8\sim r^8$. Take the compensator far away first, use reflection, or make $d\gg r^{-2}$ to suppress this bias parametrically. Near the farthest periodic point the gradient can be smaller by symmetry. Taking small r at fixed nonsymmetric separation can appear to localize an otherwise mobile excitation. The first-order projection in $t_8$ at each fixed L also relies on a finite-volume transverse gap. The uniform overlap bound alone does not justify exchanging the continuum soft-mode limit and the hopping expansion.

Grant the harmonic charge match using the same [recoil inputs as LAW-0509](../LAW-0509/loops.md). With $c_*^2=uK$, single rest energy $M_8\sim\Delta/2$ and projected hopping $t_8 DW$, the ratio $m_{\rm kin}c_*^2/M_8$ tends at this order to
$$
\frac{25(3/2)^7}{DW}\left(\frac{4\pi\alpha}{64}\right)^2
=\frac{.000876939}{DW}.
$$
The uniform lower bound gives less than .000941. This disagrees with the empirical ratio near one even after matching the powers. Charge normalization, local attraction, the available photon bandwidth and the high-energy fractional sector all matter. A complete compact, many-body, infinite-volume charged spectrum remains unproved.
