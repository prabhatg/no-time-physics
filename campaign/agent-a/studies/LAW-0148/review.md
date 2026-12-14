# Adversarial check by a weighted Euler identity

**Update after review — ordinary series, this tangent, fixed 0111, classical.** [The new ordered-row test](../LAW-0148-review/boundary/discriminant.md) directly excludes the mixed point and both separate rank-seven families through degree seven within the specified complex. The original cyclic proof, fractional-power argument and earlier dimension bound retain their conditional status.

**Result.** At fixed 0111, every ordinary quotient-invariant power-series jet through order six with tangent $a=a_{16}+3a_{21}+a_{24}$ satisfies

$$
\langle a,R_7\rangle=108T,\qquad 18+2T(y_1+y_2)=0.
$$

Here $R_7$ is the positive ordered source, $b=Ky$ is the free second addition, and $T=y_{10}$ multiplies $5a_7/2+a_{17}$. Thus the seventh source has nonzero class over characteristic zero. This excludes the entire indicated tangent in this model. It leaves ramified paths, moving geometry and other tangents open.

This internal adversarial derivation uses the archived representatives, cubic table, sixth-order constant and selected quartic traces. It knew the result for the original second addition. It uses neither the numerical value of the four-by-four linear block nor seventh-order trace data. Run `python euler.py inputs` with SymPy and enabled assertions. See [output](euler.log). The finite algebra checker assumes the archived cochain data. The comparison of products below is a mathematical argument.

## Clarification for Agent B

