# From a global clock to local geometry

The spin calculation tests the uniqueness of a phase law. This separate continuum calculation tests a related demand on the rates of local dynamics. It assumes Einstein gravity and does not quantize the shells.

## Local constraint algebra

Use signature −+++, G=c=1 and the radial line element
$ds^2=-N^2 dt^2+L^2(dr+Sdt)^2+R^2d\Omega^2$.
Let p,q be momenta for L,R, and v the momentum for scalar u, with angular normalization absorbed. Primes denote radial derivatives. For a smooth region of constant cosmological parameter Λ take

$$
D[S]=\int S(qR'-Lp'+vu')\,dr ,
$$

$$
H[N]=\int N\left[-\frac{pq}R+\frac{Lp^2}{2R^2}+
\frac{RR''}L-\frac{RR'L'}{L^2}+\frac{R'^2}{2L}-\frac L2+
\frac{\Lambda LR^2}{2}+a\frac{v^2/R^2+R^2u'^2}{2L}\right]dr .
$$

Use periodic test fields for the algebra only. Integrate the two second-derivative terms into $-N'RR'/L-NR'^2/(2L)$ including the original gradient square. With the canonical brackets, mixed scalar/gravity terms in the normal-normal bracket cancel because their metric variations are ultralocal in the scalar part and their lapse product is symmetric. The scalar pair contributes $a^2 D_{\rm scalar}[F]$ via integration by parts, $F=(NM'-MN')/L^2$. The gravitational terms give $D_{\rm grav}[F]$. Thus the three residuals are

$$
\{H[N],H[M]\}-D[F]=(a^2-1)\int Fvu'\,dr ,
$$

$$
\{D[S],H[N]\}-H[SN']=0,\quad
\{D[S],D[T]\}-D[ST'-TS']=0 .
$$

Requiring the same shift algebra for arbitrary flowing matter and positive a forces a=1. The negative sign also closes. Rescaling the whole scalar normal generator with fixed canonical brackets and a fixed spatial shift tests its relative propagation rate. This is not a derivation of ℏ from classical relativity.

[Functional derivative code](constraints.py) independently evaluates all Poisson brackets on smooth off-constraint data with spectral differentiation. Seven phase offsets, four matter choices and four grids yield [112 records](brackets.csv). Maximum discrepancy with the predicted residuals falls from $8.60\times10^{-8}$ at 32 nodes to below $3\times10^{-15}$ at 128. The 1% rescaling leaves a nonzero normal defect .0005932. Vacuum alone cannot detect it. This calculation omits the distributional brackets at the walls, boundary charges and quantum anomalies.

## Two interfaces and a physical light link

For the shell equations see the [Israel thin-shell framework](https://arxiv.org/abs/gr-qc/9409045). Use three Schwarzschild–(anti-)de Sitter regions with $f(r)=1-2M/r-br^2$ and $b=\Lambda/3$. The four-form is represented only by a step of vacuum energy in the middle. Opposite oriented jumps give zero net charge. Varying b scans different effective energy steps, with no quantized microscopic charge fit. The sign convention keeps both outward normal derivatives positive. For a wall of radius r, proper velocity u and $\kappa=4\pi G\sigma$,

$$
\beta_\pm=\sqrt{u^2+f_\pm},\qquad \beta_--\beta_+=\kappa r,
$$

$$
M_+=M_-+(b_--b_+)r^3/2+
\kappa r^2(\beta_--\kappa r/2).
$$

The two exterior masses are computed sequentially at the specified starting radii and velocities. Propagate with $\dot r=u$, $\dot u=B B'-f_-'/2$ where
$B=(M_+-M_-)/(\kappa r^2)+(b_+-b_-+\kappa^2)r/(2\kappa)$.
Dots are proper-time derivatives. This differentiated first integral crosses turning points without choosing a new square-root sign. Check the unsquared equation and the temporal junction
$(\dot u+f_-'/2)/\beta_--(\dot u+f_+'/2)/\beta_+=\kappa$.
This includes each wall's self-gravity. It excludes collisions, trapped regions and branch reversals.

For middle time t, $dt/d\tau=\beta_m/f_m$. A second integration uses $t'=t+.3r$ with the initial event of each wall transformed separately. In this chart the radial metric coefficient is $L^2=f_m^{-1}-.09 f_m$, shift $.3 f_m/L^2$ and lapse $1/L$. Sampling common events through t=6 changes radii, velocities and proper times by at most $1.52\times10^{-11}$. Maximum junction defect is $2.0\times10^{-13}$. Both descriptions share initial data. This is a coordinate check, not an independent gravitational solution.

For each test photon solve
$t_r-t_e=\int_{r_e}^{r_r}dr/f_m$ with the moving endpoints. The energy measured by a wall is the conserved Killing energy times $(\beta_m-u)/f_m=1/(\beta_m+u)$. Differentiating arrival events gives an independent measurement of the ratio $d\tau_e/d\tau_r$. The worst relative disagreement is $1.02\times10^{-10}$. Clock phases in [the pulse file](pulses.csv) are .53 times inner proper duration and .83 times outer proper duration. This assumes the common action calibration. No atom or photon stress backreacts on these macroscopic shells.

| Middle b | Inner exterior mass | Total mass | Frequency ratio at emission 0 | At .25 | At .5 |
|---:|---:|---:|---:|---:|---:|
| −.0001 | .09898 | .44587 | 2.18547 | 1.99351 | 1.82748 |
| 0 | .09578 | .46718 | 2.32333 | 2.13656 | 1.97469 |
| .0001 | .09258 | .48850 | 2.46242 | 2.28241 | 2.12618 |
| .0004 | .08298 | .55242 | 2.88613 | 2.73607 | 2.60620 |

All 12 pulses arrive. Holding the first Doppler ratio fixed misses all eight later events at .001 tolerance. Changing b at fixed velocities also changes the derived masses. The table does not isolate vacuum density at fixed total mass. [Orbits](orbits.csv) · [Code](shells.py) · [Errors](shells.log)

## Why these walls cannot provide the missing heat

The surface continuity law for area A has left side $d(\sigma A)/d\tau+p_s\,dA/d\tau$. With $p_s=-\sigma$ and constant σ this vanishes. The right side is proportional to the jump of $T_{\mu\nu}n^\mu U^\nu$, zero on each vacuum side since the normal is orthogonal to the wall four-velocity. The changing rest energy is balanced by tension work. Exact spherical symmetry supplies no tensor radiation. There is no emitting field or collision in this action. It predicts zero non-gravitational heat during the regular evolution. Consequently the assumed entropy multiplication of 2.127 in LAW-0102 cannot be attributed to these walls. A new microscopic channel would have to supply both stress loss and particle production. This does not rule out radiating walls with additional fields.
