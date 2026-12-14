# Seven first-order mass lifts at fixed 0111

**Two nine-dimensional families of tangent vectors survive through degree five.** On the rank-seven charts in the earlier cubic classification, order four eliminates both dense strata. Their two boundaries contain survivors. Each family lifts three L pairs and two in each colored sector at first order. This leaves at most seven pairs if an extension exists. Formal continuation, the joint shape equations and physical masses are open for these families.

These tangents differ from the mixed $a_{16}+3a_{21}+a_{24}$ tangent in the other LAW-0148 test. That direction alone has only five first-order lifts. All dimensions here refer to affine tangent vectors over characteristic zero before dividing out rescaling. The derivation uses ordinary power series at fixed geometry and the physical quotient.

## Charts and fourth order

Use the [prior chart census](components0111.csv), [charged map](couplings.csv) and [factor exchange](https://github.com/prabhatg/no-time-physics/blob/d6afbff780e314cbe4c1a22db10099c6f2579c46/campaign/agent-a/studies/LAW-0147/supplement/exchange.py). They reduce the question to 21-1 and its boundary 17-1 plus their exchanged images 42-1 and 34-1. Exchange reverses the deck generator and interchanges Q and Qc, preserving the existence of a lift. This calculation assumes the earlier chart census and exchange identification. It computes the saturation on these charts by exact elimination on the open set of nonzero rank minors.

Write $a=\sum u_i a_i$, $x=u_{16}$, $y=u_{24}$, $z=u_{17}$ and $t=u_{21}$. Here $t$ denotes a coordinate. On 21-1 and 17-1, $xy\ne0$ and $u_{22}=u_{23}=u_{25}=0$. The dense stratum has $z\ne0$. Let the reduced residual in the archived splitting be $-p+F+T+\cdots$, with degrees three, four and five. The [elimination log](classify.log) gives the pivots. On $p=0$ one has $t\ne0$ since the final equation at $t=0$ is $-2x^2 y=0$. Also

$$
u_1=u_{13}=u_{15}=0,\quad u_9=-u_{11},\quad
u_3=u_5=x(t-3y)/t,\quad
u_{19}=y(t-3y)/(3x),\quad u_7=z(18y-t)/(6x).
$$

With $J=Dp(a)$ one must solve $Jb=F(a)$ for the free second addition $b$. Rows 8 and 2 of $J$ vanish identically. Their obstruction values are

$$
F_8=2x^2y(t-3y),\qquad F_2\big|_{t=3y}=z^2y^2 .
$$

Thus $t=3y$ and $z=0$. The historical witness gives $F_8=6$. On the boundary, the seven charged entries occupy distinct rows and columns in each sector. Their product is $-x^2 y^3 u_{12}u_{18}$, so write $r=u_{12}$ and $v=u_{18}$ and impose $xyrv\ne0$.

The symmetric $J$ has rank 11 on the entire remaining open set. A principal minor equals $-44000x^{10}y^{12}$ and the script constructs 15 independent kernel columns $K$. The full projection $K^T F$ vanishes precisely when

$$
u_{11}(u_2+u_4)=6y(u_8+u_{10}).
$$

This leaves dimension 12. No minor depending on another free coordinate was inverted.

## Fifth order

Use the inverse of the above principal block padded by zeros as $L$, and let $b_0=LF$. All fourth-order solutions are $b=b_0+Kh$. The remaining equation with third addition $c$ is

$$
Jc=T(a)+DF(a)b-\tfrac12D^2p(a)[b,b].
$$

The projected quadratic term in $h$ vanishes by the cubic table. Label kernel columns by their free input coordinates, in the order printed in the log. For projected rows $E_i$ using these labels, the combinations $E_{18}$, $E_2-E_4$, and $E_2+E_4+u_{11}E_8/(3y)$ also annihilate every linear variation in $h$. Removing nonzero factors gives

$$
\begin{aligned}
24xv+37y(u_2-u_4)-18yu_{20}&=0,\\
296xv+273y(u_2-u_4)-222yu_{20}&=0,\\
u_2+u_4&=0.
\end{aligned}
$$

Consequently $u_2=u_4=0$, $3yu_{20}=4xv$ and $u_{10}=-u_8$. All projected rows vanish after one further kernel adjustment. A complete parametrization of the surviving tangents is

$$
a=u_0a_0+u_6a_6+u_8(a_8-a_{10})+u_{11}(a_{11}-a_9)+r a_{12}
+u_{14}a_{14}+x a_{16}+v a_{18}+\frac{4xv}{3y}a_{20}+y(3a_{21}+a_{24}).
$$

One choice for the second coefficient has the following entries, which may vanish at special parameters.

$$
b_7=\frac{y(-16ry-3u_{14}x+2xu_8)}{2x},\quad
b_8=\frac{9u_{11}u_{14}^2y-80x^2v^2}{54y^2},\quad
b_9=-2xv/3,\quad b_{23}=4xv/3.
$$

Take $c$ equal to $L$ times the right hand side of the fifth equation. These are free additions to the recursively solved cochains. The direct control uses $x=y=r=1$, $v=3$ and the other five free inputs zero. Its $c$ entries at 3, 5, 7, 19 and 22 are $3,3,-476/3,-10,-8/3$. The [direct calculation](sample.log) constructs the full fourth primitive with 850,560 terms and checks all 26 fifth pairings in both orders. Only nonzero traces are printed.

## Replay and adversarial checks

Run `bash run.sh` here with GNU C++17, Python 3.12, SymPy 1.14, Z3 4.15.4 and Lean 4.19. Run `bash run.sh certificate` to check the symbolic classification and formal implications using the stored tensors. The latter skips the C++ calculations.

The [ambient resolution, chart census and charged map](https://github.com/prabhatg/no-time-physics/tree/d6afbff780e314cbe4c1a22db10099c6f2579c46/campaign/agent-a/studies/LAW-0147) and the [positive cubic table](https://github.com/prabhatg/no-time-physics/blob/4aba9ca41543b6acd0d329ca484e3b048f6d17db/campaign/agent-a/studies/LAW-0147/audit/branches/cubic0111.csv) are shared inputs. The C++ kernel shares the direct audit's chart contraction and product. It extends the primitive linearly by retaining pivot contributions on nonexact sources. These contributions alone do not solve nonzero classes. On the arcs passing each earlier equation their summed sources are exact, where this linear extension agrees with the original solver.

[full.cpp](full.cpp) builds the whole degree-four tensor by polarization, and [fifth.cpp](fifth.cpp) builds the degree-five tensor restricted to the linear subspace after $t=3y$, $z=0$. Each record gives the output index, sorted monomial indices and a coefficient scaled by $12^n$. The full degree-four tensor is needed to take off-subspace derivatives. The separate [sample](sample.cpp) tests the original recursion without constructing the polarized tables. It uses a different trace evaluation with the same resolution and differential. [Lean](Chart.lean) checks the integer linear implications after clearing denominators. [Z3](rival.py) searches over reals and finds false survivors on dropping any of the three scalar constraints. The characteristic-zero result uses [exact symbolic identities](classify.py). Neither formal tool verifies the geometric model.
