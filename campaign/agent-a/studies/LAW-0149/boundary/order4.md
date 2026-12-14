# Moving boundary at bundle order four

**For fixed tangent on 17-1 the velocity space drops from four dimensions to three if $u_{11}\ne 0$.** For $u_{11}=0$ all four survive this step. The third transverse shape coefficient must vanish in both cases. These are joint statements through bundle order four and shape order three. The transported result applies to 34-1 by factor exchange.

Use the [boundary definitions](README.md). Let $w$ be a remaining first velocity $(X_1,Y_1,b_{22},b_{33})$, let $z$ be any second tangential velocity, and let $\beta$ be the third coefficient of $b_{00}$. The mixed table has no $R$ entry involving $w$ for **any** bundle vector, and no $B$ entry involving $w$ in either slot. Thus $D_a R(w)b$, $D_a B(w,w)b$ and the polar cross term in $w,z$ vanish. The degree-four equation is

$$
Jb = F(a)+E(w)+R(z)+\beta g.
$$

To compute $E$, take $V_1=a$, solve $dV_j=-U_w V_{j-1}-\sum_{i=1}^{j-1}V_iV_{j-i}$ for $j=2,3$ in the original splitting, and retain the terms involving $w$ in the class of $U_wV_3+\sum_i V_iV_{4-i}$ with $1\le i\le 3$. This recursion sets free additions to zero. Their contributions above come from collecting the Taylor coefficients of the lower residuals in the same splitting. In particular the derivatives of $-p$ give $-Jb$. The vanishing lower classes ensure that the split primitives sum to exact solutions on this locus.

The [polarized calculation](order4.cpp) verifies 1,630 mixed quartic monomials, both traces and closure. [Stored entries](order4.dat) have four variable indices, the output index, then the negative coefficient scaled by $12^4$. Shape index $j$ is encoded by $100+j$. The [projection](order4.log) gives

$$
K^TE(w)=\frac{x^2 X_1u_{11}}9(e_{13}-3e_{14}),\qquad
g^TLE(w)=-X_1xy/3,\qquad g^TLR(z)=0.
$$

Since $K^TF=K^TR=K^Tg=0$, the bundle condition is precisely $X_1 u_{11}=0$. On either component take $b$ equal to $L$ times the entire right hand side plus $Kh$. Substitution in the transverse cubic gradient then gives $64\beta/55$ since $g^TLg=64/55$. The terms in $X_1$ cancel. Thus $\beta=0$ is necessary and sufficient along with the velocity condition at these orders. Taking $X_1=u_{11}=x=1$ would leave a projected residual $1/9$ in row 13 even though all earlier equations pass.

Run `bash extension.sh` after `bash run.sh` in this directory. The certificate mode skips regeneration of the cochain table. The checks use exact arithmetic and the same imported geometric assumptions. Higher orders remain open.
