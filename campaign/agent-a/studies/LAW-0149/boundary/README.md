# Joint tests on the two rank-seven boundaries

**At fixed 0111 all nine parameters of the LAW-0148 family survive the bundle equation through degree five and the reciprocal shape tests through degree four.** One additional condition fixes a second-order bundle coordinate. For moving 0111, four shape velocities remain after the leading bundle and shape equations. [One further moving order](order4.md) leaves three velocities when $u_{11}\ne 0$ and four otherwise. Continuation is open.

Use the [LAW-0148 charts](../../LAW-0148/charts/README.md), their ordinary series, zero-based indices and classical singlet sector. The proof below treats chart 17-1. Under the earlier factor exchange, 34-1 inherits the existence result and the dimensions. Exchange interchanges the X and Y cubics and transposes the bilinears. The coordinate formulas use the splitting on 17-1. They need to be transported along with that splitting for 34-1. Neither the nine-dimensional locus nor its exchange amounts to an all-orders branch, a count of physical vacua or evidence for a measured spectrum.

## Tangent and notation

Write $a=\sum u_i a_i$, $x=u_{16}$, $y=u_{24}$, $r=u_{12}$ and $v=u_{18}$ with $xyrv\ne 0$. The other independent coordinates are $u_0,u_6,u_8,u_{11},u_{14}$. Also set

$$
u_9=-u_{11},\quad u_{10}=-u_8,\quad u_{20}=4xv/(3y),\quad u_{21}=3y.
$$

All other entries vanish. In the fixed bundle equation $dA+A^2=0$ take $A=t a+t^2(b-Z)+\cdots$, $dZ=a^2$, with free additions $b,c$ at orders two and three. Let $p,F,T$ be the archived tensors of the reduced residual $-p+F+T+\cdots$. Write $J=Dp(a)$ and let $L$ invert the principal block of the LAW-0148 chart, padded by zeros. Its determinant before inversion is $-44000x^{10}y^{12}$. Let $K$ be the columns of $1-LJ$ labeled by the free coordinates

$$
(0,2,4,6,8,10,11,12,14,16,17,18,20,21,24).
$$

Use $b=LF(a)+Kh$, with $h_0,\ldots,h_{14}$ in this order. The complete degree-five condition and third addition are

$$
S=T(a)+DF(a)b-D^2p(a)[b,b]/2,\qquad K^TS=0,\qquad c=LS+Kk.
$$

## Fixed geometry

For each shape variation $U$, the reciprocal test uses the twisted degree-three class of $A'(UA)$, integrating its leading coefficient in $t$. This is the mixed Hessian test under the classical holomorphic Chern–Simons comparison. It assumes no additional interactions or charged expectation values. The cochain calculation establishes the classes in the archived resolution. The physical interpretation requires identifying the class pairing with the mixed Hessian. Changes of nonzero trace normalization preserve each zero test after lower orders vanish.

For the transverse bilinear $b_{00}$, the degree-two gradient is $q(a)=0$ while $g=Dq(a)=y e_{15}-2x e_{23}+2y e_{25}$. The [exact calculation](verify.log) gives $K^Tg=0$ and $g^TLg=64/55$. The cubic shape coefficient is

$$
g^Tb+2xyu_{20}=-8x^2v/3+8x^2v/3=0 .
$$

Omitting either contribution would give a false exclusion. For the eight other variations the shape gradient vanishes through degree four. In particular their degree-four contribution from $b$ is $R_i^Tb=0$, since $R_i^TK=R_i^TLF=0$. The notation $R_i$ is defined below.

The bundle projection fixes $h_{13}=3h_{14}$ and

$$
h_4=\frac{9(h_1+h_2)u_{11}y+9u_{11}u_{14}^2y-80x^2v^2}{54y^2}-h_5 .
$$

After these substitutions, the transverse quartic shape coefficient is

$$
\frac{x}{55y}\left[31(h_2-h_1)y^2-32(h_{11}x+h_9v)y+24h_{12}y^2+32h_{14}xv+239u_6y^3\right].
$$

This fixes $h_{12}$ with coefficient $24xy/55$, leaving **12 free second-order additions** for each tangent. All $k$ drop out. As a control choose $x=y=r=1$, $v=3$, the five other tangent parameters zero, and $h_4=-40/3$, $h_{12}=1$ with all other $h$ zero. The bundle passes degree five and the shape residual is $24/55$. Changing $h_{12}$ to zero repairs the test.

## Moving geometry

