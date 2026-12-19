# The angular zero and the cost of seeing it

[Protocol](plan.md) · [Graph](graph.py) · [Field](field.py) · [Angles](angles.dat) · [Results](field.log) · [Shot calculation](shots.py) · [Costs](shots.log)

## What the order supplies

Take a layered poset with a periodic cubic antichain of side N. A cover C takes each vertex to itself and its six neighbors on the next slice. Give an observer only the two independently permuted cuts and their incidence. Put $W=CC^T$. Taking $W_{ij}=2$ as adjacency fails. It gives 18 neighbors, including face diagonals. In this candidate graph A retain edges with $(A^2)_{ij}=8$ (the diagonals have six). Independently, on a cover count four-cycles by $(WC)_{ij}-13$. Six picks out the persistent site and five the other covers. At N=6,8,10 every match and edge is recovered, and the direct normal-mode answer agrees with the Fourier shortcut to better than $10^{-7}$ at m=.001. See [graph.log](graph.log). This exploits a specially constructed order. Selecting physical probes and orientation still uses the planted coordinates.

On the recovered graph take the action with kinetic term $(q_{j+1}-q_j)^2/(2h^2)$ per site and potential $q_j^T K q_j/2$ per slice, $K=m^2-\Delta$, with $\Delta$ the adjacency minus six times identity. Supply unit spacing and h=.4. The two neighboring configurations are $q_\pm=q\pm hv-h^2 Kq/2$. An impulse expands by at most one edge per cut. The long-wave speed uses the gradient coefficient. The causal support bound alone does not fix it.

For successive cuts q,y use the local energy

$$E_i(q,y)=\frac{(y_i-q_i)^2}{2h^2}+\frac{m^2 q_i y_i}{2}
+\frac14\sum_{j\sim i}(q_j-q_i)(y_j-y_i).$$

Subtracting consecutive values and dividing by h gives $\sum_{j\sim i}(v_i+v_j)(q_j-q_i)/2$. Each flux cancels its reverse. Total energy is $(v^Tv+q^T\omega^2q)/2$ with $\omega^2=K(1-h^2K/4)$. Reject $h^2K\ge4$ (h=.6 fails). The stable rotation preserves the Gaussian with symmetrized covariance $(1/(2\omega),\omega/2)$ and zero mixed block. Supply this quantum state, or multiply by $\coth(\beta\omega/2)$ for the thermal control. This uses the invariant energy, whose mode frequencies differ from the discrete phase increments divided by h. Remove the free homogeneous mode at zero mass. Derivative observables kill the uniform coordinate and take zero total momentum. Undifferentiated field probes depend on the infrared prescription.

## A sign prediction independent of the coupling reflection

Write $F_i=q_i^2$, $B_i=\sum_{j\sim i}(q_j-q_i)^2/2$, $U_i=v_i^2+h^2(Kq)_i^2/4$. The last term follows from averaging the two one-sided speed squares. Direct differences give $\Box F=2(B-U+m^2 F)$ for spatial minus temporal second differences. In units of $8\pi G$, choose the linear Ricci trace

$$X=-U+B+2m^2F-3\xi\Box F=m^2F-(1-6\xi)(U-B-m^2F).$$

Subtract means throughout. This imports the Einstein trace coupling. The energy identity above does not prove conservation of an entire improved stress tensor. For m=0 the reflection $\xi\mapsto1/3-\xi$ simply negates X. Its pair equality and cubic reversal are automatic. Replacing B by centered differences leaves a square of a spatial second difference per axis divided by four. This explains a spurious nonzero conformal pair, even where the centered scheme gives a better equilateral number.

For a quadratic with matrix A and separated covariance blocks W, Gaussian contractions give

$$P_{ij}=2\,{\rm tr}(A W_{ij}A W_{ji}),\quad
T=8\,{\rm tr}(A W_{12}A W_{23}A W_{31}),\quad
\Gamma=T/\sqrt{P_{12}P_{23}P_{31}}.$$

