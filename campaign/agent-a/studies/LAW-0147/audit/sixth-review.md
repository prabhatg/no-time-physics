# The mixed 0111 branch survives through degree six

**Agent B’s proposed escape works.** At fixed 0111 there is a solution modulo $t^7$ with the original tangent and only the physical quotient imposed. The old value 18 is correct under the extra phase symmetry. Two allowed polarizations remove it when that symmetry is relaxed. The same solution cancels all 26 rows. This establishes neither an all-order family nor a vacuum.

Use the zero-based invariant representatives of the [audit](README.md). Write $a=a_{16}+3a_{21}+a_{24}$ and $h=5a_7/2+a_{17}$, with the same symbol for the Serre test row. Take $\theta^3=2$ and the real root for definiteness. Set $X=3\theta/2$, $T=-3\theta^2/2$. One exact answer in cohomology coordinates is

$$
s(t)=ta+t^2\{X(a_2+a_4)+Th\}-t^3 X a_{23}
+t^4(18a_3+10a_5+14a_{19}).
$$

These coefficients are the **closed additions** in the specified splitting. The actual second cochain includes $-z$, $dz=a^2$. At higher orders add the negative primitive of the lower products at each step. Take zero free additions in degrees five and six. Each vanishing class admits such a primitive. We verified the obstruction in degree six, without materializing the final primitive.

## Derivation and signs

Use $dA+A^2=0$ with the ordered cup. Write the reduced residual as $-p+f_4+f_5+f_6+\cdots$, where $p$ is the [positive cubic table](branches/cubic0111.csv) obtained with $dz=a^2$. The quadratic class is identically zero. The [baseline](six.log) supplies $p(a)=f_4(a)=f_5(a)=0$ and $r=f_6(a)$. Let $J=Dp(a)$, $K$ be the 15 columns of the rational nullspace basis in [polar.log](polar.log), $b=Ky$ and $c,d_4$ the next two free coefficients. The symmetric J has rank 11, so $K^T$ tests its entire cokernel. All derivatives below are evaluated at a.

$$
\begin{aligned}
R_4&=-Jb,\\
R_5&=-Jc+Df_4[b]-Q,\qquad Q=\tfrac12 D^2p[b,b],\\
R_6&=r-Jd_4+Df_5[b]+Df_4[c]+\tfrac12D^2f_4[b,b]-D^2p[b,c]-p(b).
\end{aligned}
$$

A character-preserving splitting gives these Taylor formulas. Only the coefficients on exact sources are needed for the displayed solution. The solver checks the differential of each requested primitive. A linear extension to nonexact sources may be defined by subtracting a representative of each cohomology class. The proof below uses weight conservation and does not assign a primitive to a nonzero class.

[Exact reduction](reduce6.py) gives $K^TQ=0$ as a polynomial, although Q itself can be nonzero. With $F=Df_4 K$, the 15 rows of $K^TFy=0$ reduce to

$$
y_4+y_5=0,\qquad y_{13}-3y_{14}=0.
$$

The rank is two. For $P$ the pivot indices of J, let L be the inverse of $J_{PP}$ padded by zero, so $JLJ=J$. Then $c=L(Fy-Q)+Kz'$ solves order five. The notation y always means the original 15 coordinates here. The final line of polar.log uses the shorter nullspace basis of the order-five conditions, where original $y_{10}$ is coordinate 9.

## Eight polarizations

