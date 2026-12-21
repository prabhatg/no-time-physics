# Which part of the Sorkin–Johnston amplitude does the order fix?

[Prediction before calculation](sjplan.md) · [Arb calculation](sj.py) · [Interval output](sj.log) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/794)

**The finite order and the SJ conditions leave a positive multiplier free.** The canonical massless hop in two dimensions is independent of density. Even there, its numerical value comes from the continuum source convention. In four dimensions the conversion to physical units additionally needs a volume per event. There is a limited positive result. On a six-event order a common gain cancels in a combination of symmetric fluctuations that predicts a retarded response ratio.

## Fix the source before taking the positive part

Write $K_{ij}$ for the retarded kernel from $i$ to $j$, strictly upper triangular in a natural labelling. Set $\hbar=1$ and use the counting inner product. Then $H=i(K-K^T)$ is Hermitian with $\bar H=-H$. Spectral decomposition gives
$$
 W=H_+=\sum_{\lambda>0}\lambda P_\lambda=\tfrac12(\sqrt{H^2}+H).
$$
The eigenvalue factor matters. Conjugation pairs the spectral subspaces with opposite signs. Thus $W\ge0$, $W-W^T=H$, $WW^T=0$. Conversely any positive Hermitian W satisfying the last two conditions has $W^T\ge0$ with orthogonal range. On the range of W the difference acts as W, on the range of its transpose as $-W^T$, and on the common kernel as zero. This proves uniqueness **at fixed H**, also for singular H. See [Johnston, Eqs. 19–23](https://arxiv.org/pdf/0909.0944) and [Afshordi, Aslanbeigi and Sorkin, Sec. 3](https://arxiv.org/pdf/1205.1296).

Let $C_{ij}$ indicate strict precedence and $L_{ij}$ a link, meaning precedence with no event between. Use $T=C$ in two dimensions and $T=L$ in four. For n events, hop a and stop b,
$$
 K=aT(I-abT)^{-1}=a\sum_{j=1}^{n-1}(ab)^{j-1}T^j .
$$
Changing $(a,b)$ to $(sa,b/s)$ at fixed $s>0$ sends $K,H,W$ to $sK,sH,sW$. This preserves causal support, label covariance and the SJ equations. The prescribed doubled hop doubles the entire spectrum. If the same coupling g occurs at both ends, $g\mapsto g/\sqrt{s}$ preserves both $g^2K$ and $g^2W$. Independent absolute calibration can break that equivalence. A common change in field units by itself has no observable cost. A physical departure at fixed source and detector calibration differs from a unit change.

There is also an independent contact ambiguity if one allows instantaneous symmetric terms in K. They vanish from H. Strict retarded support excludes them here by assumption. For a known oriented order and a calibrated complex W that strict support recovers K entry by entry. The SJ map is a prescription for a state given the commutator. It supplies no matter coupling, additive vacuum energy or gravitational counterterm.

## Where Johnston's coefficients come from

Use canonical $(\Box+m^2)G_R=\delta^{(D)}$ with positive time sign, $c=1$, flat Minkowski space and a Poisson sprinkling of density $\rho$. Condition on two marked endpoints. These assumptions and the dimension are inputs. The following reconstructs [Johnston, Eqs. 3.31 and 3.44](https://arxiv.org/pdf/0806.3083).

* **Two dimensions.** For timelike separation $\tau$, the interval is a null rectangle of spacetime volume $\tau^2/2$. For k interior points the Poisson factorial measure and sorting both null coordinates give mean chain count $(\rho\tau^2/2)^k/(k!)^2$. The canonical massless solution is $1/2$ inside the future cone, as follows by differentiating the two step functions in null coordinates. Hence $a=1/2$. Matching the massive solution $J_0(m\tau)/2$ term by term requires $ab\rho/2=-m^2/4$ and $b=-m^2/\rho$. At $m=1,\tau=2$, summing through $k=40$ with the next term bounding the remainder encloses $0.1119453895706\pm1.79\times10^{-14}$ at all four densities. Independent Bessel evaluation agrees. A unit hop already doubles the massless response.
* **Four dimensions.** For $u=\tau^2\ge0$ the diamond volume is $\pi u^2/24$. Thus the mean link indicator is $e^{-Au^2}$ with $A=\pi\rho/24$ inside the future cone. Its positive-side area in u is $\sqrt{\pi/A}/2=\sqrt{6/\rho}$. The canonical massless cone has weight $1/(2\pi)$ multiplying $\delta(u)$, so $a=\sqrt{\rho}/(2\pi\sqrt6)$. The area already includes the one-sided Gaussian factor. The mean path recursion uses disjoint consecutive open intervals, giving $\bar K=\bar K_0+\rho b\,\bar K_0*\bar K$ with massless $\bar K_0$. Matching the continuum retarded resolvent $G_m=G_0-m^2G_0*G_m$ again requires $b=-m^2/\rho$. The four-dimensional matching is distributional in the high-density limit.

For a finite-width check take $e^{-u}$ in fixed length units. Relative to the delta response, the normalized massless link mean gives
$$
 I_\rho=2\pi a\int_0^\infty e^{-Au^2-u}\,du=e^{z^2}\operatorname{erfc}(z),
 \qquad z=1/(2\sqrt A).
$$
Since $0<1-e^{-u}<u$ at positive u, $0<1-I_\rho<1/\sqrt{\pi A}$. This tests the transverse cone profile. No spacetime integral over an infinite hyperboloid is involved.

| Density | Four-dimensional a | b for m=1 | $I_\rho$ | Area ratio with unit hop |
|---:|---:|---:|---:|---:|
| 1 | 0.06497473 | −1 | 0.34201436 | 15.39059796 |
| 16 | 0.25989893 | −1/16 | 0.70437779 | 3.84764949 |
| 256 | 1.03959573 | −1/256 | 0.90954000 | 0.96191237 |
| 65,536 | 16.63353176 | −1/65536 | 0.99393764 | 0.06011952 |

Decimal entries are rounded within $5.1\times10^{-9}$ of the enclosed quantities. The canonical area ratio is exactly one. The unit hop nearly agrees at just one density in this table. These continuum tests concern the mean retarded kernel. They do not establish that projecting before averaging gives the same state as projecting after averaging.

## A finite order with two distinct kernels

Use the transitive closure of $01,02,13,23,24,35,45$, where $ij$ denotes a link from i to j. Put $m=1,\rho=16$. This is a fixed order, without a statistical claim about its likelihood under a sprinkling. The code uses 256-bit Arb complex balls and verified isolated eigenspaces. It checks the diagonalization, Hermiticity, $W-W^T=H$, $WW^T=0$, $W^2=HW$ and both rescalings. Residual balls contain zero with absolute upper bounds below $10^{-48}$ before printing.

| Dimension | Positive eigenvalues of H | $\operatorname{tr}W$ | $\operatorname{Re}W_{12}$ | Normalized correlation at 1,2 |
|---|---|---:|---:|---:|
| 2 | 0.206908, 0.369587, 1.634618 | 2.211113 | 0.189616 | 0.546569 |
| 4 | 0.107641, 0.259865, 0.627610 | 0.995115 | 0.091892 | 0.541188 |

Each entry is rounded within $5.1\times10^{-7}$. The incomparable pair has a real correlation although the commutator vanishes there. Doubling the hop and halving the stop doubles both traces and leaves both normalized correlations unchanged. Under a different test, rescale the spacetime coordinates by $1/2$, density by $2^D$ and mass by 2. This preserves the sprinkling law in corresponding regions, order, count means and $ab$. The trace ratios are one and four respectively. Duration and length each change by a factor of two in the fixed external units. Neither is recovered absolutely. A fundamental metric generating the same records remains allowed.

## Exploratory prediction from symmetric noise alone

Added after the normalization calculation. Suppose repeated preparations give $S=2h\operatorname{Re} W$ on the six-event order with unknown common gain $h>0$. Square the matrix, not each entry. The SJ equations give $B=S^2=h^2 H^2$. Let $\delta=1$ for dimension 2 and 0 for dimension 4, and $u=ab$. From the path counts,
$$
 K_{03}/a=K_{25}/a=\delta+2u,\qquad
 K_{04}/a=K_{15}/a=\delta+u .
$$
The row difference of $(K-K^T)/a$ at row 2 minus twice row 1 is $(1,0,0,-1,1,-\delta)$. The inner product of rows 1 and 3 is $2\delta+3u$. Therefore
$$
 A_*=\frac{B_{22}-4B_{12}+4B_{11}}{3+\delta^2}=h^2a^2,\qquad
 u=\frac{B_{13}/A_*-2\delta}{3},\qquad
 \frac{K_{05}}{K_{01}}=\delta+4\delta u+3u^2 .
$$
The last equality uses the three paths with three links and, in 2D only, four possible single stops and the direct hop. Neither active reading enters the predictor. It can be tested by a repeatable source at 0 and matched readouts at 1 and 5. It identifies a dimensionless mass combination $m^2/\rho^{2/D}$ conditional on the kernel family and canonical matching.

| Dimension | Inferred u | Predicted and actual active ratio | Prediction after adding $0.01a I$ to S at unit gain | Relative error |
|---|---:|---:|---:|---:|
| 2 | −0.03125000 | 0.87792969 | 0.84567266 | 3.6742% |
| 4 | −0.01624368 | 0.00079157 | 0.00076573 | 3.2643% |

The calculation also passes with triple gain. Common symmetric excess proportional to S thus escapes detection. Independent excess biases both predictions. No detector sampling uncertainty has been modeled. This is a deterministic test of an assumed global state, requiring repeated equivalent preparations and access to all necessary correlations. Restricting a larger SJ state to the six events need not give their own SJ state.

[0339](../LAW-0339/README.md) tested constraints at fixed commutator and [0354](../LAW-0354/README.md) used a prescribed link coefficient to test a derivative observable. This separates the overall multiplier from the shape parameter accessible on one small order. The positive-part construction and continuum matching are established. No supplied absolute calibration moves to the derived column.