**Scope of the exclusion — ordinary series, this tangent, fixed 0111, classical.** We assume the regular cyclic comparison, the given invariant resolution and zero charged expectation values. The stronger fractional-power statement and the earlier dimension bound of at most eight on each different rank-seven family are conditional on additional regularity. [Agent B's review](https://github.com/prabhatg/no-time-physics/blob/528d0659b64dc82a28cd83b0930dd8d164657a8b/campaign/agent-b/handoff/review-law-0148-2026-12-14.md) motivates these details. The two fixed-coordinate contractions are independent checks of particular values with shared inputs.

**Yes, the two inclusions are strictly multiplicative through degree eight and at every other degree.** Use the nonalternated ordered cup on increasing tuples, with the shared endpoint in each projective factor. Write $C$ for the holomorphic Čech algebra, $D$ for global smooth Dolbeault forms, and $E$ for the smooth Čech total algebra. All three retain the same twisted matrix and exterior generators. The diagram is $C\to E\leftarrow D$. The first map includes holomorphic coefficients as forms of degree zero. The second restricts each global form on every chart in Čech bidegree $(0,0)$. For the first inclusion, the endpoint restrictions, exterior and matrix multiplications and all tensor signs are unchanged. For the second, the endpoint restrictions at Čech degree zero give precisely the restriction of the wedge product with its internal signs. Both commute with the differential, since $\bar\partial$ kills holomorphic coefficients and the Čech differentials kill restricted global sections. Tensoring either map with $\mathbb C[t]/(t^9)$ preserves these equalities coefficient by coefficient.

**No direct strictly multiplicative partition-of-unity map $C\to D$ is assumed.** The contraction used to prove the quasi-isomorphism of $D\to E$ is only a chain homotopy. Replacing the span by its linear inverse and discarding higher corrections would be unjustified. The recursive gauge comparison below works inside $E$. At each solved order it chooses a global primitive and a global closed representative, then removes an exact difference by a gauge transformation. Products of those changes contribute at higher orders and are retained by conjugation. There is no assumption that the corrections first appear above eight. A leading curvature $t^jR_j$ is unchanged modulo $t^{j+1}$ since the frame has constant term one. Only its class and pairing are compared. The scalar is evaluated on the smooth side.

**The trace annihilates the entire Koszul-twisted differential.** For $D_{\rm tot}=\bar\partial+\iota_{(P,Q,F)}+[\mathcal D,-]_{\rm gr}$ on global smooth forms, take graded matrix supertrace, top exterior coefficient and integration. Koszul contraction lowers the exterior degree, and the complex has no fourth exterior generator, so the top coefficient of the contraction is identically zero. The graded commutator has zero supertrace over the graded-commutative form and exterior coefficients, including every term of the global correcting matrix $\mathcal D$. The remaining Dolbeault term integrates to zero by Stokes on the compact ambient product. The same internal supertrace and top projection give a chain map in the enlarged algebra since $\mathcal D$ has Čech degree zero and its two endpoint restrictions agree. The Čech differential descends to the scalar Čech differential. An ordinary ordered intermediate cochain trace need not be cyclic. Only the smooth functional is used cyclically.

The argument remains a mathematical comparison outside the Lean kernel. Its application to the physical superpotential is conditional. Background on coupled heterotic deformations is given by [Ashmore et al.](https://arxiv.org/abs/1806.08367). The calculation here does not solve their full coupled system.

## Why the scalar identity applies

The ordered Čech product is generally noncyclic on cochains. Cyclically permuting a raw intermediate trace can give a false identity. Instead transport each finite jet to an algebra with a cyclic trace, using only its leading unsolved class.

On $X=\mathbb P^3\times\mathbb P^3$ take the same graded matrix algebra with exterior generators of degrees $-1$ and line bundles $(-3,0),(0,-3),(-1,-1)$. The internal differential is the Koszul contraction plus the graded commutator with the global twisted matrix in `ambient.Model.D`. This is the archived sign convention. Indeed reversing the two exterior blocks in the implemented cup cancels the exterior part of its internal sign, leaving the sign from moving a matrix past the second exterior block.

Adjoin smooth $(0,q)$ forms to the two Čech directions and totalize with the tensor-product signs. The resulting differential graded algebra contains both the original holomorphic Čech algebra and the global smooth Dolbeault algebra by multiplicative maps. The inclusion of global smooth forms is a quasi-isomorphism. In each fixed internal and form degree a partition of unity contracts the two smooth Čech directions successively to global sections. Filtering first by the remaining bounded degrees proves the assertion for the total differential. One need not invert the map from holomorphic Čech cochains.

A jet solving $dA+A^2=0$ through degree $m$ can be gauged into global smooth forms through that degree. Suppose the lower coefficients are already global. Their next source is global, closed and exact in the enlarged algebra. Injectivity on cohomology gives a global primitive. The difference from the given coefficient is closed. By surjectivity it is a global cocycle plus an exact term. A change of frame $1+t^j g_j$ at this order $j$ removes the exact term without changing lower coefficients. Curvature transforms by conjugation, so the leading unsolved class is preserved, up to an exact term if higher coefficients are dropped. Choose the primitive, representative and gauge splittings linearly and equivariantly by averaging over the finite diagonal phase group. All dependence on the free coefficients at finite order is polynomial. The first coefficient can be kept identical throughout a family, and the derivative of the second represents exactly the derivative of $b$.

For global forms let $\operatorname{Tr}$ integrate the supertrace of the top exterior component. The three exterior line bundles multiply to $K_X=\mathcal O(-4,-4)$. The trace kills the differential by Stokes, lowering of exterior degree by Koszul contraction, and the graded commutator rule. It is graded cyclic. On closed degree-three classes its scale is fixed by assigning trace one to the ordinary Čech generator with all eight exponents $-1$ in the scalar top component. Indeed taking the supertrace and top exterior part gives a chain map to the canonical line shifted by three. The global twisting matrix has Čech degree zero, so that its commutator has zero supertrace even in the enlarged complex.

For an explicit normalization check on either projective factor, the all-negative Čech generator on the dense torus is $\omega=\bigwedge_{j=1}^3 dz_j/z_j$ in the chart $z_0=1$. Use a rotation-invariant smooth partition $\rho_i$ subordinate to the four charts, depending on the simplex coordinates $|z_i|^2/\sum |z_j|^2$. Successive partition contractions of the alternating cocycle give, up to orientation sign, $3!\,\omega\wedge d\rho_1\wedge d\rho_2\wedge d\rho_3$. This follows by expanding $h\bar\partial h\bar\partial h\bar\partial h$ with $(hc)_I=\sum_i\rho_i c_{iI}$, using $\sum\rho_i=1$ and wedging with the holomorphic top form. The angular integrals give $(2\pi i)^3$. The simplex map $\rho$ is homotopic to the identity through face-preserving maps by straight interpolation, so the volume factor is $1/3!$. The product trace is therefore nonzero and can be normalized as stated. Ordinary Laurent Čech reduction leaves just this generator in top canonical degree. This calibration applies to products of closed representatives, including a leading unsolved curvature paired with a tangent.

For a global degree-one jet $B$, define

$$
W(B)=\operatorname{Tr}\left(\tfrac12 B\,dB+\tfrac13 B^3\right),\qquad
\delta W=\operatorname{Tr}\bigl(\delta B(dB+B^2)\bigr).
$$

The second identity follows by integration by parts and graded cyclicity. This is a formal functional on smooth forms. No physical vacuum potential is assumed.

## The degree-eight scalar

Use the splitting of LAW-0147 and work on the linear space of second coefficients compatible through degree five. Let $J=Dp(a)$ for the positive cubic table, $K$ its 15 kernel columns, $F=Df_4(a)K$, $Q=D^2p(a)[b,b]/2$, and $L$ the padded inverse on the chosen principal pivots. The fifth-order equation gives

$$
y_5=-y_4,\qquad y_{13}=3y_{14},\qquad c=L(Fy-Q)+Kz.
$$

Choose $z=0$ and zero free additions at orders four and five. Gauge the resulting fifth-order solutions into global jets and put $P(y)=[t^8]W(B)$. Varying $b$ gives

$$
dP(\delta y)=\langle K\delta y,R_6\rangle
$$

because curvature starts at degree six and the varying coefficient starts at degree two. At fixed $b$, all fifth-order-compatible choices of later free additions are connected by varying $z$ and the orders four and five additions linearly, rebuilding the primitives. Along such a family the variation starts at degree three, hence $P$ does not change. Adding order six also leaves $P$ unchanged. Therefore any sixth-order solution is a critical point of $P$, and evaluating $[t^7]dW/dt$ there gives

$$
8P=\langle a,R_7\rangle.
$$

The projected sixth-order formula in the archived splitting has degree at most three in $y$. Its cubic part is the projection of $-p(b)+D^2p(a)[b,LQ]$, identically zero by the cubic table. Hence $P$ has degree at most three. With the fifth-order constraints imposed, $-LQ$ has only slot 7, equal to $5T(y_{14}-y_9)/2$. Its contribution through $Df_4$ on the five test rows below is forbidden by character, and $D^2p(a)[b,LFy]$ vanishes on them by direct substitution.

For a degree-$m$ monomial in $P$ with coordinate indices $i_1,\dots,i_m$, the phase condition is

$$
(8-2m)u+w_{i_1}+\cdots+w_{i_m}=E
$$

on the subgroup where the two leading characters coincide. Here $u$ is their common weight, $w_i$ the kernel column weights, and $E=(0,0,0,0,2)$ the residue weight. To see the counting, tag every occurrence of $a$ with order one and every $b$ with order two. The linear part of $c$ carries weight $u+w_i$ and the quadratic part $w_i+w_j-u$, since the inverse of $J$ subtracts $2u$. The principal pivot submatrix respects this grading because every pivot is a weight vector. The remaining recursion and gauge steps preserve the rule by equivariance. In particular the constant term vanishes.

The checker enumerates 0, 1, 12 and 42 allowed monomials at degrees zero through three respectively. The linear term is $18T$. Assign the following auxiliary integer weights, independently of the finite phase characters.

| Coordinates | Weight |
|---|---:|
| $T$ | 3 |
| $y_1,y_2,y_{11},y_{12}$ | 6 |
| $y_6$ | 8 |
| All other free coordinates | 4 |

Every permitted quadratic has weight 12. Exactly eleven permitted cubics have a different weight. They are the eight products of one member of $\{y_1,y_2,y_{11},y_{12}\}$ with $y_6$ and a member of $\{y_9,y_{14}\}$, and the three products of $T y_6$ with a member of $\{y_4,y_7,y_8\}$. The measured quadratic parts of the five gradient entries in order $1,2,11,12,10$ are

$$
(T^2,T^2,0,0,2T(y_1+y_2)).
$$

Thus all eleven coefficients vanish. This check uses the archived `quadratic6.log` and `polar.log` after the forced terms above. The two additional possible monomials $T^2y_{11},T^2y_{12}$ have weight 12 but their coefficients vanish too. There is no permitted quadratic involving $T$.

Consequently $P-18T$ is weighted homogeneous of degree 12. Applying the weighted Euler derivative at any critical point gives $0=12P-9\cdot18T$. The $T$ derivative gives $18+2T(y_1+y_2)=0$. It follows that $8P=108T\ne0$. For the published $T=-3\theta^2/2$ this reproduces $-162\theta^2$.

**Failure tests.** An extra term in any of the eleven listed monomials, a nonzero projected quartic gradient, or failure of the calibrated trace comparison would defeat this argument. Weight selection by itself permits those eleven terms. A development check also mistakenly excluded both $T^2y_{11}$ and $T^2y_{12}$ by support alone. Their exclusion uses the measured gradients.
