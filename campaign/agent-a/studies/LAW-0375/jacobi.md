# How much field motion fits inside a diamond?

[Parent derivation](../LAW-0374/diamond.md) · [B review](https://github.com/prabhatg/no-time-physics/pull/792) · [Independent corrections](check.md) · [Jacobi solver](jacobi.py) · [Refinement](jacobi.log) · [Lean](Work.lean)

## Finite version and proof boundary

Use the isotropic, scalar-only plane wave. In dimensionless affine time t put $p=\phi'/M$, $K=p^2/2$, $v=t(1-t)$. The prior analytic result is $F=6\int G(t,t)dt$, G the scalar Dirichlet inverse of $-\partial_t^2-K$, with $F=24V/(\pi T^4)$. In a constant weak pulse $F-1\simeq T^2(\partial_u\phi/M)^2/30$. The excess is a readout of kinetic stress via the expected number of events at fixed proper duration. [Dvali and Zaldarriaga](https://arxiv.org/abs/hep-ph/0108217) and [Chiba and Kohri](https://arxiv.org/abs/hep-ph/0111086) connect clock changes, field motion and differential forces. [Herderschee and Wall](https://arxiv.org/abs/2510.01554) study null focusing and field excursions. The energy readout here is conditional on a geometry and sampling rule.

Take $h=1/n$, n divisible by four, $t_i=ih$ for interior nodes, zero endpoints. Define

$$
 B(x,y)=\sum_{i=0}^{n-1}\frac{(x_{i+1}-x_i)(y_{i+1}-y_i)}h
 -h\sum_{i=1}^{n-1} K_i x_i y_i .
$$

Assume positive definiteness. It holds in the regularity class below, since $\max|x_i|^2\le B_0(x,x)/4$ by free evaluation and Cauchy. Write $G_{\cdot i}$ for the solution of $B(G_{\cdot i},z)=z_i$ and $g_{ji}=\min(t_j,t_i)-t_j t_i$ for its free counterpart. The free equation follows by subtracting the slopes at i. Nonnegativity of $B(G_{\cdot i}-g_{\cdot i},G_{\cdot i}-g_{\cdot i})$ gives

$$
 G_{ii}\ge v_i+h\sum_j K_jg_{ji}^2 .
$$

Lean theorem **trialColumn** proves this variational step for any symmetric subtractive form and supplied evaluated column, including a nonnegative singular form if a solution exists. The finiteness and identifications of its inputs above are analytic.

Split the triangular kernel at node j, count the central sample on the left only, and sum squares. The two polynomial pieces are checked by **powerSum** and **gridSquares**. Then

$$
 h\sum_i g_{ji}^2=v_j^2/3+h^2 v_j/6,\qquad
 6h\sum_i v_i=1-h^2 .
$$

Use the corrected trace $F_h=6h\sum G_{ii}+h^2$ to recover flat space exactly. With $W=\{n/4,\ldots,3n/4-1\}$, $I_h=h\sum_W v_i^{-2}$, $C_h=h\sum_W p_i$,

$$
 F_h-1\ge h\sum_i (v_i p_i)^2+h^3\sum_i v_i K_i,\qquad
 C_h^2\le I_h(F_h-1).
$$

**jacobiColumn** and **gridBound** in Lean give the last implication from the finite row, column and flat identities. Substitute $y_i=6hG_{ii}$, $b_i=6hv_i$, $w_{ij}=6h^2 K_jg_{ji}^2$, $z_i=\sqrt h\,v_i p_i$ and $f_i=\sqrt h\,1_W/v_i$. The final Cauchy step also works with a bounded variable clock slope by absorbing its sign and relative magnitude into f. For an exactly linear clock use $\Delta c_h=SdC_h$. The full tridiagonal instantiation, limiting analysis and Einstein equations have not been kernel formalized.

## Explicit continuum error

Here is a sufficient, deliberately loose estimate. Let $0\le K\le k<4$ and let K have Lipschitz constant L within cells of a fixed partition aligned with the grid, taking right-hand values at jumps. The grid is a left rectangle rule, with the free kernel vanishing at zero. For $G=g+gKG$ use $\|g\|_\infty\le1/4$ and a Lipschitz constant 1 in each argument. Both discrete and continuum operators have sup norm at most $q=k/4$ for the integral part. Thus $|G|\le B_*=1/[4(1-q)]$, and its separate Lipschitz constants are bounded by $J=1+kB_*$ using symmetry. For a fixed kernel column the quadrature integrand $g K G$ has within-cell Lipschitz constant at most $L_*=kB_*+LB_*/4+kJ/4$. Rectangle error at most $h L_*/2$ and contraction give

$$
 \max_{ij}|G_{ij}-G(t_i,t_j)|\le\frac{h L_*}{2(1-q)},\qquad
 |F_h-F|\le E_h=h^2+6h\left[J+\frac{L_*}{2(1-q)}\right].
$$

**stepError** proves the residual division. For a constant .36, $E_h<5h$ at n≥16 would be unnecessarily optimistic with this coarse estimate. The code's $5h$ test is an independent numerical tolerance. For p with within-cell Lipschitz constant P and $I=16/3+4\log3$, $|C_h-\int_W p|\le Ph/4$ using W also for the continuum inner half, and $|I_h-I|\le 40h$ since $|(v^{-2})'|\le (16/3)^3$ there. Hence

$$
 |\textstyle\int_{1/4}^{3/4}p|\le\sqrt{(I+40h)(F-1+E_h)}+Ph/4.
$$

All error terms vanish. This estimate assumes grid alignment and does not cover a conjugate point, an unresolved impulse or unbounded K.

## Sharpness and practical failures

For a small constant p the squared leading efficiency is $15/(2I)=0.770988$. Choose $p=\epsilon/v^2$ on the inner half and zero outside. The weighted Cauchy inequality saturates for every grid and in the continuum. The inverse expansion has a higher-order remainder $O(\epsilon^4)$ since K is quadratic and the integral operator is contractive for small ε. The resulting efficiency tends to one. This verifies B's leading sharpness prediction. At finite strength [the independent reviewer](check.md) strengthens the upper factor from $F-1$ to $1-1/F$ and extends the comparison to rotating shear.

An Arb tridiagonal determinant recurrence with all leading minors positive was compared with a dense inverse through n=128. At x=.6 the constant trace errors for 16, 32, 64 and 128 nodes per unit were .0002420, .00006073, .00001520 and .00000380. The [log](jacobi.log) also distinguishes true device time from the separate discrete calculation in [check.log](check.log). Raw material ticks can reverse the apparent excess. Two reciprocal crossing measurements repair the one-way width failure if all four intervals are measurable. Unknown changing recording density remains a separate obstruction.