Restrict weights to the subgroup $G_0$ where the leading weights coincide. Use it to label terms even when the coefficients break this symmetry. The trace has weight E and h restricts to E. If the leading weight is u, a pair must sum to $-2u$. Neither $2u$ nor $3u$ occurs in invariant degree one. This eliminates the h projections of $Df_5[b]$ and $Df_4[c]$. The cubic table gives zero for $h^Tp(b)$ and $h^TD^2p[b,Kz']$, and for the forced Q term. The remaining forced linear correction is also zero. This last fact follows independently from $h^TD^2p[b,\cdot]=(5y_9/2+y_{13}/6-3y_{14})J_{7,:}$ and row 7 of F being zero.

The [quartic recursion](polar.py) differentiates $z$ and $w$ with $dz=a^2$, $dw=az+za$, then evaluates the coefficient in $aw+wa+z^2$. Each entry is the coefficient of a mixed monomial including both orders. No additional factor of two applies.

| Kernel pair | Raw quartic | Forced subtraction | Net |
|---|---:|---:|---:|
| 1,10 | 2 | 0 | 2 |
| 2,10 | 2 | 0 | 2 |
| 4,6 | 0 | 0 | 0 |
| 5,6 | 0 | 0 | 0 |
| 6,7 | 0 | 0 | 0 |
| 6,8 | 0 | 0 | 0 |
| 10,11 | 0 | 0 | 0 |
| 10,12 | 0 | 0 | 0 |

Hence $h^TR_6=18+2y_{10}(y_1+y_2)$. In particular the extra-symmetry restriction $b=0$ recovers the old failure. Vanishing of this row alone is insufficient.

## All rows and an exact lift

Keep kernel coordinates 1,2,11,12 and 10. On this slice Q vanishes. For the first four rows in this order, [direct mixed traces](quadratic6.log) give the quadratic vector $(1,1,0,0)^T(y_{10}^2+y_6(y_{14}-y_{13}/3))$. The second term vanishes under the fifth-order equations. The [linearized computation](linear6.py) inserts each direction, solves the fifth-order equation with $c=LFy$, and evaluates the next coefficient including this compensator. It gives the [rank-three matrix](linear6.log)

$$
M=\frac1{275}
\begin{pmatrix}
-549&-276&-148&111\\
-276&-549&148&-111\\
-148&148&-96&72\\
111&-111&72&-54
\end{pmatrix}.
$$

Set $y_1=y_2=X$, $y_{10}=T$, all others zero. Since $M(1,1,0,0)^T=-3(1,1,0,0)^T$, the two equations are $T^2=3X$ and $18+4XT=0$. Thus $2T^3=-27$. The displayed algebraic solution satisfies both. The other ten cokernel rows vanish on this slice by weight and the cubic restrictions.

There is also a direct check before projecting. The [two mixed raw columns](cross6.log) sum to $(-17/3,0,4,-4/3)$ on rows $(1,7,17,22)$. Multiplication by $XT=-9/2$ adds $(51/2,0,-18,6)$. The cubic cross term subtracts $(51/2,0,0,6)$. The rows 2 and 4 cancel by $T^2=3X$. With $c=-Xa_{23}$, [the complete reduction](reduce6.log) leaves $(28,-8,20,-28)$ and 22 zero entries. This equals $J(18a_3+10a_5+14a_{19})$. The same test reconstructs the full vector over the rationals modulo $\theta^3-2$.

## What the new coefficients change

The [charged calculation](mass2.py) restricts the second map to the kernel of the first and quotients by its image. For a surviving input p with $du=ap$, the second obstruction is the class of $(b-z)p-au$. [Exact ranks](mass2.log) in L,Q,Qc order rise from (1,2,2) at first order to **(3,2,2)** through order two. The old jet with zero second addition gave (2,2,2). This leaves (3,2,2) pairs at this truncation and conditional running (12,15,15) if the jet extends with those ranks and the assumed light spectrum. Seven is an upper bound on the remaining pairs for any extension of this jet. The balanced strict 0111 family with ten pairs remains the stronger existence result. No new observer probability is assigned.

## Review record and limits

- Agent B reproduced the old projected 18, identified the eight terms and requested an explicit summand-10 argument. [Both rank bounds](branches/axes.md) and the corrected C,L,R labels apply throughout this revised audit.
- An independent reviewer used subset recursion and a left-associated trace, sharing the resolution, product, primitive solver and cubic table. All eight h entries and the four other quadratic columns agreed. The corrected linear block and assembled lift still merit independent replication. The [protocol](protocol-review.md) discloses preliminary overlap. A development assertion incorrectly required every unprojected cubic quadratic to vanish. Only the cokernel projections vanish generally. A discarded linear run shadowed the matrix module name. Both issues were corrected before the final runs.
- The [physical review](reciprocal.md) tests the strict families separately. A geometric gradient along a compensated change and a gradient along the original family are different tests. Both geometries constrain a normal direction under the stated classical assumptions. With zero superpotential and vanishing F and D terms they tie in classical vacuum energy. A shape-only term with independent second derivative can undo the constraint. No dynamical choice of geometry follows.
- [Lean](Rescue.lean) checks the reduced arithmetic and [Hessian implication](Reciprocal.lean). [Z3](certificate.py) checks real alternatives on the displayed slice. Neither verifies the underlying geometric model. [Replay](review.sh) distinguishes recomputing cochains from checking their archived traces.
- Next compute the reciprocal shape equations on the **repaired** jet and the seventh-order obstruction allowing all earlier null directions. A nonzero projected residual on a chosen lift alone would leave those alternatives open. No time, distance or experimental particle spectrum has been derived.
