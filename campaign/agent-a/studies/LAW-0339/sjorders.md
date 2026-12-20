# Do the Sorkin–Johnston amplitudes favor one geometry class?

[Design](sjorders-plan.md) · [Independent evaluator](sjorders.py) · [Results](sjorders.log) · [Coarse sums and matrices](sjorders.dat)

**The contact-retaining determinant is finite and bounded away from zero for every finite order.** The tested matter rule increases coherence within one proxy class at seven, eight and nine events relative to bare gravity. The net within-class interference at nine events is still destructive. No competitor meets the joint preference test across sizes.

## A determinant inequality on every finite order

Use $G=D^{-1}$ with D real unit lower triangular as in [the initial design](plan.md). Write $H=(G+G^T)/2$, $X=(G-G^T)/2$, $|X|=\sqrt{X^T X}$. Use the full retarded diagonal in $F=H+i|X|$. The positive part of $2iX$ is $W=|X|+iX$, automatically positive semidefinite even when it has a kernel. The following argument does not require W to be invertible.

For $t>0$ set $Y=|X|+tI$. Congruence by $Y^{-1/2}$ takes H to a symmetric T and X to a skew-symmetric J of norm at most one because X commutes with its absolute value. Orthogonally diagonalize T, transforming J in the same basis. Row j of $T+J$ has squared norm at most $\lambda_j^2+1$ because the diagonal of J vanishes. Hadamard's determinant inequality gives

$$
|\det(T+J)|\le\prod_j\sqrt{\lambda_j^2+1}=|\det(T+iI)|.
$$

Restoring the common determinant factor and taking $t\downarrow0$ proves $|\det F|\ge |\det G|=1$. This works for every mass and smearing for which the unit triangular normalization exists. It also works for a complex G with adjoints replacing transposes, since a skew-Hermitian diagonal gives a zero real cross term. The temporary t bounds a determinant by continuity. No damping remains in F. Removing its real diagonal changes the premise.

Using det F for a complex scalar requires an extra rule. For strictly positive imaginary part a normalized Gaussian integral with quadratic kernel $F^{-1}$ and the decaying sign gives a determinant up to fixed conventions. At singular imaginary part use a boundary prescription. Dividing a generating functional by its value at zero source removes that determinant without changing fixed-geometry correlators. Thus these calculations test one choice of history amplitude. They do not derive it from a state alone.

## Enumerating alternatives

For a marked permutation p use amplitude $a_p=e^{i A_p}m_p/\sqrt{n!}$, $A_p=2n-2\sum f_k$. Test the following multipliers for one complex scalar.

|Model|$m_p$|Min and max modulus at n=9|Extra damping penalty|
|---|---|---:|---:|
|Bare|1|1, 1|0|
|Cover|Inverse product of tree counts, one pin per component|.00003125, 1|0|
|Damped symmetric|$(-9/16+i/2)^n/\det(M+i I/2)$|.42408, 1.08420|2|
|SJ extension|$\det F$|1, 8.11609|0|

Here $M=-9(D+D^T)/32$. Each isolated history has unit matter multiplier. Counting one extra continuous regulator costs two points by convention. Every model passes finiteness and positivity, so this penalty alone cannot select a measure. The earlier [kernel tests](../LAW-0338/null.md) compare distinct underlying operators. The common smeared retarded input in the symmetric and SJ comparisons does not imply locality of their inverses or their determinants.

All 409,113 rank permutations at n=1 through 9 enter with their multiplicities. This is exact enumeration of finite histories, with double-precision spectra and phases. The implementation compares the direct inverse and triangular polynomial, the Hermitian eigendecomposition and a real singular value decomposition, and checks W for every permutation. The graph determinant is rounded to the nearest integer after a tolerance check. All numerical gates pass. No probability distribution over unmarked isomorphism classes is inferred.

## Strong positivity and the role of records

