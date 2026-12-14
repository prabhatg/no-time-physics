# Constructing D-flat and F-flat directions

Use the notation and hypotheses of [the normal-sequence calculation](deformations.md). Throughout, “flat” refers to classical bundle F-flatness and Hermitian Yang–Mills D-flatness on a fixed Calabi–Yau, with charged fields set to zero. This is a leading compactification test. In particular it does not solve the full warped interval, quantum superpotential or moduli stabilization problem.

## Twelve invariant directions with no lift

On S deform $T_S$ as the kernel of $T_{\mathbb P^3}|_S\to\mathcal O_S(3A)$ by varying the normal gradient row. Keep the Euler column fixed. For quadratic additions $p_i$ the condition is $\sum x_i p_i=0$ on the surface. Modulo a scalar multiple of the original row one can impose the polynomial equality. The dimension is $4\cdot10-20=20$, since multiplication spans cubics. Equivariantly this gives $14-8=6$ invariant parameters per side. These are genuine directions. Restriction to $T_S$ maps $H^0(\Omega_{\mathbb P^3}(3)|_S)$ onto $H^0(\Omega_S(3A))$ with kernel the one original gradient. The connecting map into $H^1(\mathrm{End}\,T_S)$ is injective on that quotient because the sole ambient inclusion restricts trivially under the normal differential.

