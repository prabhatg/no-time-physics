# Can the geometry move when a colored pair becomes massive?

**The generic tangent plane misses the colored direction. Yet a compensating bundle variation exists at nonzero amplitude.** These are different tests. Here $s$ restores the missing diagonal coefficient of F and $u_i$ multiplies invariant bundle representative $a_i$ in zero-based LAW-0146 order. All tests use exact rational arithmetic, then extend scalars to the complex numbers. [Source](limit.py) · [Coefficients and ranks](limit.log)

## The limiting 16-plane

| Special geometry | First obstruction rank | Additional second rank | Basis indices of the limit |
|---|---:|---:|---|
| 0111 | 8 | 2 | 0 through 13, 18, 19 |
| 1110 | 8 | 0 | 0 through 13, 17, 18 |

We vary the tangent monad together with the equations of X. Its internal differential on endomorphisms is affine in s. Write $D(s)=\sum D_k s^k$ for the differential transferred past the two Čech covers. It has degree at most seven because each homotopy lowers chart degree. The code computes the coefficients by convolution. For a special cycle v the first obstruction to extension is $[D_1v]$. When zero, solve $D_0g=-D_1v$. The second obstruction is $[D_2v+D_1g]$ modulo the image of the first. We check independence of **all** obstructing columns together in special degree-two cohomology, which handles the freedom to change g.

At 0111 the first kernel still includes indices 14 and 20. Their second obstructions in the Serre dual basis are respectively $-a_{20}^*/3$ and $-a_{14}^*/3$. Every surviving vector admits an exact lift $v+sg$ verified in degrees 0 through 8. Only 0111 indices 0 and 6 need nonzero corrections. In particular $a_{16}$ is outside the 0111 limit already at first order.

For completeness the invariant degree-zero differential has rank 90 out of 91 at the special point. The scalar identity remains in the kernel, so this rank stays constant near zero. The boundaries thus form a subbundle. Over the local power series ring the kernel modulo those boundaries is saturated in the free quotient, since it is the kernel of a map into a free module. It specializes injectively to special cohomology and its rank equals the generic dimension. The obstruction upper bound and polynomial lifts therefore compute the actual Grassmann limit in this family. This is a statement about infinitesimal bundle moduli at the tangent embedding. It does not classify every nearby finite solution.

## Mixed geometric and bundle F terms

The mixed derivative is computed twice. In the transferred complex we differentiate $D(s)$. On lifted cocycles we vary both the equations in the Koszul algebra and the Jacobian rows, then take the ordered cup and residue supertrace. The direct pairing agrees with the reduced class against the full dual basis. Our inputs are the six invariant bilinears (one overall scaling redundant) and the two invariant square-free cubics on each factor. These span the nine geometry directions. Only the missing diagonal contributes at this order.

Write the mixed cubic of the local holomorphic potential as $sQ(u)$ up to overall sign and normalization. In the trace convention used here,

$$Q_{0111}=u_{15}u_{24}-2u_{16}u_{23}+u_{17}u_{22}+u_{21}u_{25}-u_{24}u_{25},$$

$$Q_{1110}=u_{14}u_{22}-2u_{15}u_{20}-2u_{16}u_{21}+u_{19}u_{23}-u_{22}u_{23}.$$

The leading mixed F terms are $F_s=Q$ and $F_u=s\nabla Q$. For 0111 the subspace spanned by 12, 13, 16, 17 has $Q=0$. Holding $u_{16}=t\ne0$ alone gives $F_{23}=-2st$ at that order. This coefficient cannot be canceled by other geometry velocities at the same mixed order. It would be premature to infer stabilization.

## A direct attack on pinning

Let $a=a_{16}, b=a_{23}$ at 0111, d the full differential, and U its s derivative. Denote $vw+wv$ on degree-one cochains by $\{v,w\}$. Both squares vanish strictly. The script constructs z and p by chain contraction and verifies, before taking cohomology,

$$dz=\{a,b\},\qquad dp=\{a,z\}+Ua,\qquad \{a,p\}=0.$$

For the twist $ta$ and **any nonzero t** in this algebraic complex, the infinitesimal correction

$$v=-b/t+z-tp,\qquad (d+t\{a,\cdot\})v=-tUa$$

solves the linearized bundle equation for a unit change in s. The proof is coefficientwise. Two rational evaluations are controls. Swapping a and b works too. The pole prevents extending this compensator regularly to the joint origin. The [Atiyah test of Anderson, Gray, Lukas and Ovrut, §4](https://arxiv.org/pdf/1010.0255) asks if *any* compensator exists. Where the twisted object represents the holomorphic bundle, this tested direction lies in the kernel of that infinitesimal map. A finite path or full moduli stabilization does not follow.

There is also a check against the cubic bundle calculation. Set $u=xa+yb$ and count s as weight two. The correction $-xy z$ solves the quadratic equation. The classes of $\{a,z\}$ and $\{b,z\}$ are $2b^*$ and $2a^*$ respectively. The leading two bundle equations on this slice are thus $-2y(s+xy)$ and $-2x(s+xy)$. They allow $s=-xy$ at this order. But the independent geometry equation $F_s=-2xy$ at weight two excludes that escape for both x and y nonzero in this truncation. Higher terms, other branches, the metric, stability and extra superpotential terms remain separate tests.

Finally, upper semicontinuity constrains a flat family whose generic members keep seven Q and seven Qc copies. It rules out their specializing to a bundle with fewer. It does not exclude *another* family with fewer copies on its generic fiber, or a tangent deformation obstructed at higher order. Neither the pole nor the limiting plane proves that all colored masses globally require $s=0$.
