# Independent challenge • same horizon, distinct actions

**Test.** Could the 0402 interpolation be forced by a fixed horizon acceleration, a universal conservative force, convex field dynamics, the two limiting regimes and even the response and slope at the transition? I used the 0402 lock and no rotation curves. I granted all these assumptions. The target is the force on a test body in a static, isolated, spherically symmetric source at twice the transition baryon acceleration. A rival must respect the same normalization, charge independence and gravitational flux.

## A counterexample at the level of the action

Write $a=g_\dagger>0$, $y=g_{\rm bar}/a$ and $F(y)=g/a$. Take

$$
F_0(y)=\frac{y}{1-e^{-\sqrt y}},\quad D_0(y)=\int_0^y F_0(s)\,ds,\quad
D_1(y)=D_0(y)+3 t^3(1-t)^3\mathbf{1}_{1<y<4},\quad t=(y-1)/3.
$$

Define $F_1=D_1'$. Throughout the modified interval,

$$
p=F_1-F_0=3t^2(1-t)^2(1-2t),\qquad
q=F_1'-F_0'=2t(1-t)(1-5t+5t^2).
$$

The primitives, forces and first force derivatives agree at both ends and everywhere outside. Even complete asymptotic expansions at zero and infinity cannot tell these laws apart. The circular speed in the weak-acceleration limit of a point source obeys the same $v^4=GMa$ in both.

**Proof of admissibility.** With $x=\sqrt y$ and $z=e^x$, $F_0'=z/(z-1)-xz/[2(z-1)^2]>1/2$ from $z\ge1+x$. The positive slope margin $F_0/y-F_0'=xz/[2(z-1)^2]$ decreases for $1\le x\le 2$ since its derivative has the sign of $z-1-x(z+1)$. Its minimum on that interval exceeds 1/7 using $e^2<8$. There $|q|<1/2$ and $|q-p/y|<1/7$ by [exact polynomial checks](rival.py). Therefore $0<F_i'<F_i/y$ for positive y. Thus $F_i/y$ decreases to 1, $F_i$ rises from 0 to infinity, and both laws are attractive and invertible. [Output](rival.log). The calculus is analytic, the inequalities are checked by Z3 and exact rationals.

For each law construct the convex conjugate $U_i(s)=\sup_{y\ge0}(sy-D_i(y))$ for $s\ge0$. Then $U_i'=F_i^{-1}$ and $U_i''>0$ at positive s. In particular the **local** field action density itself agrees outside the corresponding field band since both the maximizing flux and the primitive agree there. Use the nonrelativistic potential theory of [Bekenstein and Milgrom (1984)](https://doi.org/10.1086/162570) with field term $-a^2 U_i(|\nabla\Phi|/a)/(4\pi G)$, matter term $-\rho\Phi$ and ordinary kinetic terms. Variation gives

$$
\nabla\cdot[\mu_i(s)\nabla\Phi]=4\pi G\rho,\qquad
s=|\nabla\Phi|/a,\qquad \mu_i(s)=U_i'(s)/s.
$$

The field energy integrand is convex in the gradient. Its radial and tangential Hessian eigenvalues in dimensionless variables are $U_i''$ and $U_i'/s$, both positive away from zero. The spherical flux equation $s\mu_i(s)=GM(<r)/(a r^2)=y$ recovers each response. Universal matter coupling cancels test mass. Translation and rotation invariance allow total momentum and angular momentum conservation for isolated sources with appropriate boundary conditions. Use the same outer sphere or background subtraction for the logarithmic deep potential. This argument supplies no relativistic stability or cosmological completion. A static elliptic equation has no finite propagation law on its own.

**Scope.** This is a synthetic adversary, with the shape and support chosen by hand. Its strict interior inequalities also hold under sufficiently small smooth perturbations of the primitive supported in a compact subinterval avoiding any finite set of point calibrations, by continuity and compactness. This leaves all jets at those points intact. It does not address arbitrary integrated calibrations. A deeper principle specifying the action could defeat the counterexample. Nor is this a construction of the locked velocity law for arbitrary disks. In general the algebraic vector prescription has curl $\nabla(F/y)\times\mathbf g_{\rm bar}$, so even a conservative completion requires separate geometric care.

## Design only

At y=2 the force increment is exactly $4a/81$. Assume identical calibrated radius and source, and read circular speed with a Gaussian total error on log speed. The two means differ by .009258 in log units. For equal prior odds on these **two fixed** hypotheses, the base/rival density ratio at the rival mean is $\exp[-(.009258/\sigma)^2/2]$. At σ=.005 it is .180 with .457 two-sided size-.05 power. At σ=.0025 it is .00105 with .959 power. These are design values on an ideal spherical source. They exclude any search over bump parameters and give no empirical model odds.
