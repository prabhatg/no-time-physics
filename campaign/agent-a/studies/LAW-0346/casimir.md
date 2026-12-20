# Two auxiliary triplets leave a jump law in the continuum

[Protocol](casimir-plan.md) · [Coefficient check](casimir.js) · [Results](casimir.log) · [Previous action](../LAW-0345/charge.md) · [Review #733](https://github.com/prabhatg/no-time-physics/pull/733)

**Correction to the interpretation of 15/8.** The two-species ratio differs from the 9/4 of pure two-dimensional SU(3) Yang–Mills by −1/6 in relative units. The difference survives refinement. The determinant model belongs to a known family. [Brandt, Lohmayer and Wettig, Induced QCD I, Eq. (3.54)](https://arxiv.org/pdf/1609.06466#page=18) give the SU(N) threshold $F\ge N-3/4$ for the 2D Yang–Mills limit. Their weight has $\alpha_{\rm BLW}=2q/(1+q^2)$ here. Two species miss the threshold 2.25 and three clear it. We derive the action of the limiting two-species generator on each representation below. No priority claim is intended.

## Setup and exact finite spacing

Use the [earlier square model](../LAW-0345/charge.md), $0<q<1$, with independent plaquette increments of density $|\det(1-qU)|^{-4}/Z$ relative to normalized Haar measure in tree gauge. For an irreducible representation $R=(b,c)$ with dimension $d_R=(b+1)(c+1)(b+c+2)/2$, let $p_R$ denote the mean character divided by dimension. Centrality makes each mean transport scalar. A simple loop enclosing N plaquettes has normalized mean $p_R^N$. For the pure Yang–Mills heat kernel the characters evolve with eigenvalues proportional to their quadratic Casimirs. In simple roots of length squared two the inverse Cartan matrix is $\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)/3$. Evaluating $(\lambda,\lambda+2\rho)/2$ gives $C_2=(b^2+bc+c^2+3b+3c)/3$. Thus the heat-kernel ratio is $C_2(R)/(4/3)$, independent of area.

A rational computation gives the competing finite-q law. Expand $|1-qz|^{-4}$ on the unit circle. Its coefficient at n is $h_n/(1-q^2)^3$ with
$$
 h_n=q^{|n|}[(1+q^2)+(1-q^2)|n|].
$$
This follows by multiplying the two geometric derivatives. With $u=(b+c+2,c+1,0)$ and $v=(2,1,0)$, the normalized result is
$$
 d_R p_R=(1-q^2)^{-5}
 \sum_{k=-b-c-1}^{1}\det[h_{k+u_i-v_j}]_{i,j=1}^3 .
$$
Indeed the squared Vandermonde in the Haar integral combines with the Weyl character to give one alternant for u and a conjugate alternant for v. On $z_1 z_2 z_3=1$ the three remaining Fourier indices must agree up to those shifts, giving the common k. The permutation sum cancels $3!$ in the Haar factor. Outside these k limits all indices share a sign, giving rank at most two by the affine factor in h. The normalization $Z=(1-q^2)^{-4}$ follows by summing $\sum_{b,c}(b+1)^2 q^{2b+4c}$ or by setting $b=c=0$. The code performs exact polynomial division.

## Which part survives refinement?

Write $\delta=1-q$ and $D(t)=\operatorname{diag}(1,e^{it},e^{-it})$. For each irreducible representation we obtain
$$
 A_R=\lim_{\delta\downarrow0}\frac{1-p_R}{\delta}
 =\frac1\pi\int_0^{2\pi}\cot^2(t/2)
       \left(1-\frac{\operatorname{Re}\chi_R(D(t))}{d_R}\right)dt.
$$
To see the limit, use eigenangles x, t, −x−t with measure $|\Delta|^2 dx\,dt/[6(2\pi)^2]$. Away from the identity only one eigenangle can approach zero. For x close to zero, $\delta^3 |1-qe^{ix}|^{-4} dx$ converges to a point mass of weight $\pi/2$. This follows by x=δs and integrating $(1+s^2)^{-2}$. The residual ratio of the Vandermonde to the other two denominators on that line is $\cot^2(t/2)$. Three possible zero angles, together with $1/(\delta Z)\sim16\delta^3$, yield $1/\pi$.

No diffusion contribution hides at the triple intersection. Restrict to a small angular box of radius ε, partition by smallest absolute eigenangle x, and let r be the larger magnitude of the other two. Both are at least r/2 because the angles sum to zero. The squared Vandermonde is $O(r^6)$ and the real character deficit is $O_R(r^2)$, while the other two denominators are bounded below in product by a constant times $r^8$. After this cancellation the rescaled integral is at most a constant times $\epsilon\int\delta^3(\delta^2+x^2)^{-2}dx=O_R(\epsilon)$ uniformly near q=1. This justifies removing the box.

Each integer weight n of D contributes zero at n=0 and $4|n|-2$ otherwise. Indeed $\cot^2=\csc^2-1$ and $\int_0^{2\pi}\sin^2(nt/2)/\sin^2(t/2)\,dt=2\pi|n|$ by the squared finite geometric series. Take the multiplicity-weighted average. The weights are obtained by restricting the three-row character to two eigenvalues and one unit eigenvalue. In a semistandard tableau the boxes filled with 3 form a horizontal strip. The remaining rows have lengths u,v with $c\le u\le b+c$ and $0\le v\le c$, each pair once. Their two-variable character on $z,z^{-1}$ has exponents $v-u,v-u+2,\ldots,u-v$.

For the LAW-0345 tuning $q=\exp(-3\sigma a^2/4)$ the area generator acts on every R matrix element by $-3\sigma A_R/4$. Equivalently, on finite combinations of matrix elements it averages $f(UVD(t)V^\dagger)-f(U)$ over Haar V first, then integrates against $(3\sigma/4\pi)\cot^2(t/2)\,dt$. The conjugation average cancels the linear term. Finite rotations persist at order area, unlike a pure small-angle diffusion.

For $m=u-v$ the sum of these weights' deficits equals $2m(m+1)$ by grouping opposite exponents. Here $m=i+j$ with $0\le i\le b$ and $0\le j\le c$. Summing the quadratic gives the whole continuum spectrum in units of the fundamental tension,
$
 \boxed{\sigma_{b,c}/\sigma_{1,0}=\frac{3A_R}{4}
 =b+c-\frac{bc}{2(b+c+2)}.}
$
In particular symmetric representations grow linearly with rank b, whereas heat-kernel tensions grow quadratically. This calculation uses the singular weight of two auxiliaries. Neither arbitrary gauge invariance nor a small-angle expansion enforces it.

Run **node casimir.js** in a modern JS runtime. V8 re-evaluated the finite polynomials for all 28 labels including the trivial representation with $b+c\le6$. Integer divisions are checked by remainder before comparison. At q=.9999 the largest relative ratio discrepancy from the limiting prediction was .00001042. Direct Haar quadrature on separate 512 and 1024 grids checked the partition function and triplet, sextet, octet and decuplet factors at q=.5 and .9 within $10^{-9}$. Logs and finite-q ratios use floating point. The original executor went offline before the planned Python run. These are V8 results using the same protocol. The integral proof and formula for arbitrary labels are analytical.

## A stronger comparator and a limitation

|Representation|Two species, tension divided by fundamental|Heat kernel|Matched diffusion and center jumps|
|---|---:|---:|---:|
|Triplet|1|1|1|
|Octet|15/8|9/4|15/8|
|Sextet|2|5/2|9/4|

A competing process spends 5/6 of its fundamental tension on heat diffusion and 1/6 on Poisson jumps uniform in the center. Each such jump annihilates the average for nonzero triality and leaves the adjoint untouched. Thus even both triplet and octet measurements leave an ambiguity. The sextet separates all three possibilities. The [two-diamond test](loop.md) also shows how correlation between areas can break independence. A gauge loop can reconstruct a phase while leaving the measure on those phases undecided.

All nontrivial irreducibles have a positive A, since a nontrivial representation of the simple Lie algebra cannot annihilate the whole torus direction. Independent plaquettes then give an unscreened linear potential at all separations in this model. Four-dimensional binding would require space-time gauge dynamics, magnetic correlations, dynamical matter and independent tests of static-light and gluonic screening energies. No mass gap or nuclear binding is deduced. Time and spatial spacing are supplied Euclidean axes. A fundamental metric remains allowed.
