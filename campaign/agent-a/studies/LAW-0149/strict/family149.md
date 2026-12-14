# A finite moving family on the strict 0111 control

At both the pure $t a_{16}$ solution and the left-right balanced $t(a_{12}+a_{13}+a_{16}+a_{17})$ solution, **eight independent shape coordinates extend together** in the classical bundle equation. They lie on the rank-three bilinear locus
$$
b_{00}=bc,\qquad (b,c,h,k)=(b_{01},b_{10},1+b_{22},1+b_{33}).
$$
Here $b_{22},b_{33}$ are increments. Write $X,S,Y,T$ for $X_0,X_1,Y_0,Y_1$. Both amplitude and shapes can be small independently. The construction changes the bundle even at zero amplitude when shapes move. It addresses two controls, separate from the mixed LAW-0148 direction.

## Construction

Use the shear $x'_1=x_1+b x_0$, $y'_1=y_1+c y_0$ and leave the remaining variables unchanged. This commutes with the quotient action. Then $F=x'_1 y'_1+h x_2 y_2+k x_3 y_3$. In either factor denote the new coordinates by $z$ and take $(p,q,e)=(X,S,b)$ or $(Y,T,c)$. The original cubic becomes
$$
z_0^3+(z_1-ez_0)^3+z_2^3+z_3^3+((p-eq)z_0+qz_1)z_2 z_3.
$$
Choose its monad row to be
$$
((1-e^3)z_0^2-3e z_1^2+(p-eq)z_2z_3,\quad
z_1^2+3e^2z_0^2+qz_2z_3,\quad z_2^2,\quad z_3^2).
$$
The Euler contraction gives the displayed cubic. Thus replacing the normalized Jacobian by this row is an allowed bundle shift $B$ with unchanged equations. Use the usual bilinear rows. At the origin $B=0$.

[family149.py](family149.py) constructs an eight-term seed and applies the original Čech transfer with these rows. All computations take place over $\mathbb Q[X,Y,S,T,b,c,h,k]$. The [replay](family149.log) checks both Euler identities for the bilinear, the two cubics, invariance, and the differential and square on the full 2,328-entry cochain $a$. Specializing gives exactly the 544 entries of $a_{16}$. The same replay adds three polynomial seeds of lengths 7, 6 and 8. It checks their full differentials, matches the specialized cochains to indices 12, 13 and 17 respectively and verifies that the sum with the first cocycle still goes from the x block to its complement and has zero square. With $a$ denoting either the first cocycle or this sum, $B+t a$ solves the original moving-reference Maurer–Cartan equation polynomially. The compact-chart gluing argument in LAW-0147, physics/physical.md, applies locally in all parameters, subject to the same smoothness and rank conditions.

## Reciprocal test and its scope

Assume the classical cyclic cochain superpotential relative to the moving tangent bundle, flat reference with zero superpotential, no extra terms and vanishing charged fields. In summand order
$(0,2,3,4,5,10,1,6,7,8,9,11,12)$
all the monad arrows, the row shifts and the transferred cocycle go strictly forward. The normalized Jacobian and its shape variations have the same forward property, including variations off $b_{00}=bc$ taken in a fixed sheared chart. Čech and Koszul operations preserve the matrix indices. Consequently the trace of every word in the relative classical functional vanishes on this triangular subspace, for **arbitrary nearby shapes with the cochain held fixed**. This gives the partial shape derivatives as well. This interpretation requires the cyclic formulation and reference assumptions. The ordered Čech multiplication alone does not establish a cyclic off-shell action.

Under these assumptions the shape projection of the joint tangent space has dimension exactly eight for sufficiently small nonzero $t$ on each central ray. The family gives eight independent velocities. The LAW-0147 reciprocal calculation excludes the ninth with leading coefficient $2C\ne0$. This need not characterize every nonlinear branch or determine any amplitude. Flux, additional terms, physical masses and global selection are outside the test.

## Separate fixed-amplitude check at pure 16

[strict149.py](strict149.py) solves all nine first and all 45 second coefficients of the **bundle equation alone** by a different Laurent recursion at $t\ne0$ in the original chart. [Log](strict149.log). For $T_a v=av+va$, the coefficient of shape monomial $ij$ solves
$$
(d+tT_a)w_{ij}=-U_i v_j-v_i v_j
$$
with the exchanged terms added when $i\ne j$. Here $U_i$ differentiates the ambient differential. Each Laurent coefficient is checked directly, including the outgoing tail. The homogeneous terms at power zero for $X_0,Y_0,b_{01}$ are $-(a_3+a_5)/3,-(a_9+a_{11})/3,2a_1$. The $b_{00}$ compensation begins with $-a_{23}/t$. The $b_{01}b_{10}$ compensation begins with $+a_{23}/t$, so their poles cancel on the stated locus. The three quadratic sources on $X_0,Y_0$ vanish identically. This explains why the earlier restricted acceleration $X_0Y_0/9$ does not survive allowing pure shape bundle shifts. The two constructions need not choose the same first lifts. Bundle-only compensation in the ninth direction still violates the reciprocal constraint.

Run both scripts with the LAW-0147 audit modules on PYTHONPATH and assertions enabled.

## Independent bundle amplitudes

The script also checks the rectangular support on **each** of the four cochains separately. Thus any ordered product between two of them is zero. One can replace the common amplitude by four independent coefficients. The eight shape parameters project independently, and the four vertical derivatives specialize to four distinct cohomology basis elements at the origin. This gives a local twelve-parameter family before imposing additional physics. It is a lower bound on the dimension realized by this construction. A separate [cohomology argument](spectrum.md) controls the charged pairs.
