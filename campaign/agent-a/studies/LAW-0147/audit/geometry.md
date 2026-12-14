# Shape variations of the handoff rays

Use the zero-based [LAW-0146 resolution](https://github.com/prabhatg/no-time-physics/tree/f31dfd09f39fdf682834fa6495ac138dacfdc989/campaign/agent-a/studies/LAW-0146) on the free quotient of the intersection of two Fermat cubics P, Q and a bilinear F in P³ × P³. Each parameter adds the indicated monomial with unit coefficient.

* $X_i$ means $x_i x_2 x_3$ in P and $Y_i$ means $y_i y_2 y_3$ in Q, for $i=0,1$.
* $b_{ij}$ means $x_i y_j$ in F, for $ij=00,01,10,22,33$. Keep $b_{11}$ at its initial value.

The nine normal representatives are independent after reducing by boundaries and so span the nine-dimensional invariant tangent. The quotient weights allow just two off-diagonal bilinears. The script differentiates both the Koszul differential and the gradient rows, retaining the factor 1/3 in the cubic rows. These differentials are affine-linear in the coefficients.

For each variation, project its End derivative on every invariant generator to $H^2(\mathrm{End}\,T)$. Only the missing diagonal $z=b_{00}$ at 0111 or $z=b_{33}$ at 1110 acts. Its rank is eight, with kernel 18 or 16 respectively. The map **from shapes** for each fixed handoff ray with unit entries has rank one.

## Second shape derivatives and the other cubic equation

Fix the straight bundle ray at zero shape change. Take the moving tangent bundle as reference at $t=0$. Write the differential as $d+\epsilon V+\epsilon^2 vW$ with tangential V and missing diagonal derivative W. Take the deformation $ta-\epsilon t h+\cdots$, with $dh=Va$. Since $a^2=0$, through total degree three the remaining equations at $\epsilon^2 t$ and $\epsilon t^2$ are respectively

$$v[Wa]=[Vh],\qquad [ah+ha]=0.$$

Here $v$ is half the second derivative. Tangential acceleration gives zero class. The script polarizes all mixed coefficients and verifies the primitives on the original complex. Adding an invariant cocycle to h contributes no class by the tangential test and LAW-0146's vanishing polarized quadratic. This slice allows no independent pure $\epsilon$ shift of the bundle or t-dependent change of geometry. Other choices can change the equations.

At **0111** order the eight velocities as $(X_0,X_1,Y_0,Y_1,b_{01},b_{10},b_{22},b_{33})$.

* For $a_{16}$ the first equation gives $v=b_{01}b_{10}+X_0Y_0/9$. The second has a single obstruction $4b_{01}$ in row zero. Together they give $b_{01}=0$ and $v=X_0Y_0/9$. Thus $X_0=Y_0=1$ with other velocities zero passes through this order with $z=\epsilon^2/9$. Keeping $z=0$ on that path fails.
* For equal entries at 12,13,16,17 the second requires $Y_0=b_{01}=0$ and the first then gives $v=0$. For 18,19,22,23 one gets $X_0=b_{10}=0$ and $v=0$.

At **1110** order the velocities as $(X_0,X_1,Y_0,Y_1,b_{00},b_{01},b_{10},b_{22})$. Both tests of $[ah+ha]$ vanish. For equal entries at 12,13,15,16 the remaining conditions are

$$X_0Y_1+X_1Y_0=0,\quad 3X_0Y_0+X_0Y_1-X_1Y_0-3X_1Y_1=0,$$
$$v=(-X_0Y_0+X_1Y_0+2X_1Y_1)/18.$$

Interchange X and Y for 17,18,20,21. See [0111](jet0111.log) and [1110](jet1110.log) for all row data. These tests establish only the displayed orders of the bundle equation.
