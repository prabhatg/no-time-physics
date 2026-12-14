# From bulk integers to a chiral index

## Framework and hypotheses

Start with the Hořava–Witten interval and a large smooth Calabi–Yau threefold Y. Each end has an $E_8$ gauge sector. For an internal integral basis, write $C(D,E,F)=\int_Y DEF$, $N(X)=C(X,X,X)/6$, $c(D)=\int_Y c_2(TY)D$. In the parent 5D normalization of [Castro et al., Eqs. 78–79](https://arxiv.org/pdf/0801.1863), the ordinary and mixed topological vertices have magnitudes $C_{IJK}/24$ and $c_I/384$ multiplying component $\epsilon A^I F^J F^K$ and $\epsilon A^I RR$ inside the Einstein normalization in their units. The curvature coefficient along $h=X/N(X)^{1/3}$ is proportional to $c(h)/192$. These are topological inputs shared by the bulk reduction. No new matching of all 11D boundary terms or full warped wave equation is assumed.

The Bianchi identity with boundary sources and bulk five-branes requires

$$c_2(V_1)+c_2(V_2)+[W]=c_2(TY),\qquad
B_i=c_2(V_i)-\tfrac12 c_2(TY),\qquad B_1+B_2+[W]=0.$$

Use the index-one $SU(3)$ embedding and conventional integral Chern classes, with [cohomological constraint and five-brane thresholds](https://arxiv.org/pdf/hep-th/9808101) and [bundle and generation conditions](https://arxiv.org/pdf/hep-th/9901009). In the standard embedding $V_1=TY$, $V_2$ trivial, $[W]=0$. Thus $B_1=c_2(TY)/2=-B_2$. Global cancellation leaves opposite local sources. Internal flux, gauging and warping follow. The interval projection makes $A^I_\mu$ and $g_{\mu 11}$ odd, and $A^I_{11}$ even by [Lukas et al., §§2–3](https://arxiv.org/pdf/hep-th/9806051). The 0143 unwarped circle conversion experiment cannot be imported. Its bulk topological data are the bridge here.

Fix $\mathbf{248}=(\mathbf8,\mathbf1)+(\mathbf1,\mathbf{78})+(\mathbf3,\mathbf{27})+(\overline{\mathbf3},\overline{\mathbf{27}})$ under $SU(3)\times E_6$. No Wilson-line breaking. Count $H^1(V_1)$ as 27. For $V_1=TY$, contraction with the holomorphic volume form identifies this space with $H^{2,1}$, while $H^1(T^*Y)=H^{1,1}$ counts conjugates. For zero first Chern class and no degree-zero or degree-three cohomology the index theorem gives $n=h^1(V_1)-h^1(V_1^*)=-\int c_3(V_1)/2$. Thus here $n=-\chi_{\rm top}(Y)/2$. The classical intersection Yukawa tensor describes the **conjugate** sector in this convention. Reversing labels reverses both assignments. [The independent complex-structure sector is computed for Tian–Yau in §4.3 of this study](https://arxiv.org/pdf/2401.15078). Neither an index nor an intersection computes its physical masses.

## A family identity

Let S and T be del Pezzo surfaces with anticanonical classes A,B and degrees $d_1=A^2,d_2=B^2$. Take a smooth anticanonical divisor $X_3$ of class A+B in $S\times T$ and a free factor-preserving quotient of order m preserving the holomorphic form. Use descending A,B and pull other classes back for the calculation. For a rational surface $\int c_2=12-d$ by Noether. Adjunction gives

$$c_2(X_3)=c_2(S)+AB+c_2(T),\qquad c_3(X_3)=-A^2B-AB^2.$$

Multiply by A+B and divide by m to integrate on Y. In the standard embedding,

$$n=C(A,A,B)=C(A,B,B)=\frac{d_1d_2}{m},\quad
c(A)=\frac{12d_1}{m},\quad c(B)=\frac{12d_2}{m},\quad
\boxed{144n=m\,c(A)c(B)}.$$

For a general descended $D=D_1+D_2$, set $u=A\cdot D_1,\ v=B\cdot D_2$. Then $c(D)=12(u+v)/m$, $C(A,B,D)=(d_2 u+d_1 v)/m$. At equal degrees d the **whole** covector satisfies $c(D)=(12/d)C(A,B,D)=(4/d)C(A+B,A+B,D)$. Hence a shape tangent at A+B sees zero linear change of $c(h)$. The formula uses identified divisor classes, absolute normalization, quotient order and the bundle hypothesis. It does not extract an index from a normalized scalar response alone.

| Pair and group | c(A), c(B) | Standard net n |
|---|---|---:|
| Cubic surfaces, free order three | 12,12 | 3 |
| Same cover, trivial group | 36,36 | 9 |
| Two projective planes, trivial group | 108,108 | 81 |

In the last row A and B are **three times** the plane hyperplanes. Using hyperplanes instead gives the familiar bicubic entries 36,36 and mixed intersections 3,3. Its two-direction cubic matches the quotient's, and the Chern covectors there differ only by scale. This defeats generation inference from those normalized data.

## Six directions on a Tian–Yau quotient

Use the [Candelas et al. configuration, §2.1, Eqs. 4–5](https://arxiv.org/pdf/0706.3134) of bidegrees (3,0),(0,3),(1,1) in two projective three-spaces with a simultaneous order-three action. On either cubic surface the weights in a diagonal basis are 0,0,1,−1 modulo three. Generically the isolated coordinate eigenpoints are absent and the weight-zero line meets each surface in three fixed points. An invariant bilinear can avoid their nine pairs. The action preserves the residue. The quotient is free for generic smooth invariant equations. The ample hypersurface theorem identifies the cover's degree-two cohomology with the product's. The fixed-point trace on each surface in degree two is 3−2=1, hence invariant dimension (7+1+1)/3=3. With Euler −6 this gives **six conjugates and nine 27s**. These include six possible vectorlike pairs. Their masslessness after further breaking is undetermined.

For an explicit realization blow up each plane in two generic length-three orbits of diag$(1,\zeta,\zeta^2)$, $\zeta^3=1$, $\zeta\ne1$. The [exact example](geometry.py) with seeds (1,1,1) and (1,2,3) has no collinear triple and conic determinant −945. Cubic monomials decompose with multiplicities (4,3,3). The six points impose independent conditions, removing two regular representations, leaving the stated anticanonical weights. There are three isolated fixed points on the surface, so the isolated projective eigenpoints cannot add to those on the line. At a generic point the invariant bilinear system is base-point free. Its exceptional base points pair a point with vanishing weight-zero coordinates on one surface with a fixed point on the other. Both nontrivial coordinates of the former are nonzero and at the latter their differentials span the cotangent space, ensuring generic smoothness there. Away from them use Bertini.

In each plane let L be the line class and E,F the two orbit sums of exceptional curves. The invariant lattice has Gram $Q=\mathrm{diag}(1,-3,-3)$, $A=(3,-1,-1)$ and similarly for B. These classes admit linearizations and descend. For two indices on one side and one on the other the intersection is $Q_{ij}$, since A and B pair to 3 with every respective basis vector and the covering degree is 3. Same-side triples vanish. This fixes all [56 independent entries](tensor.csv), 18 nonzero, and $c=(12,12,12,12,12,12)$. The [replay](geometry.log) also derives Euler and the two inherited coefficients directly from the complete-intersection normal sequence.

The six matter directions outside the complex-structure sector are essential. Computing only on the two inherited rays would omit four flavors in the [normalization test](threshold.md).
