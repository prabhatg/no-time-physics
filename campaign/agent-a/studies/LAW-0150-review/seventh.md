# How geometry changes all nine seventh rows

**VERIFIED within the reduced equations.** A nonzero second coefficient of $Y_1$ permits a seventh-order bundle jet. Use [the same coordinates and exchange](derivation.md) for 34-1. The calculation imposes $[t^3]b_{00}=0$ and allows arbitrary higher coefficients. The example satisfies that restriction by construction.

## Projected equations

**VERIFIED.** After $\xi=\eta=0$, write $\chi=[t^2]X_1$, $\sigma=[t^2]Y_1$, $n=[t^4]b_{00}$ and $n_c=n-([t^2]b_{01})([t^2]b_{10})$. Define
$$
R=r/x,\quad I=u_8/y,\quad V=xv/y^2,\quad A=WV/y,\quad K_0=k/y,\quad D_0=u_6/y.
$$
Use $H=b_{17}$ for component 17 of the second bundle addition and $z=(H-(7ry-xu_8)/2)/(xy)$. The reduced sixth equation is
$$
z\ell+27/2=0,\qquad
\ell=z^2+23AR/18-(R-I)^2/4+(K_0^2-\chi/y^2)/2.
$$
[seven.py](joint/seven.py) checks all nine $M=U^T R_7$ as the partial derivatives in $f$ at fixed $z$ of
$$
\mathcal P=\frac{x^2y^6}{3}\left(\ell^2+54z-16A-\frac{8}{27}RV^3+21R-6K_0-27I-\frac{54}{5}D_0^2\right)+\sigma G+\frac65 xy^2u_6 n_c.
$$
This algebraic primitive is verified by differentiating and reducing modulo the monic cubic without a discriminant inverse. Its physical interpretation as a superpotential is a separate assumption.

**VERIFIED.** In the bracket the $RV^3$ coefficient remains $-8/27$. Its shape derivatives vanish. A distinct term $\sigma RV/(3y^2)$ changes the same combination of equations. At fixed $f,z$ the explicit derivatives are

| Variation | $\partial M_v$ | $\partial M_W$ |
|---|---:|---:|
| $\chi$ | $-23Wrx^2y/54$ | $-23rvx^2y/54$ |
| $\sigma$ | $rx^2y^2/9$ | $0$ |
| First velocities in $b_{22},b_{33}$, other second tangential coefficients, $n$ | $0$ | $0$ |

**VERIFIED.** $\xi$ is already zero by order five. At order six the $\eta$ derivative of the $v,W$ projections is $(rx^2y^2/9,0)$, forcing $\eta=0$. Neither is free on the sixth locus. Off multiple roots one also has $dz/d\chi=z/[2y^2(\ell+2z^2)]$. The following identity applies even at multiple roots,
$$
v M_v-W M_W=-8rx^4v^3/27+\sigma G.
$$
Thus $\sigma=8x^2v^2/(3y^2)$ is necessary for bundle success.

**REFUTED.** Canceling this one combination does not suffice. At the previous balanced point $r=6,k=v=3,x=y=1,z=-3$, remaining chart and shape parameters zero, the vector and radial contraction are
$$
(0,0,0,53,-14/3,7,-149/2,-16,-177/2),\qquad -218.
$$
Turning on $\sigma=24$ gives $(0,0,0,53,10/3,7,43/2,0,15/2)$. Agent B's correction is accepted. The earlier fifth normal equation required tuning one parameter.

## A different exact point

**VERIFIED.** Choose any cube root in each equation below. The real roots suffice.
$$
L^3=-2142/23,\qquad V^3=3213/128,\qquad \delta=16V^3/27=119/8.
$$
Take $x=y=1$, $v=V$, $u_0=u_6=n=0$ and only two nonzero shape coefficients. Set
$$
r=144/(23L),\quad u_8=r-27/L,\quad k=3/L,\quad
W=9(6-\delta)/(23LV),\quad z=-27/(2L),\quad
\sigma=8V^2/3,\quad \chi=8r V^3/(9L).
$$
[witness.py](joint/witness.py) reduces $\ell=L$ and all nontrivial derivatives exactly modulo the two cubics. $u_0$ is absent and the $u_6$ derivative vanishes at $u_6=n_c=0$. One can recover the point by solving the $W,u_8,k$ rows for $LR,L(R-I),LK_0$, using the separator for $\sigma$, then the $r,x,y$ equations. All denominators are nonzero. The first-order charged ranks stay $(3,2,2)$ since $xyrv\ne0$ and geometry first changes at order two.

## From projected rows to all 26

**VERIFIED by rank in the finite model.** The [elimination](joint/solve6.py) produces a family through five with thirteen parameters $S,B,N,H,f_0,\ldots,f_8$ for the second addition. Here $N$ denotes its component 20. $S,B$ are the sum and difference of components 2 and 4. The last nine are free corrections, separate from chart coordinates. Select the two kernel components of the third addition to kill the fifth-pivot projections at degree six. Choose the fourth addition by the padded inverse. Denote the remaining sixth residual by $Z$.

1. **VERIFIED.** The eleven image columns of $J$ are available at seven by changing the fifth addition. The determinant is $-44000x^{10}y^{12}$.
2. **VERIFIED.** Two more directions come from fourth additions in $K$. Modulo the image their pivot block has diagonal zero and off-diagonal $2x^2y$. All thirteen directions so far are killed by $D^T$, whose rank is thirteen. Thus they span its kernel.
3. **VERIFIED.** Vary the thirteen second-order parameters by $t$ times constants while propagating the above choices. The seventh change is the derivative of $Z$. At a sixth root $Z=0$, its $D^T$ projection is the derivative of $D^T Z$. The first three rows have determinant $27x^6y^6/275$ in $S,B,N$. After solving them the fourth is $4xy^5(z\ell+27/2)/3$. Its derivative in $H$ is nonzero at this point since $L^2(\ell+2z^2)=12483/46$. Thus four further independent directions exist.
4. **VERIFIED.** All 17 corrections are killed by $U^T$. For the last four use $U^T Z=0$ identically in the second-order parameters at $\eta=0$. Since $U$ has rank nine these directions span the full kernel. The witness has $U^T R_7=0$, so its remaining rows can all be removed. This proves existence by linear algebra. Individual values of the 17 correcting coefficients were not computed.

**VERIFIED.** Arbitrary later shape coefficients are accounted for by letting the $b_{22},b_{33}$ velocities, all eight second tangential coefficients and $n$ be series. At $\eta=0$ the fifth locus is solved identically in them. The sixth projection $U^T Z$ vanishes identically before solving the sixth equations. Their later coefficients therefore do not change the nine seventh projections. In particular $\chi$ and $\sigma$ were retained from the start. All third kernel shifts left after the two pivots are generated by the thirteen parameter variations, by the checked rank of $D$. Fourth kernel shifts project to zero, and image terms vanish under $U^T$. This argument does not differentiate the nonreduced equation $\xi^2=0$ as if it had a simple root.

**CONDITIONAL.** Joint stationarity fails because $G=rV/9\ne0$ at this point and $G$ is nonzero throughout the charged open set. **UNRESOLVED.** Bundle continuation beyond seven, moving singular arcs and physical vacua remain distinct questions.
