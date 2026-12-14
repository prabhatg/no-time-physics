# A sixth-order shape obstruction at fixed 0111

The repaired tangent is $a=a_{16}+3a_{21}+a_{24}$. For this tangent at fixed shape, the bundle equations through order six force the following reciprocal result under the mixed Hessian comparison.
$$
[t^6] F_{X_1}=-C z_9^2/3\ne0,\qquad 2z_9^3=-27.
$$
Here $X_1$ adds $x_1x_2x_3$ to the first cubic. The coordinate $z_9$ multiplies $5a_7/2+a_{17}$ in the closed degree-two addition. The nonzero factor $C$ contains the common pairing normalization. This is a necessary-test failure in a classical singlet model. It concerns ordinary power series with this normalized tangent and the geometry held at 0111. It does not exclude moving the shape, fractional powers, other tangents or additional superpotential terms.

## One jet, all nine tests

Use the LAW-0147 repaired jet and its exact cochain splitting. Write $q^3=2$. In degrees one through five the free additions are
$$
a,\quad \tfrac32 q(a_2+a_4)-\tfrac32q^2(\tfrac52a_7+a_{17}),
\quad-\tfrac32q a_{23},\quad18a_3+10a_5+14a_{19},\quad0 .
$$
At each order add the negative primitive of the lower ordered products. The code checks $dA+A^2=O(t^6)$ by full cochain equality. It uses integers in $\mathbb Z[q]/(q^3-2)$ after $t\mapsto12t$. A derivative coefficient of degree $n$ in the log is scaled by $12^{n+1}$.

For a shape differential $U$, including both the Koszul and gradient variations, form the ordered products $P=A'(UA)$ and $P=(UA)A'$. Put $D_A=d+[A,-]$. Both products are closed modulo $t^6$ since $D_A A'=O(t^5)$, $UA=O(t)$ and $D_A(UA)=O(t^6)$. At each degree remove the earlier twisted boundaries before applying the ordinary residue.
$$
R_n=P_n-\sum_{i=1}^{n-1}(A_iT_{n-i}-T_{n-i}A_i),\qquad dT_n=R_n
$$
when exact. For the nonzero terminal class the solver removes its indicated multiple of the independently generated degree-three representative of residue $-1$ and verifies the resulting boundary. Every solve is checked by applying the full differential in the retained weight spaces. No cyclic trace on ordinary ordered cochains is assumed.

| Shape | Derivative power $n$ allowed through 5 | Bare ordered residues | Corrected, either order |
|---|---:|---:|---:|
| $b_{01}$ | 2 | $-14,-4$ | 0 |
| $b_{10}$ | 2 | $0,0$ | 0 |
| $X_0,Y_1,b_{00}$ | 3 | $0,0$ | 0 |
| $Y_0$ | 4 | $0,0$ | 0 |
| $b_{22}$ | 4 | $9q^2,6q^2$ | 0 |
| $b_{33}$ | 4 | $-9q^2,-6q^2$ | 0 |
| $X_1$ | 5 | $-19q/2,-23q/2$ | $-9q$ |
| $b_{01}$ | 5 | $-330,42$ | 0 |
| $b_{10}$ | 5 | $4,-82$ | 0 |

The unique invariant $H^3$ has five-component weight $E=(0,0,0,0,2)$. The upper bound on support propagates sums of the weights in $A_i$ and $A_{n+1-i}$, plus the operator weight, and all subsequent bracket shifts. The calculation works backwards from $E$ to retain every contributing precursor. Differentials and the splitting preserve these weights. Other closed weights are exact. As controls, $a_{16}+a_{23}$ paired with its $b_{00}$ variation gives $-4$ in both orders. Dropping just $-3q a_{23}/2$ from the third closed addition gives $-12q$ in the $b_{00}$ derivative at order three.

### Why a primitive change cannot cancel the hit

The same support recursion starting from each of the 26 independent invariant $H^2$ classes verifies that each admits a $D_A$-closed lift through order five. All possible obstructions in the sole $H^3$ weight are checked by exact boundary solves. In particular, the test includes a change of the constant primitive. If a degree-two series has boundary starting at degree five, subtract a lifted class and a twisted exact term to kill its lowest coefficient, then repeat. These subtractions preserve its boundary modulo $t^6$. What remains can only contribute an ordinary exact term at degree five. Thus the nonzero terminal class survives all regular choices of primitives.

Assume a reference family with zero shape gradient, regular coordinates and a mixed Hessian identified with the twisted Serre pairing along the tested bundle jets, as in the LAW-0147 reciprocal calculation. Integrating the first surviving derivative gives $-3Cq/2$ at shape order six. Every shape vanishes through order five. The common pairing normalization can be a regular unit, since only its constant value enters this first nonzero coefficient.

