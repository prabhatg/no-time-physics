# Independent flux audit · Does fixed modulus actually give a stable saddle?

[Direct determinant tests](flux.py) · [Numerical output](flux.log)

I received the proposed four-axis Haar-link action, with no preferred time cut or proposed stability result. I attacked it with competing fluxes, twists and local defects. The outcome differs from the bond-magnitude instability of [0504](../LAW-0504/lattice-audit.md). **The staggered reference field globally maximizes the determinant in the fixed-modulus model.** A quantitative estimate below retains positive plaquette stiffness even in the zero-mass limit. The estimate compares individual configurations. Entropy, charge screening and nonperturbative dynamics still matter.

## Scope and prior art

Use an even hypercube of side $L\ge4$, unit spacing and scalar compact links. Write $D=mI+K$ with $K_{x,x+\hat j}=t\eta_j(x)U_{x,j}$, reverse hop minus its conjugate, $\eta_j=(-1)^{\sum_{k<j}x_k}$ and $t=1/2$. Include a minus seam on each axis for the reference antiperiodic spin structure. Unrestricted Haar links can absorb any chosen seam. Thus $U=1$ represents one particular global twist. Each staggered flavor is unrooted. Bipartiteness and anti-Hermiticity give eigenvalue pairs $m\pm i\lambda$ and a positive determinant for $m>0$.

