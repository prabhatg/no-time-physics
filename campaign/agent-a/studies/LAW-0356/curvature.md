# Can a curvature coupling select a unique stress variance?

[Design before scores](bdplan.md) · [Independent evaluator](curvature.py) · [Results](curvature.log) · [Earlier model](../LAW-0355/variation.md)

The proposed crossing at ξ=1/6 fails for the gated Gaussian of LAW-0355 with fixed microscopic length. This result concerns edits of the marked order. It does not test continuum conformal symmetry or a full dynamical improvement on an unbounded sprinkling.

## Local curvature inside the action

Use the [four-dimensional local layer polynomial](https://arxiv.org/abs/2007.13192) with the [Benincasa–Dowker convention](https://arxiv.org/abs/1001.2725) in which $B\phi$ approximates $\Box\phi-R\phi/2$ in its continuum regime. For this test define
$$
\ell^2R_i=-2\ell^2 (B1)_i
=\frac8{\sqrt6}(1-N_0+9N_1-16N_2+8N_3)_i.
$$
Here $N_k(i)$ counts all strict predecessors y with k elements strictly between y and i. This is a discrete operator applied on purpose far outside a smooth bulk regime. On the active diamond the lower tip has no past. The two arms have one direct predecessor each. The upper tip has two direct predecessors and a predecessor with two intervening elements. Thus the coefficients in parentheses are $(1,0,0,-17)$. The large surface effect is central to this test. A symmetric past/future average or nonlocal smearing would define different couplings.

Add $\xi\ell^2 R_i$ to each selected diagonal of $3I-A_U$ before integrating the complex Gaussian. Vary occupancy and order, recompute layers, gate, determinant and zero-phase reference together. Other orders carry zero relative loop cost. The prescription requires positive Gaussian matrices on active cells only. It does not presume stability of an ungated theory on every possible order. Hold ℓ fixed. Log-volume variation at fixed sampling intensity changes the occupancy law, and shape changes the activation boundary. No extra continuous variation of the unit cell energy is assumed.

Write $t=8\xi/\sqrt6$ and let x,y be the tip diagonals, u,v the arm diagonals. The two determinants are $Z$ at zero phase and $Z+2$ at π/2, with
$$
 Z=xyuv-(x+y)(u+v),\quad g=\log(1+2/Z),\quad j=2/(Z+2).
$$
For positive diagonals the zero-phase Schur complement requires $(1/x+1/y)(1/u+1/v)<1$, which implies positivity at every phase by the triangle inequality. As g is constant on all active realizations, the current slope divided by three times the current remains $p'/(3p)$. The tests below include the action change caused by the curvature term itself. They make no separate addition of a continuum stress to the gate.

|Curvature sites and past counted|Positive domain|At 1/6|Density variance gap D minus conditional insertion|
|---|---|---|---:|
|All, full marked order|$45-336t-153t^2>0$ or approximately −.71118 < ξ < .03877|Invalid, least eigenvalue −6.46939|Undefined|
|Arms only, tips counted|All ξ|Zero arm curvatures, g=.04348511|.0004273825|
|Arms only, tips excluded from curvature|$t>-5/3$|g=.02796268|.0001767230|

In the third prescription the arms are minimal in the restricted order. Their boundary curvature is nonzero. The current changes from .04255319 to .02757534. This is a live response control, not evidence that the curved operator has a continuum interpretation.

## All admissible couplings at once

For independent Poisson cells let $q=1/(2e)$, $p=.8250421496$ the probability of incomparability given occupancy two, $P=qp$, and I the active indicator. Let $s(X)$ be the probability that a fresh independent point is incomparable to a specified point X in the same unit four-cube. Set $r=E[s(X)^2]\ge p^2$. At occupancy three let C be the count of incomparable pairs. Then $E[C^2]=3p+6r$ by conditioning on the common point. The occupancy probabilities at one, two, three are $2q,q,q/3$.

Measure each response in units of g. Use the count score $S=I$ from 0355, one random insertion A, and deletion summed over every present event D. The insertion changes the action by the new cost minus the old. Each deletion uses the old minus the new. Conditional insertion $\bar A$ averages over the fresh point given the original cell.

$$
 A=1_{n=1}1_{X\parallel U}-I,\quad
 \bar A=1_{n=1}s(X)-I,\quad
 D=2I-1_{n=3}C.
$$

All four means equal P. Their raw second moments for $S,A,\bar A,D$ are $P,3P,P+2qr,5P+2qr$. The common shape contribution to density in the stated stress convention is $zI$ with $z=p'/(4p)=-.41844904$. For the log-volume score alone set z=0. Restoring g gives the variance gaps
$$
\begin{aligned}
 \mathrm{Var}[g(D+zI)]-\mathrm{Var}[g(\bar A+zI)] &=g^2 P(4+6z),\\
 \mathrm{Var}[g(D+zI)]-\mathrm{Var}[g(A+zI)] &=g^2 P(2+2r/p+6z),\\
 \mathrm{Var}[g(D+zI)]-\mathrm{Var}[g(S+zI)] &=g^2 P(4+2r/p+2z).
\end{aligned}
$$
All are strictly positive at both choices for z whenever g is nonzero. Identical independent cell weights multiply each gap by their sum of squares. Thus no smearing with nonzero deterministic weights selects ξ within this family. This argument also covers any curvature modification preserving one constant active cost and vanishing inactive relative costs.

**Scope control.** An additional common local term $bI$ in these units shifts z by b. It can force the first gap to vanish by choosing $b=-2/3-z$, while the second then remains strictly negative because $r<p$. The two insertion estimators differ by the conditional variance of the new draw. Their means coincide. Even engineering a crossing in one comparison would not fix the variance of all valid estimators. Allowing ℓ-dependent explicit couplings, adding a stress readout or allowing intercell links requires specifying which physical response fluctuates. A genuine curvature improvement varies metric data and includes boundary terms. An identity between means does not identify its connected two-point function.

## Finite independent windows

Use equally weighted means on the cube windows in [the plan](bdplan.md). For the primary paired contrast $(D+zI)^2-(A+zI)^2$ the only possible nonzero values are −1 at occupancy one, $3+6z$ when active, and $C^2$ at occupancy three. They lie in [−1,9]. Its mean is a variance difference because the two means are equal. The lower bound $P(2+2p+6z)$ is .17291158. From 256 windows of $16^4$ cells the normalized gap is **.17749067 ± .00331568** using the two-sided 95% Hoeffding interval. At the designated .16 alternative the log miss probability is at most −8237.6. This high power is for independent synthetic cells. No challenge to the equality of two physical apparatus variances at this precision follows. This test uses an unconditioned population of independent Poisson cells. The fixed-total samples of 0355 would require their own multinomial covariance.
