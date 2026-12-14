# Two all-order deformations with nonzero cochain squares

The `1110` example lifts two pairs in the same colored sector. The other colored sector stays unchanged. This doubles the colored lift of either previously tested strict family on that geometry. On `0111` the new example ties the previous total colored lift.

| Geometry and tangent | Ranks L,Q,Qc | Pairs left | Conditional b C,L,R |
|---|---|---|---|
| 1110, a22 | 1,0,2 | 5,4,2 | 18,27,21 |
| 1110, image under x and y interchange | 1,2,0 | 5,2,4 | 18,21,27 |
| 0111, a24 | 1,1,1 | 5,3,3 | 18,24,24 |

These are generic ranks over the formal parameter field on the specified germs. Interchange of the projective factors preserves the equations and inverts the quotient generator, exchanging the colored sectors. Use handoff characters (0,2,1) for (L,Q,Qc) and the unbroken supersymmetric spectrum with b = 3(q+r,l+q,l+r) for remaining pairs (l,q,r). Each sector has three net families. These calculations do not bound every branch.

**Convention correction after review.** With factors ordered C, L, R, the gauge Wilson line $(\omega I,I,I)$ acts on $Q=(3,\bar 3,1)$ with exponent 1. Its geometric character must therefore be **2**. The geometric character for $Q^c=(\bar 3,1,3)$ is 1, and for $L=(1,3,\bar 3)$ it is 0. This is the [LAW-0145 convention](https://github.com/prabhatg/no-time-physics/blob/1c3ed9099a854937a4b349623730ca4f30463caa/campaign/agent-a/studies/LAW-0145/spectrum.md). The first audit used $3(q+r,l+r,l+q)$, which lists C, R, L for these representations. The table now uses C, L, R. Pair counts, the color coefficient and balanced rows are unchanged.

## Why all orders exist

Run [axes.py](axes.py) with LAW-0146 on PYTHONPATH. See [the log](axes.log). The zero-based labels use that implementation. At the absent diagonal index m the rotation of x_m by a cube root of unity independently preserves every equation. Adjoin it to the four opposite x and y phase rotations. The fifth weight of (i,j,k,x) is x[m] + G[i][3][m] − G[j][3][m] modulo three, where x denotes the monomial exponents. The Euler and Jacobian arrows respect this grading because the missing bilinear coefficient is zero. The ordered cup adds weights. Chart contraction and projection preserve them.

For the chosen weight w take the subgroup K on which w is trivial. It contains the quotient action. Fixed cochains have weights 0, w or 2w. The full fixed cohomology has H¹ represented by indices 19,22 or 21,24 respectively, and H² zero.

For control of the mass map also restrict the endomorphisms to source i ≠ 10, target j ≠ 0 and Koszul mask k without bit 1. This is a subalgebra. No internal arrow starts at 10 or ends at 0. The only arrow adding bit 1 goes from 0 to 10, so it cannot compose on either side. Koszul contraction can only remove bits. The Čech maps and homotopy preserve this restriction, so the same transfer computes the restricted complex. Both fixed H¹ representatives lie inside.

In both cases the restricted fixed transferred dimensions are (20,74,57,5), with outgoing ranks (20,52,5,0). Thus the second cohomology has dimension 57 − 52 − 5 = 0. The first cohomology maps isomorphically to the full fixed first cohomology. For a22 and a24 the raw squares have 1032 and 1344 terms respectively. The script verifies dz = a² before transfer. Begin with t a − t² z. At every subsequent order the residual is a closed restricted fixed degree-two element by associativity and the lower equations. Vanishing H² supplies a primitive at that order. This proves formal existence independently of any finite truncation.

## Why the rank cannot grow on these germs

Every charged input represented by an x-cubic in summand 10 remains exactly closed, since all corrections annihilate that summand. Choose a K-equivariant transfer onto the original cohomology retaining these closed representatives. Such splittings exist by averaging. The effective differential on these columns vanishes identically. On every other column its output must have the same K-character, so the weight difference must lie in {0,w,2w}. The script exhausts these possibilities and computes the actual cup on each remaining input. In each example exactly three slots survive, with distinct rows and columns. Their linear coefficients are all ±1. Thus the lower and upper rank bounds agree to all orders.

For an analytic interpretation one can use the ordinary equivariant Kuranishi description of the simple bundle at fixed X, assuming its standard comparison with the resolved Čech deformation problem. An invariant Hermitian metric makes the Kuranishi construction equivariant. The obstruction map on the fixed tangent plane takes values in the zero fixed H², giving analytic curves with these tangents. Any such curve has formal representatives in the restricted algebra. Inductively extend a restricted representative by one order using vanishing restricted H². The difference from the given extension is closed at this order. Match its class by surjectivity on fixed H¹ and absorb an exact difference by an invariant gauge transformation. Formal jet comparison then gives the same generic analytic ranks. This does not require the selected recursive primitives to converge. No finite radius, particular nonzero sample, or complete physical vacuum is certified.

### Removing the protected columns changes the bound

On 1110, weight matching alone permits ranks **(2,2,2)**. Here are all six additional slots in (geometric character, row, column) order.

| Sector | Slots allowed by weight but identically zero |
|---|---|
| L | (0,7,1), (0,7,6) |
| Q | (2,3,12), (2,5,4) |
| Qc | (1,4,13), (1,6,5) |

Each of these input representatives $p$ has target 10 and $dp=0$. In the restricted recursion every coefficient $A_n$ has source different from 10. Composition therefore gives $A_n p=0$ **as a cochain**. The same constant representative solves the deformed equation to every order. In particular the first insertion in any higher transferred term already vanishes. Removing these slots leaves (0,2,22), (1,4,17) and (1,6,21), with leading coefficients 1, −1 and −1. This is the step that gives (1,0,2). The [log](axes.log) includes the unrestricted maximum matchings and removed slots on both geometries.