[Lieb and Loss](https://arxiv.org/abs/cond-mat/9209031), [Lieb](https://arxiv.org/abs/cond-mat/9410025) and [Macris and Nachtergaele](https://arxiv.org/abs/cond-mat/9604043) supply the determinant and half-filling background. A many-body ground-state optimum alone does not give the single determinant at fixed m. An especially close precedent is [Zhang, Theorem 9, Hexagon manuscript](https://hexagonmath.org/pdf/2612.00394v1#page=8), whose reflection comparison treats the determinant on an even torus and gives a quantitative bound at high mass. The link goes to Hexagon, whose identifier is independent of arXiv. I found this after deriving the global reflection test. I use its maximal-cut strategy below with a weaker Schur estimate. The additional step is elimination of the two spectator directions **at fixed penalty**. Their high momenta then give a nonvanishing lower bound even at $m=0$. No claim of priority is made. This determinant reflection argument does not establish a quantum transfer operator.

## Reflection test for the global maximum

Reflect one half torus onto the other across a pair of opposite cuts perpendicular to one axis. Order the right sites by reflected left labels. Rephase to set both crossing blocks to opposite real signs, so

$$
D=\begin{pmatrix} A & tP \\ -tP & B\end{pmatrix},
\qquad X=t(PA^{-1}P)_{\partial},\quad Y=t(PB^{-\dagger}P)_{\partial}
$$

with $P$ the projection onto the two boundary layers. The Schur complement gives $\det D=\det A\det B\det(I+Y^\dagger X)$. Replace B by $A^\dagger$ to get $D_l$, or A by $B^\dagger$ to get $D_r$. Both are admissible link choices. Let $F=\log\det D$. Then

$$
\tfrac12(F_l+F_r)-F\ \ge\
\frac{\|X-Y\|_F^2}{2(1+t^2/m^2)^2}\ge0.
$$

Indeed divide the mixed determinant by the geometric mean of the two self determinants. The absolute ratio is the determinant modulus of the overlap of orthonormalized graph columns $(I,X)^T$ and $(I,Y)^T$, where the notation denotes vertical stacking. One minus the squared singular values are the squared singular values of the projection onto the orthogonal complement of the second graph, represented by $(I+YY^\dagger)^{-1/2}(X-Y)(I+X^\dagger X)^{-1/2}$. Use $-\log(1-u)\ge u$ and the inverse norm bound $1/m$ for both half matrices.

Each reflection gives normalized K-link product $-1$ on all crossing squares. Along a straight cycle normal to the cut it also gives $-1$ because the return path conjugates the forward path and the opposite crossing contributes one minus. Internal squares and tangential straight cycles are simply duplicated with good products preserved. Choose a maximizer also maximizing the count of good squares and straight cycles. If any is bad, cutting across it gives two maximizers whose **average** good count increases, a contradiction. Hence a maximizer exists with zero U-plaquette flux and reference twists, gauge equivalent to $U=1$. At $m=0$ use continuity of the determinant. The reference is invertible at finite L. A periodic zero-mode competitor at $m=0$ has zero weight.

## A quantitative lower bound using the spectator directions

Put $H_{ij}=\sum_x|1-U_{x,ij}|^2$ for oriented U-plaquette products and $H=\sum_{i<j}H_{ij}$. First maximize $F+cH_{12}$ for a test $c>0$. Reflections perpendicular to axes 3 or 4 preserve $H_{12}$ on average. The same good-count argument forces a maximizer with all plaquettes involving either spectator direction flat in U and all spectator twists at reference values. Gauge-fixing spectator links to unity now leaves just one two-dimensional configuration replicated on every transverse slice. No assertion that a generic configuration is planar is needed.

In this configuration the two spectator staggered derivatives anticommute with the planar ones. Fourier reduction of $D^\dagger D$ gives

$$
 F=\sum_{p_3,p_4} F_{2}(\mu),\quad
 \mu^2=m^2+\sin^2p_3+\sin^2p_4,\quad
 p_j=(2n_j+1)\pi/L .
$$

Here $F_2$ is the two-dimensional log determinant at the indicated effective mass. The factor $1/2$ from squaring D cancels the factor two of the squared two-dimensional determinant. Also $H_{12}=L^2 H_{\rm plane}$.

On the plane choose the cut across the row of squares of maximal total defect h. Its opposite cut has defect at most h. Within each half one can align the normal hoppings starting at this interface, keeping the comparison of the **first** boundary diagonal block unchanged. Compare A and $B^\dagger$ in this gauge. The two tangential hopping matrices at depth j from this interface differ in Frobenius norm by at most $(2j+1)R$ with $R=t\sqrt{2h}$, and exactly R at depth zero. This follows by telescoping the intervening $2j+1$ rows of transverse link differences along the aligned normals. Each row has squared norm at most h before the hopping factor and doubling for reverse links. Alignment at the far interface is unnecessary, because the diagonal inverse block at the near interface is invariant to these interior rephasings.

For the half strip, eliminate layers from the far end. Its inverse restricted to the first remaining layer satisfies $G_j=(T_j+t^2G_{j+1})^{-1}$, with $T_j$ the tangential block including $\mu$ and $G_{L/2}=0$. Since $\|G_j\|\le1/\mu$, inverse subtraction gives

$$
t^2\|\Delta G_1\|_F \le R\sum_{j=1}^{L/2-1}(2j+1)r^j,\qquad r=t^2/\mu^2.
$$

At layer zero use the reverse triangle inequality and $\|G_0^{-1}\|\le\mu+2t+t^2/\mu$ on both sides. The boundary difference $\|X-Y\|_F$ is at least $t\|\Delta G_0\|_F$. Substitution gives a reflection gain of at least $a(\mu,L)h$, where

$$
 a(\mu,L)=
 \frac{t^4[1-\sum_{j=1}^{L/2-1}(2j+1)r^j]_+^2}
 {(1+r)^2(\mu+2t+t^2/\mu)^4}.
$$

The same cut works at every transverse momentum. The average penalty lost is at most $2chL^2$. For $c<\frac12\langle a\rangle_{p_3,p_4}$, a maximizer with $h>0$ would thus improve by reflection. Consequently the penalized maximum equals the reference F. Take c up to the endpoint, apply this argument to each pair of axes and average the six bounds. For any field and any $m\ge0$,

$$
\boxed{F(1)-F(U)\ge \kappa_L(m)H,\qquad
\kappa_L(m)=\frac1{12}\langle a(\mu,L)\rangle_{p_3,p_4}.}
$$

At L=4 the finite sum is $3r\le3/4$. At even $L\ge6$ one can pick both phases within $\pi/8$ of $\pi/2$ or its negative. There the infinite sum $r(3-r)/(1-r)^2$ is below one. These phases have nonvanishing density at large L. Thus the bound stays positive at fixed m as volume grows. At m=0 the numerical coefficient is $8.13\times10^{-6}$ on side four and $4.31\times10^{-6}$ on side 64. This is conservative. It gives strict quadratic stiffness for perturbations with nonzero curl, leaving flat global twists outside that estimate.

## Defects, finite N and a limitation

At the reference saddle let $g=D^{-1}_{xx}$ and $b=(1-mg)/(8t)$. Translation up to gauge and axis symmetry, or direct inversion of $m^2-K^2$, gives a forward nearest-neighbor inverse entry of $-b$ in a bond gauge with positive forward hopping. Changing only that link by phase $\phi$ is a rank-two update with

$$
 \frac{\det D(\phi)}{\det D(0)}
 =1-2t[b-t(g^2+b^2)](1-\cos\phi).
$$

At $m=0$ one has $g=0$ and $b=1/4$. A π kick costs $\log(16/9)=0.575364$ per flavor exactly. This single defect touches six plaquettes. It is not a monopole free energy, nor are different kicks independent.

A bound for magnetic defects follows directly. For each elementary three-cube C let $2\pi q_C$ be the oriented sum of its six principal plaquette angles. Link cancellation makes $q_C$ integral. Counting orientation consistently at branch cuts, $|1-e^{i\phi}|^2\ge 4\phi^2/\pi^2$ and Cauchy–Schwarz bound the six-face sum by at least $8 q_C^2/3$. Each plaquette belongs to four such cubes in four dimensions. Hence $H\ge(2/3)\sum_C q_C^2$, giving a determinant cost of at least $2N\kappa_L/3$ per unit of squared dual current. This weak lower bound on microscopic action cannot on its own exclude proliferation of loops.

For fixed $m>0$ restrict all $4V$ independent Haar phases to $[-\epsilon,\epsilon]$ with $0<\epsilon<\pi$. The log determinant per site falls by at most $4\epsilon/m$ along the interpolation, by bounding $D^{-1}$ and the hopping derivative. Comparing this region's weight with that of $H\ge hV$ bounds the probability by

$$
 \exp\{V[4\log(\pi/\epsilon)+4N\epsilon/m-N\kappa_L(m)h]\}.
$$

This establishes concentration in mean defect density in the many-flavor limit at fixed positive m. The numerical constants give little practical information for modest flavor counts. It gives no finite-N Coulomb phase theorem, no determination of a charged pole, and no selection of a time coordinate. The exact Haar integral is a different object from the value at its maximizing configuration.

[Checks](flux.log) use direct complex matrices on $4^4$, planar momentum factorization, one-link updates, a flat twist rival, 48 random challenges and 96 maximal-cut checks in two dimensions. Random fields challenge the sign and normalization. The inequality itself is analytic. The software uses only Python and NumPy.