The fixed classes are L for ordinal sums of one to three antichains, R for remaining orders with comparable fraction between 1/3 and 2/3 inclusive and height of at least three events, O for the rest. Test L by transitivity of incomparability including equality and by height. These classes distinguish special shapes, without certifying a spacetime embedding. At n=9 the counts are 37, 296683 and 66160 respectively. The large imbalance makes per-class ratios especially sensitive to the prior.

Write $v_c=\sum_{p\in c}a_p$, $d_c=\sum_{p\in c}|a_p|^2$. With common overlap r between distinct record states, the decoherence functional is

$$
\mathcal D_{cd}=\frac{(1-r)\delta_{cd}d_c+r v_c\bar v_d}
{(1-r)\sum_j d_j+r|\sum_j v_j|^2}.
$$

Assign each path the vector $a_p(\sqrt r\,e_*+\sqrt{1-r}\,e_p)$ using a common orthonormal basis. Summing vectors for arbitrary events and taking inner products proves strong positivity even for overlapping events whenever the denominator is positive and $0\le r\le1$. The coherent case requires nonzero total amplitude, verified numerically for each tested ensemble. Values r=0,.5,1 all pass the eigenvalue tests. Perfect path records give exactly additive probabilities at r=0. This is a supplied model for distinguishability, with no dynamical proof of decoherence as n grows. When r is nonzero a diagonal quantum measure can exceed one. A joint phase and accessible path erasure are additional physical requirements.

For r=1 define R coherence as $|v_R|^2/d_R$. This exceeds one precisely for positive total interference among distinct R histories. Compare also the ratio of R and L diagonal measures.

|n|Bare coherence|SJ coherence|Bare R/L|SJ R/L|SJ twice real L,R cross term|
|---:|---:|---:|---:|---:|---:|
|7|2.41191|3.56953|2992.25|2166.83|.008788|
|8|.85586|1.22634|4679.34|485.20|−.031447|
|9|.03817|.79484|89.66|549.16|−.114519|

At nine events the R diagonal is 1.38199. Its negative interference with both L and O contributes to restoring unit total measure. The R/L ratio rises relative to bare only at n=9. Cover and damped controls also fail the predeclared joint criterion. Neither positing an amplitude nor strong positivity forces a stable preference.

## Two volumes

Give five and six events equal initial prior and multiply each amplitude by $e^{-\lambda n/2}$. Use the same expression for the decoherence functional after pooling permutations by size. At r=0 the size can be measured, and a classical reversible two-state update can use Metropolis acceptance $\min(1,d_{n'}/d_n)$ with deterministic proposals of the other size. Its two directed stationary fluxes coincide by taking the lesser diagonal. The relative size probability changes by $e^{-1}$ when λ increases from zero to one.

|Model|Recorded odds 6/5 at λ=0|Recorded odds at λ=1|Coherent diagonal ratio at λ=0|Coherent twice real 5,6 term at λ=0|
|---|---:|---:|---:|---:|
|Bare|1|.36788|1.20789|.48762|
|Cover|.72184|.26555|.64828|.48352|
|Damped|.97865|.36002|1.27489|.49812|
|SJ|1.35351|.49793|1.28599|.35492|

A common per-event amplitude factor changes the size odds without changing any within-size comparison. Erasing the volume label also requires matching registers across sizes and a phase reference. No cosmological term is uniquely determined. The [separate normalized detector calculation](conformal.md) uses positive bare tilt β=.12 and a different preparation. That comparison has no gravitational phase in its prior. These tests consume order counts, with no inferred duration, physical volume per event or distance standard. A metric reproducing the same records remains possible.

To replay, run python -B sjorders.py and redirect stdout to sjorders.log. In sjorders.dat, S rows give n, model, the three real and then three imaginary components of v and three components of d, always in L,R,O order. D rows give n, model, r, denominator, diagonals and twice the real and imaginary parts of each upper entry in LR, LO, RO order. V rows give model, λ, r, denominator, 6/5 diagonal ratio, diagonals and twice real and imaginary parts for the cross entry. The file stores rounded summary statistics. Every individual permutation is regenerated deterministically.