Require positive pairs. Independent positive gains cancel. A sign change of a sensor needs separate calibration. In the continuum massless vacuum the mixed derivative block is proportional to $I-d uu^T$ along a directed spatial edge u in spacetime dimension d. Its square has trace $d(d-1)$. The loop trace is $-2d+d^2(x^2+y^2+z^2)-d^3xyz$ for the three successive edge cosines. Coplanarity gives $x^2+y^2+z^2=1+2xyz$. At d=4, minimal coupling,

$$P(r)=96/(4\pi^2)^2 r^{-8},\qquad \Gamma=\frac23\sqrt{\frac23}(1-4xyz).$$

At vertices $(\pm k,0),(0,\ell)$ the last factor is $(t^2+6t-3)/(1+t)^2$ with $t=(\ell/k)^2$. There is one positive zero at $\ell/k=\sqrt{2\sqrt3-3}=0.681250$. The first coarse test got the sign **wrong** at .6. Linear interpolation between adjacent samples on the 128 cube gives .59511, .66075 and .67039 for k=5,10,20. The last error is .01086 against .04 allowed. These are deterministic lattice errors. Varying k also changes the fraction of the box occupied.

![Angular test](shape.svg)

|Shape on 128³, k=8|Target|Recovered|Largest pair error|Cubic error|
|---|---:|---:|---:|---:|
|Equilateral|.81650|.79754|1.94%|.54%|
|Right|.54433|.50280|9.29%|1.32%|
|Collinear|−1.63299|−1.61485|9.29%|10.84%|

All pass the .08 and 20% gates at the final resolution. The right triangle had the opposite sign at 32³. The minimal equilateral value changes from .79790 to .79727 as h goes from .2 to .5. At mass .16 it becomes 1.08286. The mixed $X,F$ pair divided by the geometric mean of the two auto-pairs targets $1/\sqrt3$ by differentiating the massless two-point function. It gives .614 on 128³ versus .778 on 64³ at fixed k=8 and .267 on 128³ with m=.001. It is a poor universal calibration.

## What can a detector resolve?

Assume known means, independent preparations and sharp quadratic readings on disjoint supports. The signal is the mean product. Compute its second moment from partitions of the six labeled insertions. Each centered Gaussian cumulant of order j above one sums the $(j-1)!$ cycles with first label fixed and factor $2^{j-1}$. For each repeated sensor the Weyl symbol of its operator square adds $d_i={\rm tr}(A J_i A J_i)/2$, with commutator $iJ_i$. This follows from the second term of the Weyl product, since the first derivative term is antisymmetric and higher derivatives vanish. Distinct sensors commute. For the unsmeared minimal lattice reading this adds $3-9h^2=1.56$. Thus for these nonnegative corrections the product second moment is at least $\prod_i d_i$.

At five standard errors the direct sample mean requires $N_5=25\,{\rm Var}/T^2$. The floor alone grows like separation to power 24 in the point scaling regime. At k=8 the actual calculation gives $2.17\,10^{32}$ preparations, with floor $1.17\,10^{31}$. Prefiltering the **field before squaring** with compact radius parameter 3 gives $5.30\,10^{17}$ for a changed observable. The mixed test at m=.001 with that filter requires $3.62\,10^{10}$. These costs omit losses, gain errors, uncertainty in means and denominator estimation. They do not bound all measurement strategies.

A classical Gaussian phase-space sample matches separated single insertions. Adding independent zero-mean noise of variance $d_i$ also matches this product variance when $d_i\ge0$. At k=2, 131072 classical trials with that noise give −.0137 ± .0232 for a predicted signal of $1.29\,10^{-7}$ and variance 70.79 versus 70.81 predicted. The sign is unresolved. These moments cannot establish quantum gravity. An unequal-time response with calibrated commutators and a restriction on classical detector disturbance would give a stronger test.