## Extending the result to all fixed-geometry sixth-order lifts

Write $b=Dz$ for the 13 allowed second additions after the fourth- and fifth-order bundle equations. Use the same $D$ and zero-based coordinates as in the degree-six reduction. Let $c,d_4$ denote the next closed additions. To compare jets along a parameter $s$, reduce the *second* factor for $U=U_{X_1}$ separately.
$$
B=UA-D_AV,\qquad V=tV_1+t^2V_2+t^3V_3 .
$$
Solve through order three with the canonical primitives and add $-a_{23}/6$ to $V_1$. This correction is a change in the shape compensator. It leaves the bundle jet untouched. The constant calculation and the thirteen linear polarizations in sense.cpp give $B=O(t^4)$ for every $b$. Variation in $c$ contributes $Uc$ at third order, also exact by the 26 single-input checks.

Here $[B_4]$ is affine in $b$ and independent of $c,d_4$. To see that the sampled columns suffice, let $h$ denote the linear primitive solver on exact sources. A free $d_4$ contributes just $Ud_4$. The quadratic-in-$b$ piece of $[B_4]$ is
$$
[-U h(b^2)-b\,h(Ub)-h(Ub)b].
$$
The $c$ term is its cross polarization with $a$. Indeed the only $c$ in $A_4$ is $-h(ac+ca)$, and the $c$ piece of $V_3$ is $h(Uc)$. The extra closed addition to $V_1$ contributes no terms quadratic in $b$ or linear in $c$ except in $-cV_1-V_1c$. That last extra anticommutator is exact by the vanishing quadratic obstruction on invariant degree-one classes. All 351 quadratic $X_1$ entries vanish in the mixed tensor (type 1, operator 1 of mixed.dat). This uses the matching cochain splitting and sign convention.

The constant paired column vanishes. In the original 26 Serre rows the only nonzero linear columns are

| $z$ index | Paired rows | Values |
|---:|---|---|
| 5 | 3, 5 | $1/6,1/6$ |
| 9 | 17 | $-2/3$ |
| 12 | 13, 15, 23, 25 | $-20/3,1,1/3,4$ |

The ninth direction in sense.cpp is doubled to clear its denominator. Both orders of the ordinary Serre pairing agree. Projection gives $D^T[B_4]=-(2/3) z_9 e_9$. Consequently, for a polynomial path of sixth-order solutions with tangent held fixed,
$$
\partial_s F_{X_1}= -\tfrac23 C z_9 (\partial_s z_9)t^6 + O(t^7).
$$
Indeed $\partial_s A=t^2 D\,\partial_s z+O(t^3)$, and replacing $UA$ by $B$ changes the product by a twisted boundary through order six. There is no earlier product in this representative. Here the mixed Hessian assumption must hold for the variation in $s$ too.

### Paths and the three algebraic roots

The fixed-geometry degree-six reduced equations give
$$
z_1=z_2=z_9^2/3,\qquad 2z_9^3=-27,\qquad 4z_{10}=3z_{11}.
$$
For each root the remaining second-addition coordinates form an affine space. To verify that paths lift, write $c=c_0(b)+K\lambda$ using the order-five particular solution and the kernel of $J$. Project the order-six residual by $K^T$. Its linear map on $\lambda$ is the constant rank-two matrix $K^T F$ from LAW-0147, since $K^T D^2p(a)[b,K]=0$ by polarization. The 13 reduced equations are exactly the left-kernel conditions for this map. Thus a constant right inverse on its image gives a polynomial particular solution for $\lambda$. Then a fixed inverse on the image of $J$ gives $d_4$. All remaining free coordinates, including the order-five and order-six additions, can be interpolated independently. The triangular primitive recursion preserves polynomial dependence. This constructs a path between any two normalized lifts over the same root.

Along that path $z_9$ is constant. The shape coefficient therefore agrees with the explicit jet for this root. The computation is over the cubic number field, so all three embeddings give the same formula, $-Cz_9^2/3$. The new exclusion is conditional on the pairing interpretation. It is separate from the fixed-geometry bundle-only failure at seventh order.

## Replay

Run `sh shapes.sh` in the study directory with the absolute LAW-0147 audit path on PYTHONPATH, generated basis.txt and mixed.dat present, and assertions enabled. The driver rebuilds the top pivots and cohomology representatives, compares all logs, and checks the projected matrix. The C++ programs share the LAW-0148 kernel. Their two orderings and controls test signs and boundary choices within this model. They do not independently derive the model or its physical interpretation.

