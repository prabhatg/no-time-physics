# Does critical tuning suffice?

[Freeze](critical.md) · [Numerical calculation](critical.py) · [Results](critical.log) · [Algebra](Core.lean)

## Original theory, approximate monomer test

Use trial inverse propagators x on each center and y on each old vertex in units m=1. Close the skeleton expansion on scalar on-site propagators with the two repeated vertices of [the cell audit](cell/README.md). Per old vertex extremize

    4 Σᵢ dᵢ (uᵢ + exp(−uᵢ) − 1) + Σⱼ wⱼ exp(−bⱼ·u)
    u=(ln x,ln y), d=(3,1)
    b=( (4,4),(1,7),(2,2),(1,3),(0,4) )
    w=48/25 (8L²,32L²,96K²,192K²,192K²).

The first term is the free log determinant plus one mass counter-insertion. The second counts the mass powers at a volume root and its four leaves, or a curvature root and its two active leaves. A center can be the root, a leaf or an inactive triangle partner. This is a scalar mean-field truncation with strictly positive Hessian in u and a coercive potential, giving one stationary point. It cannot test a nonscalar instability. The numerical stationary masses at L=K=1 are 1.29658 and 9.53119. A Wick estimate 32/(xy) gives 2.58943 there. Already at small equal coupling t the estimate has quadratic coefficient −29818.88 from differentiating the stationary equations, versus exact −29224.96. This discrepancy measures missing insertion corrections. No confidence interval for strong coupling follows. There is no variational positivity assumption about the Berezin integral.

## A deliberately favorable large-copy extension

Now take the exactly soluble L=K=0 starting point and N independent copies. At each site take the traceless tensor J of the short Q marks, weighted by rrᵀ−I/4 with one half per endpoint. Add +g/(2N) Σsites |Σcopies J|² to the exponent. This extra coupling uses the external directional tags inside the action and therefore costs additional geometry. At a center only the three traceless diagonal components in its own orthogonal frame exist. At an old vertex all nine exist. The three center subspaces are orthogonal and span the nine because distinct frames have squared overlaps 1/4. Thus there are **18** components per old vertex. A uniform projected source has squared norm 2 tr h² per cell.

Decouple the collective square with a real Gaussian field. The symmetric saddle exists because each star sums to zero traceless mean. The normalized auxiliary fluctuation kernel is I−gχ where χ is the single-copy connected covariance on these 18 components. This is the leading large-copy saddle test. For one eigenvalue λ the resummed connected exchange is λ/(1−gλ). No assumption that this saddle is globally preferred enters the local instability test.

Take the incidence B and endpoint map W, with (Wh)ₑ=(rᵀhᵥr+rᵀh꜀r)/2 including Fourier phases. Then

    χ = W† (640 I − 256 B†B) W ≤ 640 I.

Indeed |(a+b)/2|²≤(|a|²+|b|²)/2. The summed squared contractions are twice the tensor norm squared at either site on its active subspace. Equality requires matched endpoint tags and zero site sums. At q=0 the nine common shears saturate this bound. The first quadratic threshold is g=1/640.

Take q along axis four with magnitude t. For plus h=diag(1,−1,0,0) only the first two axial rays and their opposites contribute. Their phases agree at both endpoints for **every** momentum (0,0,q₃,q₄). For cross h₁₂=h₂₁=1 only half-sign rays contribute. Pairing opposite rays gives cos(t/2). Each site sum cancels and the common cross is an eigenvector with λ=320(1+cos(t/2)). Thus

| Mode | λ | 1−gλ at threshold |
|---|---|---|
| Plus | 640 | 0 across a plane |
| Cross | 640−40t²+O(t⁴) | t²/16+O(t⁴) |

The cross alone would give residue 10240 in this normalization. The other channel has a continuum of simultaneous zeros. A diverging susceptibility and one good residue would give a false positive. The numerical full matrix verifies the two eigenvectors through box size 512. The cross deficit divided by t² approaches 40 from 37.986 at size 4 to 39.99987 at 512.

### Why these extra zeros matter at large volume

For the unit common plus vector v and a=cos q₁, b=cos q₂, direct contraction gives

    640−v†χv = 160(2−a−b)+128(a−b)².

For 0<g<1/640 positivity of I−gχ gives tr (I−gχ)⁻¹ ≥ 1/(1−g v†χv). The right side diverges logarithmically upon integrating the two normal momenta at threshold. The other two momenta are free. The [dyadic averages](critical.log) sample the bound on even periodic boxes with g=(1−1/size²)/640. Averaging the doubled reciprocal cell counts each physical momentum twice with the same normalized trace. The lower estimate grows from 3.197 to 9.309 for sizes 8 to 1024. This is a bound on the trace, without division by 18. It warns against exchanging the large-copy and critical limits. A first-order transition or fluctuation-driven lifting of the degeneracy has not been ruled out.

This test resolves a specific rescue attempt. A symmetry-breaking phase of the original strongly coupled coned lattice is still unknown. A different collective operator, an independent connection term or a derivative counterterm changes the question. The hardest next test is a direct contraction in that original model measuring how the orthogonal shear planes lift, with no tuned square.
