# A transverse sign test at fixed matter hopping

The [preliminary follow-up](probe-plan.md) specified two external momenta and a complex scalar with nearest-link hopping. The independent check below keeps that matter field and $\kappa=10^{-6}$ fixed. It tests a second photon polarization, then looks for a zero after observing a sign reversal. The bracket is exploratory.

At spatial momentum $(k,k,0)$ the two photon branches have different transformation properties under reflection of the last coordinate and exchange of 1 and 2. The [triangle Hessian](gauge.md) has separate physical poles in these channels. At these nonzero momenta the row-3 branch is odd under reflection of the last coordinate. The exchange-odd branch treated here is even under that reflection. No mixing between the two is required in first-order perturbation theory.

## Exchange-odd acoustic mode

Set $b=\sin(k/2)$, $d=\cos(k/2)$, $y=b^2$, $c=\cosh(E/2)$ and $s=\sinh(E/2)$. The bare pole solves

$$-yx^2+g x+h=0,\qquad x=-s^2,\quad g=18-18y-4y^2,\quad h=36y-4y^3.$$

Use the negative root. A right null vector in the [ordered-pair coordinates](gauge.md) is $(a_{10},a_{12},a_{13},a_{01})=(u,1,w,iz)$, with exchanged entries negated and other components zero. Explicitly,

$$
D=(2+y)^2-c^2,\qquad u=\frac{cd(3+y)}D,\quad w=\frac{d(2+y+c^2)}D,\quad z=-\frac{s b}{3-y}.
$$

The symmetric matrix at complex momentum requires a **transpose** for the left vector. Holding the amplitude fixed, the derivative of its contraction with $8K$ is $R=16[-s u(d+w)-c b z]$. This includes both exchanged copies. The physical spatial triangle curls have nonzero overlap, as in the optical test. Field normalization cancels from the pole displacement.

## Independent closed-walk calculation

For $\beta=1/e^2$, the complex Gaussian scalar contributes $\operatorname{Tr}\log(1-\kappa\sum_r T_r)$. Expand the link phases twice, keeping the two external momenta opposite. For an n-step closed walk the projected Hessian contribution per site is $\kappa^n J_+J_-/n$, with

$$J_\pm=\sum_{\text{edges }r} A_r\exp[\pm i p\cdot(q+r/2)],$$

where q is the starting point of each edge and $A_r$ is its signed midpoint amplitude. Each current is invariant under adding a lattice gradient by telescoping. Both currents use the same analytically continued amplitude. Complex conjugation after continuation would give the wrong pole test. Writing H for the summed projected Hessian, the first-order shift is $\delta E^2/e^2=-2E H/R$.

[The independent program](gaugeodd.py) stores the path count and three sums $J_+,J_-,J_+J_-$ at each possible endpoint. Appending one edge updates the product using the previous two single currents. A return-distance bound prunes paths unable to reach the origin by step six. Taking the origin at each length counts 24, 192, 3384, 51840 and 911040 walks of lengths two through six. This differs from the [separation-based summation](paths.py) and reproduces its row-polarization coefficients. Length two retraces an edge and length three renormalizes the triangle action, so neither shifts a bare pole.

For each evaluated mode [Arb](gaugeodd.log) verifies $|A_r|<4$. Along a closed path the separation in coordinate time between two midpoints is at most $n/2$. There are at most $24^{n-1}$ closed paths of length n per starting site since the last edge is fixed. For $v=24\kappa e^{E/2}<1$ the absolute tail of H is therefore bounded by $16v^7(7-6v)/[24(1-v)^2]$. This controls all omitted lengths at one scalar loop. It gives no error bound on higher powers of the gauge coupling.

## Results

Put $P=\sqrt{2}k$. Values below divide the squared-energy shift by $e^2\kappa^4 P^6$. The row values use the tighter normalization bound of the [first calculation](paths.log). The other entries are [interval enclosures](gaugeodd.log) rounded outward.

| k | Row 3 | Exchange odd |
|---|---:|---:|
| π/3 | −0.0223458 ± 0.00000009 | −0.0184373 ± 0.00000008 |
| π/2 | −0.0155760 ± 0.00000025 | +0.0074843 ± 0.00000008 |

At π/2 the two signs differ. In **absolute** lattice units the positive change is only about $8.99\times10^{-25} e^2$. This test concerns the response of a pole to the added scalar loop. The two free branches already differ beyond sextic order. These moderate lattice momenta do not measure the asymptotic sextic coefficient or give evidence for an actual electron threshold.

**Exploratory zero.** For $1/4\le y\le1/2$, $g\ge8$ and $0<h\le18$. The unique negative root obeys $0<-x<h/g\le9/4$. Thus $c^2<13/4$, D is strictly positive, the root is simple, and $v<1$ uniformly. The bounded analytic amplitudes and geometric tail imply continuity. The normalized shift is strictly negative at k=1.46380 and strictly positive at k=1.46383. At least one zero lies between them. No uniqueness, protection beyond one loop or fine-tuned physical scale is inferred.