The shape order in [mixed.dat](mixed.dat) is $X_0,X_1,Y_0,Y_1,b_{01},b_{10},b_{22},b_{33},b_{00}$. The cubic variations are $x_i x_2 x_3$ and $y_i y_2 y_3$ and the bilinears are $x_i y_j$. Each operator varies both the Koszul equations and the monad gradient. The transverse velocity must vanish since it multiplies $g\ne0$ at bundle degree two. For the eight remaining velocities $w$, put $U_w=\sum w_i U_i$, $dH_w=U_w a$, and take $A_2=b-Z-H_w$. With $\nu$ the transverse coefficient at shape order two, the next bundle equation in Serre coordinates is

$$
R(w)+B(w,w)+\nu g=0,\qquad
R(w)=[-U_w Z-\{a,H_w\}],\qquad B(w,w)=[-U_w H_w].
$$

Here $R_i$ is the coefficient of $w_i$. The terms $-p(a)$ and the projections of $\{a,b\}$, $U_w b$ and the second tangential velocities on $a$ vanish. Rows 3, 19, 13 and 22 give $-2b_{10}xy$, $4b_{01}x^2$, $-10Y_0y^2/3$, $2X_0xy/3$. Hence those four velocities vanish, and then $\nu=0$. The restricted scalar $a^TR(w)/3+a^TB(w,w)/2$ vanishes identically in $w$, so its tangential derivatives vanish. Transporting $q$ along the four remaining velocities gives the transverse shape equation

$$
g^Tb+8x^2v/3+X_1xy/3=0.
$$

In this moving calculation $b$ is free until the next bundle equation. This single linear condition is solvable for every $X_1,Y_1,b_{22},b_{33}$. The result concerns motion over the specified tangent family only.

## Calculation and adversarial checks

Run `bash run.sh` here using GNU C++17, Python 3.12 with SymPy 1.14 and Z3 4.15.4, and Lean 4.19. The shorter `bash run.sh certificate` uses stored coefficients. The files ambient.py, export.py, kernel.hpp, cubic0111.csv, full.dat and fifth.dat are the inputs from LAW-0148 charts. The common splitting and resolution limit independence.

* [mixed.cpp](mixed.cpp) verifies primitive equations, closure and both traces for all 26 inputs. Records are $t,i,j,k,q,c$. Type 0 adds $cu_j/12^2$ to row $q$ of the shape response $i$. Types 1 and 2 add $c w_i u_j u_k/12^3$ and $c w_i w_j u_k/12^3$ to rows of $R$ and $B$. The Jacobians in the bundle coordinates are symmetric before restriction.
* [normal.cpp](normal.cpp) computes both cup orders of $A'(U A)$ for the transverse variation. At each lower degree subtract the twisted boundary $D_A P=dP+[A,P]$ using the degree-three solver from [top.py](top.py). Taking the bare residue of a nonclosed coefficient is unjustified. The fifth grading of the top residue is $2$ and the other four are zero. No tangent input has zero weight, so an intermediate cubic of top weight never feeds a quartic of top weight through a single tangent bracket. Each [record](normal.dat) begins with degree $n$ and a coefficient divided on replay by $n\,12^{n+1}$. Indices $100+i$ denote $b_i$. The last contribution $g^Tc$ is added separately.
* [quartic.cpp](quartic.cpp) removes the exact term $D_A(tH_i)$ from $U_i A$ before forming the product. The leading class of the resulting second-order coefficient is $R_i$. The cubic shape polynomial is $a^TR_i/3$, whose derivative in direction $b$ is $R_i^Tb$ by symmetry. The pure quartic test verifies all 195 weight-allowed monomials in both orders, allowing $u_{20}$ to vary independently. All remaining weights are disjoint from the top class.
* [moving.cpp](moving.cpp) differentiates the transverse quadratic pairing on the transported tangent $a-\epsilon H_i$. If $dP=a U_{00}a$, the derivative of the numerator is $-H_i U_{00}a-a U_{00}H_i-U_i P$. The last term differentiates the changing boundary. Both orders agree for all $4\cdot55$ coefficients. Divide [the surviving entry](moving.dat) by $2\cdot12^4$.
* [verify.py](verify.py) checks exact rational identities, including the full kernel and projected degree-five equation. [Lean](Boundary.lean) proves implications for denominator-cleared integer variables. [Z3](rival.py) tests the reduced real equations, including failures after dropping the open set or the row that fixes $X_0$. Neither tool verifies the geometric comparison. Extension of the joint system to higher orders remains the next falsifier.