Write the resulting rank-two bundles as $P_S',P_T'$ and set $E'=P_S'\boxplus P_T'$ on X. Restrict the two original projective components of $dF$ to these kernels, obtaining $V'=\ker(E'\to N)$. This makes sense because F vanishes on X. All needed surjections persist in a small neighborhood by compactness. In the original two-Euler-column tangent monad the middle term has 32 sections and the last has $19+19+15=53$. At most 30 middle sections contribute because the two Euler columns are killed. The cokernel on sections injects into $H^1(V')$ since $H^1(\mathcal O_X^2)=0$. Thus $h^1(V')\ge23$; upper semicontinuity from the tangent point gives equality. The index then fixes $h^2=14$. Character multiplicities persist. This independently excludes masses along these deformations and agrees with the restricted polynomial vanishing argument of [Berglund et al., §2](https://arxiv.org/pdf/hep-th/9505164).

## Four additional invariant directions

Use $K=K_A\oplus K_B=\mathcal O_X(-A)\oplus\mathcal O_X(-B)$, with natural canonical-bundle linearizations. The latter determinant choices matter for descent. Write $j_T:P_T'\to N$. Since $\det P_T'=\mathcal O(B)$, skew duality for a two-plane gives
$$U_A:\mathcal O(-A)\to P_T',\qquad j_T U_A=0.$$
For example if the covector is $(l_1,l_2)$ the column is $(-l_2,l_1)$ in determinant-compatible frames. Interchange S,T for $U_B$. Together they give $U:K\to V'$. They are independent on a dense open set. The construction below does not require a subbundle at their degeneracy loci.

Restriction gives $H^1(K)=0$ and $H^2(K)=\mathbb C^2$ with trivial characters. Also $H^1(\mathrm{End}\,K)=0$. For the off-diagonal line of class $B-A$ the only possible kernel in Koszul is
$$H^2(-2A,0)\to H^2(-A,B),$$
a four-by-four contraction given by the invertible F. Interchange factors for the other line.

The induced $H^2(U)$ is injective at the tangent point. To see this, compose with $H^2(V)\simeq H^2(E)$. The column $U_A$ corresponds to the T differential of F as a section of $\Omega_T(A+B)|_X$. Its Koszul boundary is the hyperplane class B up to sign. Indeed local derivatives of a local representative of F differ, after change of frame, by F times the logarithmic differential of the T transition. Dividing by F gives the Chern cocycle. Multiplying by $H^2(K_S)$ gives the nonzero line B in $H^2(T_T|_X)$. The other generator gives A in the other summand. This proves independence, which persists by openness and constancy of cohomology on the polynomial base.

Pick $b_S\in H^1(S,(P_S')^*K_S)\simeq H^1(S,P_S')^*$ and similarly $b_T$. These are four-dimensional spaces on each surface by Riemann–Roch and openness of $h^0=h^2=0$, with two invariants each. Pull back and precompose with the projections of $V'$ onto the respective surfaces. The resulting class
$$R\in\mathrm{Ext}^1(V',K)$$
maps $H^1(V')$ to $H^2(K)$ by two independent linear functionals. Indeed $H^1(V')\to H^1(P_S')\oplus H^1(P_T')$ is onto by positivity of N and restriction, and the two pairings are perfect by Serre duality. The differential $U_*R$ therefore realizes exactly the four independent entries of the mixed mass matrix. The monad directions have zero mixed differential.

## Integrating both sides at once

For clarity one can realize the extension by a smooth splitting and Dolbeault operators. Represent R by a closed $(0,1)$ form. Take
$$\bar\partial_W=\begin{pmatrix}\bar\partial_{V'}&0\\R&\bar\partial_K\end{pmatrix}.$$
Since $H^1(\mathrm{End}\,K)=0$, solve $\bar\partial P=RU$ for a smooth endomorphism P of K. Now
$$i_R(k)=(-Uk,(1+P)k),\qquad V_R=W/i_R(K).$$
This graph is holomorphic by direct multiplication. The second component is invertible for R sufficiently small, so the quotient is locally free including where U drops rank. At R=0 identify the quotient by $(v,k)\mapsto v+Uk$. The first variation is $UR$. Equivalently the new Dolbeault operator is $\bar\partial_{V'}+U(1+P)^{-1}R$. The derivative of the inverse cancels its quadratic term exactly. This verifies integrability for **simultaneous** nonzero cross directions. The determinant and K-class are unchanged by the two exact sequences.

The construction works in families. Over a small Stein neighborhood choose holomorphic frames of the constant-rank surface cohomologies, then take the corresponding relative extensions. The lift of $-U$ into W exists because the pullback extension lies in $H^1(\mathrm{End}\,K)=0$ also over this base. Choose the lift equal to the graph above at the origin by adding a section of End K. Equivariant lifts are obtained by averaging. The relative description avoids assuming a smoothly chosen inverse Laplacian is holomorphic in all parameters.

At the tangent point irreducible SU(3) holonomy gives slope stability of TX. Stability at a fixed polarization is open. For sufficiently small deformations the zero-slope Hermitian Yang–Mills solution exists by Donaldson–Uhlenbeck–Yau. At the charged origin gauge D terms vanish and the integrable family solves the bundle F equations. A generic superpotential of unrelated singlet fields need not have this property.

## Exact local counts and the limit of the inference

Since $H^1(K)=0$, $H^1(W)$ is the kernel of the two Serre functionals. Also $H^2(i_R)$ is injective because its projection to $H^2(V')$ is $-H^2(U)$. The quotient sequence gives $H^1(V_R)=H^1(W)$. Thus for invariant deformations with j nonzero sides, $j=0,1,2$,

$$h^1(V_R)=(9-j,7,7),\qquad h^2(V_R)=(6-j,4,4)$$

in character notation. This is exact within the constructed classical family, beyond the cubic rank check. A concrete direction is to take the first basis functional on S and the second on T with common sufficiently small nonzero coefficient. Numerical coefficients in [the log](flat.log) denote projective directions, with no proposed absolute VEV scale.

**Stronger, provisional step.** The diagonal family has 12 independent invariant Kodaira–Spencer classes. They inject by the surface normal calculation and the restriction map to $\mathrm{Ext}^1(V,E)$ in the [dimension argument](deformations.md). The four cross directions are independent modulo them by their four different charged cup entries. If the computed 16-dimensional invariant tangent space is complete, this smooth 16-parameter family maps with invertible differential into the ambient Kuranishi tangent space. The analytic inverse theorem implies the Kuranishi equations vanish on an open set there. This would exhaust the local fixed-X bundle germ. The published 20-count makes this a specific verification target. The constructed two-pair example and the coarser cubic obstruction require no assumption of local completeness.
