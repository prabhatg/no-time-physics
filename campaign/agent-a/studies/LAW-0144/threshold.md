# A gauge calibration for a six-flavor Yukawa tensor

## Published input and regime

Use [Lukas, Ovrut, Stelle and Waldram, Eqs. 6.7 and 6.10–18](https://arxiv.org/pdf/hep-th/9806051) at first order in the interval expansion. Work at the matching scale in the supplied $h^{1,1}$ sector with vanishing matter expectation values, no mobile five-branes, fixed complex structure, and no additional thresholds, worldsheet instantons or Kähler mixing. Assume the protected sector's displayed kinetic terms apply on the quotient. Use their dimensionless moduli, with $X=T+\bar T$, $s=S+\bar S>0$, $N=CX^3/6$ and $G=-\partial_X^2\log N$. The two gauge kinetic functions are $f_{1,2}=S\pm\epsilon\beta\cdot T$. Their trace and orientation convention for β is proportional to the Chern covector c. We only need its direction here. Measure or supply separately

$$\delta=\frac{\mathrm{Re}(f_1-f_2)}{\mathrm{Re}(f_1+f_2)}
=\frac{\epsilon\,\beta\cdot X}{s},\qquad
u=\frac{c}{c\cdot X},\quad v=G^{-1}u.$$

Require small local warping and $|\delta|\ll1$. The hidden coupling is a theoretical calibration, with no demonstrated laboratory access. The derivative below varies the threshold at fixed real X, holding other inputs fixed. Gauge couplings satisfy $g_i^{-2}\propto\mathrm{Re} f_i$ at this order. The superpotential cubic, after stripping the common group tensor and coupling, is C. The reference calls the divisor sector 27. We use conjugate labels as specified in [the geometry note](geometry.md).

The matter kinetic metric and moduli Kähler potential at zero matter are

$$Z_{ij}=N^{1/3}\left[G_{ij}-\delta u_k\left(G^{k\ell}\partial_iG_{j\ell}+\tfrac13G_{ij}X^k\right)\right],\quad K=-\log(sN).$$

Thus canonically normalized couplings involve $e^{K/2}$ and three inverse kinetic square roots. Define I to be the **squared** norm of the physical Yukawa tensor divided by $g_1^2$ after stripping a constant group and superpotential convention. More precisely, define $\widehat G=Z/N^{1/3}$ and normalize the remaining constant to give

$$I=\frac{1+\delta}{N^2}C_{ijk}C_{abc}\widehat G^{ia}\widehat G^{jb}\widehat G^{kc}.$$

The factor $1+\delta$ comes from the visible inverse gauge coupling. The two powers of N come from K and the three matter legs. Sum ordered indices, including multiplicities. I is invariant under unitary flavor rotations of this canonically normalized sector. Ratios to its tree value also cancel the overall constant.

## Reduction to a directional derivative

Hessian symmetry gives $u_kG^{k\ell}\partial_iG_{j\ell}=\partial_vG_{ij}$. Homogeneity gives $GX=\partial\ln N$, $X^TGX=3$, and $\partial_v\ln N=1$. Define $X'=X-\delta v$. Then

$$Z=N(X')^{1/3}G(X')+O(\delta^2),\qquad
N(X')=N(X)(1-\delta)+O(\delta^2),$$

$$I(X,\delta)=I_0(X')+O(\delta^2),\qquad
I_0(X)=\|C\|_{G^{-1}}^2/N^2.$$

This is an algebraic equivalence for the specified observables. It does not redefine the input geometry. It identifies a serious degeneracy. A tree calculation at a displaced shape can mimic the correction unless X is fixed independently. Furthermore $v=X/3+v_\perp$ and $\|v_\perp\|_G^2=c^TG^{-1}c/(c\cdot X)^2-1/3$ is the shape invariant b in 0143. Consequently

$$\partial_\delta I|_0=-\partial_{v_\perp} I_0,\qquad
|\partial_\delta I|_0^2\le b\,\|\nabla I_0\|_G^2.$$

The mixed curvature covector fixes the direction and strength of this derivative once the gauge asymmetry and geometry are given. The inequality is Cauchy–Schwarz. At $X=A+B$, $v=X/3$. The entire gauge-normalized tensor is unchanged through first order in a common parallel choice of canonical frame. A null shift by itself is a weak test.

## Nonaligned prediction

On $X=xA+yB$ with $r=x/y>0$ and $D=r^2+r+1$, the shape ratio is a Kähler input, distinct from the circle probe measurement of 0143. Contract the full six-dimensional tensor, retaining primitive modes. Direct inversion gives $\partial_\delta\ln r'|_0=-(r^2-1)/(2D)$, where $r'$ is evaluated at X′. Exact contraction yields

$$I_0=\frac{3(8r^6+26r^5+49r^4+56r^3+49r^2+26r+8)}{2D^3},$$

$$\boxed{\partial_\delta I|_0=
\frac{3r(r^2-1)^2(r^2-2r-2)(2r^2+2r-1)}{4D^5}}.$$

For $r\ge1$ the sign changes at $1+\sqrt3$. In particular the effect at 2 is small. Its fractional slope is about −0.00143. A quantitative application would need bounds on omitted terms much smaller than the predicted change. No such bound is supplied for a physical vacuum.

An additional diagnostic uses normalized external directions A and B, assumed independently identifiable. They can be nonorthogonal superpositions. Since $C(A,A,B)=C(A,B,B)$,

$$R=\left|\frac{Y_{\hat A\hat A\hat B}}{Y_{\hat A\hat B\hat B}}\right|^2
=\frac{Z(B,B)}{Z(A,A)},\qquad R_0=\frac{r^2(r^2+2r+2)}{2r^2+2r+1},$$

$$\partial_\delta\ln R|_0=-\frac{(r-1)(r+1)^3(2r^2+r+2)}
{D(r^2+2r+2)(2r^2+2r+1)}.$$

| r | I at zero | I slope | R at zero | ln R slope |
|---|---:|---:|---:|---:|
| 1 | 37/3 | 0 | 1 | 0 |
| 2 | 4248/343 | −297/16807 | 40/13 | −162/455 |
| 3 | 27237/2197 | 3312/371293 | 153/25 | −2944/5525 |

At $1+\sqrt3$ the labeled ratio still has a nonzero slope. A theory that keeps the same gauge functions but omits matter-metric corrections predicts constant R and I slope $I_0$. The two tests distinguish it at 2. Data at fixed X violating the signs in the controlled limit would falsify this truncated matching. Ratios at a freely refitted X cannot.

[Code](transfer.py) constructs the connection term by explicit index contraction and compares the norm derivative with a separate substitution into the tree metric. Checks include reciprocal shape and a reserved primitive perturbation $X=2A+B+(-2,2,0,0,0,0)/20$ in the orbit basis. The latter is ample by the 27 line inequalities on each cubic. Here the I slope is about −0.02046. The rational two-ray formula no longer applies. [Exact log](transfer.log) · [Plot data](slopes.csv)

The physical scope is narrow. Corrections to the assumed action, light-sector mixing, Wilson lines, stabilization or running can alter these relations. [Five-brane positions enter the gauge asymmetry directly](https://arxiv.org/pdf/hep-th/9808101) through Eqs. 4.22–24. This calculation predicts neither the nine complex-structure Yukawas nor the low-energy Standard Model mass matrices.
