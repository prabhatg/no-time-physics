# The first moving obstruction

**VERIFIED within the finite model.** Use complex coefficients, the invariant resolution at 0111, zero charged fields and the tangent bundle of each moving threefold as the reference. Orders refer to a formal parameter. The unified theory is the objective. Elapsed physical time plays no role here.

## First-order space and the mixed control

**VERIFIED.** [first.py](first.py) rebuilds dimensions 26 and 9. Locally split the Atiyah extension by lifting a shape to the tangent bundle of the deformed variety. This is a section of the forgetful map on first-order deformations. Thus its connecting obstruction vanishes. In this splitting the joint space is
$$
H^1(\operatorname{End}E)^{\rm inv}\oplus H^1(TX)^{\rm inv}.
$$
The choice of splitting matters for coefficients. Write $d_z=d+\sum z_i U_i$ in the given presentation. The nine labels are $X_0,X_1,Y_0,Y_1,b_{01},b_{10},b_{22},b_{33},b_{00}$. Each $U_i$ changes the Koszul differential and the monad arrows. Bundle and shape initially both cost one. The mixed term $U_z A$ has order two, which explains why a first-order lift does not settle the coupled problem.

**VERIFIED.** On $a=e_{16}+3e_{21}+e_{24}$ put $X_1=t\xi+\cdots$, $Y_1=t\eta+\cdots$. The two fifth rows are $\xi^2/6$ and $-2\xi T/3$ in the parent coordinates. The dual radial term is $2\xi\eta^2/27$ modulo $\xi^2$. See [the first test](first.log), [parent coefficient construction and endpoint](https://github.com/prabhatg/no-time-physics/blob/d773d69090a8eb0c71121f3aed12f9d914a4e7ed/campaign/agent-a/studies/LAW-0150/velocity/scalar.md).

**CONDITIONAL.** If the cyclic scalar and its mixed derivatives compare in families, integration in $T$ and division by four for the four bundle powers give
$$
\left.\partial_\xi P_7\right|_{\text{fifth locus}}=-T^2/3+\eta^2/54.
$$
The $b_{22},b_{33}$ slopes in this derivative vanish. The $-1/3$ is exact, and setting this partial alone to zero would lose the delayed coefficient $\chi=[t^2]X_1$. The true stationarity test has $9\chi-18T^2+\eta^2=0$, including the Hessian of $P_6=\xi^2/12$.

**CONDITIONAL.** Recount weights after setting $\xi=0$. Here Euler weight is order minus the missing-coordinate character, with representatives chosen as in the parent. The velocities $\eta,b_{22},b_{33}$, four delayed tangents $X_0,Y_0,b_{01},b_{10}$ and $T$ have weight one. The normal combination $N_c=[t^4]b_{00}-[t^2]b_{01}[t^2]b_{10}$, $\chi$ and three transverse coordinates have weight two. At scalar order eight the allowed weight is one modulo three. Each bundle factor costs at least one more than its shape weight and there are at least two. Thus a remainder in shapes alone has weight one or four. This bound uses the regular reference and equivariance. The [parent two-order contraction](https://github.com/prabhatg/no-time-physics/blob/d773d69090a8eb0c71121f3aed12f9d914a4e7ed/campaign/agent-a/studies/LAW-0150/alternate/README.md) and the missing character remove the seven pure linear slopes. These are model inputs. The remainder has weight four. The equations
$$
9N_c+2\eta T=0,\quad 9\chi-18T^2+\eta^2=0,\quad
2430+54N_c\eta-58\eta^2 T+180T^3-90T\chi=0
$$
give $2T\eta^2=81$. Joint stationarity through seven implies $P_8=\mathcal EP_8=0$ by the chain rule along the arc and the parameter variations. But $4P_8-\mathcal EP_8=54T$. The contradiction depends on every assumed zero. [Z3](z3.log) shows how an extra linear slope can defeat it. This mixed argument does not use the rank-seven family as a substitute for its own tangent.

## The charged families

**VERIFIED.** The leading bundle vector on 17-1 has coordinates
$$
(u_0,u_6,u_8,W,r,k,x,v,y)=(a_0,a_6,a_8,a_{11},a_{12},a_{14},a_{16},a_{18},a_{24}),
$$
with $a_{10}=-u_8$, $a_9=-W$, $a_{20}=4xv/(3y)$ and $a_{21}=3y$, all others zero. The charged open set has $xyrv\ne0$. Use the [exchange of factors](https://github.com/prabhatg/no-time-physics/blob/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0148-review/boundary/gradient.md) on 34-1. Its nine entries in the same order are $(a'_6,a'_0,a'_2,a'_5,a'_{18},a'_{20},a'_{23},a'_{12},a'_{25})$. Exchange $X_i,Y_i$ and $b_{01},b_{10}$ as well. $b_{22},b_{33},b_{00}$ are unchanged. Use the transported splitting. This gives one calculation and an exact symmetry.

**VERIFIED.** The mixed quadratic equation forces the first normal velocity to zero since $g=y e_{15}-2x e_{23}+2y e_{25}\ne0$. At degree three rows $3,19,13,22$ successively set the first $b_{10},b_{01},Y_0,X_0$ to zero, then the second normal coefficient vanishes. At four the projected condition is $\xi W=0$. **CONDITIONAL.** The reciprocal normal cubic sets the third normal coefficient $\beta$ to zero through $64\beta/55=0$. This uses the parent shape equation. The following direct algebra allows unrestricted fourth normal coefficient $n$, conditional on this third-order restriction when applied to a joint solution.

**VERIFIED.** Use $J=Dp(a)$ for the negative cubic $-p$, $L$ the padded principal inverse, $K$ the fifteen kernel columns, and $U$ the derivative of $a$ in the nine chart coordinates. The code checks the principal determinant $-44000x^{10}y^{12}$. Let $b$ be the second bundle addition after solving the image equations at four. Keep all 15 free coordinates and every second tangential shape coefficient. For $q=K^T R_5$, the [exact elimination](joint/motion.py) gives
$$
3q_{13}+q_{14}=x^2y\xi^2/6.
$$
Hence $\xi=0$ even at $W=0$. Rows 4 and 13 now fix two free coordinates, and all 15 rows vanish identically on substitution. No division by $W$ or $\xi$ occurred. The delayed $X_1$ is retained.

**VERIFIED.** Let $f$ denote the nine chart coordinates and $D$ the derivative of $b$ in the remaining thirteen parameters. After the third addition $c=LR_5$ the [sixth computation](joint/solve6.py) gives
$$
U^T R_6=\eta\,\nabla_f G,\qquad a^T R_6=6\eta G,\qquad
G=rx^2vy^2/9.
$$
The $r$ row forces $\eta=0$. This result uses the direct projected source. In particular, the $v$ row is $\eta r x^2y^2/9$ and the $W$ row vanishes. Changing $c$ by a kernel vector contributes the derivative of the fifth source in that direction. The program checks its annihilation by $D^T$ and $U^T$. Fourth additions enter by $-J$.

**CONDITIONAL.** On this fifth locus the scalar derivative in $f$ at order seven is precisely $U^T R_6$. Variation of the compensating bundle terms starts at order two and cannot contribute before eight. The thirteen free directions similarly have zero scalar derivative through seven. Therefore $P_7=\eta G+C(\text{shapes})$. The identity is regular at $r=v=0$ since only $x,y$ were inverted. Set $x=y=1$ and the other seven coordinates to zero. This is the mixed tangent above with $\xi=0$ and arbitrary remaining shape coefficients. The parent endpoint calculation gives $P_7=0$ identically there, hence $C=0$. Equivalently the first nonzero radial term has six bundle powers. Differentiating in $\eta$ now gives the sixth shape row $G$. It cannot vanish on either charged family. At the balanced point $(r,x,v,y)=(6,1,3,1)$ this row equals **2**. This tests a different shape and a later order than the tuned normal fifth equation.

**CONDITIONAL.** The assumptions include regularity, $\mathcal W(0,z)=\mathcal W_u(0,z)=0$, a common residue normalization, a cyclic scalar in families, and identification of its mixed variation with the twisted pairing. The trace kills the internal Koszul-twisted part in the total model. No strictly multiplicative direct Čech-to-Dolbeault projection through eight has been established. [Ashmore et al., arXiv:1806.08367](https://arxiv.org/abs/1806.08367) motivates the heterotic superpotential and higher algebra. It does not establish this particular finite reduction.
