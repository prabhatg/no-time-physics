## Which shape changes survive the reciprocal F equation?

A bundle can compensate for motion of the missing diagonal, yet the compensator itself can violate a shape equation. We tested the two equations on the **same** infinitesimal change around a nonzero triangular solution. This is an exploratory calculation in the classical singlet model. It assumes a holomorphic superpotential in regular coordinates with the tangent bundle at $u=0$ for every shape $z$, $W(0,z)=0$, zero charged fields and no extra superpotential. We assume the linearized bundle equations agree with $W_u=0$ in these coordinates and that the mixed derivatives use the Serre pairing of [the cubic calculation](physics/physical.md). The reference family is F-flat. The tested strict rays retain the base shape gradient under the cyclic pairing assumption because $a$ and every $U a$ go from the x block to its complement and their products vanish. The result is conditional on these assumptions and on $C\ne 0$.

Let $e$ denote the unit variation of the missing diagonal, $U$ its differential variation and $T(v)=a v+v a$. With $u(t)=t a+O(t^2)$ on the strict cochain ray $t a$, solve

$$
(d+tT)v=-tU a,\qquad v=p/t-v_0-tp_1+t^2p_2-\cdots.
$$

The [replay](reciprocal.py) checks $dp=0$, $dv_0=Tp$, $dp_1=Ua-Tv_0$, $dp_{i+1}=Tp_i$ and the final tail relation on the original complex. An analytic change of variables with identity linear part preserves the pole class. The last column uses $g=K_\perp a$ in the conventions of the mixed cubic.

| Geometry | Unit-entry support | Pole $p$ | $g^T p$ |
|---|---|---|---|
| 0111 | 16 | $-a_{23}$ | 2 |
| 0111 | 12,13,16,17 | $6a_1-7a_9/2-a_{23}$ | 2 |
| 1110 | 12,13,15,16 | $-(12a_{20}+2a_{22})/13$ | 24/13 |

For $v_j=p/t-v_0+\sum_{i=1}^j(-t)^ip_i$ the residual is $t(-t)^j y_j$, with $y_j=Tp_j$. For 0111 the tails vanish at orders one and two respectively. At 1110 the tail remains nonzero through order five. At order six the code verifies $y_6=y_3$ term by term, with 3,177 entries each. Hence $(v_6+t^3v_3)/(1+t^3)$ exactly compensates near the punctured origin.

The balanced second row leaves ten extra pairs. Its first primitive $p_1$ has 121,315 terms. Stopping there leaves a 3,188-term residual, which the 2,444-term $p_2$ cancels. The coefficient $g^T p$ measures a holomorphic response in the stated basis. Different coordinate and residue normalizations preclude ranking physical masses by this number.

Write $H=W''$ with bundle variables first. Since $W_{zu}=Ct e g^T+O(t^2)$ and $W_{zz}=O(t)$, the **exact** bundle compensation implies

$$
H\binom{v}{e}=\binom{0}{C(g^Tp)e+O(t)}.
$$

Thus every joint null vector $(\delta u,\nu)$ satisfies $(C(g^Tp)e^T+O(t))\nu=0$ by Hessian symmetry. The coefficient remains nonzero for sufficiently small nonzero $t$. Even a singular bundle shift cannot restore the pure missing-diagonal velocity. One shape combination approaching that direction is constrained. Other shape velocities can mix with it. This refines the bundle-only test and leaves the constancy of the shape gradient *along* each strict ray intact.

Both geometries show this effect, so it does not select one of them or set the amplitude. Independent flux terms can change $W_{zz}$ and the conclusion. No finite continuation, isolated vacuum, canonical mass, clock rate or absolute scale follows from this local result.
