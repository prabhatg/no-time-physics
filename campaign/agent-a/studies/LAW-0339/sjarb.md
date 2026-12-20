# Independent interval check and a unitary interpretation of the inverse determinant

[Protocol](sjarb-plan.md) · [Source](sjarb.py) · [Certified arithmetic](sjarb.log). Run `python -B sjarb.py > sjarb.log`. This calculation uses the same retarded normalization and the contact-retaining plus sign of [the SJ comparison](sj-plan.md). It shares no matrix-building code with that comparison.

## Finite spectral calculus, including an exact kernel

Form the unit lower triangular D over the rationals from counts of intervening comparable sites. The exact inverse G has determinant one. Let $\Delta=G-G^T$, $A=(G+G^T)/2$, $B=\sqrt{-\Delta^2}/2$, and $F=A+iB$. The matrix $-\Delta^2=\Delta^T\Delta$ is positive semidefinite. Its minimal polynomial m is square-free even when eigenvalues repeat. Compute m exactly, isolate every root by FLINT complex balls at 320-bit working precision and verify disjoint real projections. A zero eigenvalue is set to exact zero only after checking the constant coefficient of m. For each distinct root a the whole spectral projector is

$$
E_a=\prod_{b\ne a}\frac{-\Delta^2-bI}{a-b}.
$$

The sum of $E_a\sqrt a/2$ encloses B, with zero contribution from the kernel. The script verifies residuals of the projector sum, square and transpose by ball containment, then computes the complex determinant and ratios. The **projector formula** justifies the enclosures. A small residual alone would be insufficient. All reported determinant components, moduli and principal phases have internal absolute radii below 10⁻¹⁵. The file also gives the radii after decimal formatting. The additional μ=1/15 control and the compression identity below were evaluated after the initial registered scores.

|Object at μ=1/16, ε=1/2|Modulus|Argument in radians|
|---|---:|---:|
|025413 over 134052|.7680674052|−.6479749856|
|410352 over 315024|1.1520496328|−.4046577947|
|50476213 over 46072513|1.1346001394|−.4842156499|
|56104732 over 52607413|1.1160836310|−.7003520864|
|Eight-setting L=0 flat junction, odd product over even product|1.0640056529|.3196544370|
|9,3,9 single order|1.3120409448|−2.4374569124|

These numbers use det F for two real fields. The last matched pair therefore has one-real-field phase −.3501760432 modulo π if the square-root rule is assumed. The earlier π/2 phase fails this test. A conjugate convention reverses all phase signs. The layered order has a 19-dimensional kernel of Δ and determinant $-1-.8493829765i$ to displayed precision. No divergent inverse eigenvalue was substituted into the zero subspace.

## A compression identity

For every finite real invertible G, F is invertible. Indeed $Fv=0$ implies $v^* Bv=0$, hence $Bv=0$, $\Delta v=0$ and $Av=0$, contradicting invertibility of G for nonzero v. This argument needs the real contact in A to retain the stated G.

Let P be the orthogonal projector onto the strictly positive eigenspace of $i\Delta$. On that subspace $\Delta/2=-iB$, on the negative subspace $\Delta/2=iB$, and both vanish on the kernel. Consequently $G=F-2iBP$. Define the finite unitary

$$
U=I-2i B^{1/2}F^{-1}B^{1/2}.
$$

To verify unitarity use $F^{-1}-(F^*)^{-1}=-2i(F^*)^{-1}BF^{-1}$ in $U^*U$. No inverse of B occurs. Since P commutes with $B^{1/2}$, cycling factors inside a determinant of the form $\det(I+XY)$ gives

$$
\frac{\det G}{\det F}=\det(I-2iF^{-1}BP)
=\det(I+(U-I)P)
=\det\left(PUP\big|_{\mathrm{im} P}\right).
$$

The last step follows by splitting into P and its complement, which gives a block triangular matrix with identity on the complementary diagonal. Put $L=(I-P)UP$. Unitarity implies

$$
\frac{1}{|\det F|^2}=\det(I-L^*L)=\prod_j (1-\sigma_j(L)^2)
$$

for the unit-triangular normalization. This also proves $|\det F|\ge1$, with equality exactly when U preserves the positive subspace. The script builds P from the same exact spectral support, checks unitarity and the G identity, and encloses both determinant equalities for 68 cases including kernels. The compression probabilities for 56104732 and 52607413 are .11562746 and .14403050. For the layered pole of the previous prescription the value is .58090515.

## What could be measured

Fill all r modes of the positive subspace with one ideal fermion each. Evolve by the exterior power of U and ask whether all r modes survive in the same subspace. The Slater overlap is the compressed determinant, so the last displayed identity is precisely the all-return probability. The other outcomes are leakage events and must remain in the denominator. In this experiment the **inverse** of det F appears directly. The all-return odds on the fourth pair are below one even though the modulus ratio of det F is above one.

This is an additional detector construction. It requires global spectral preparation, a programmed unitary and number-resolved readout. The rank r can vary between geometries. A coherent path comparison would need equal total particle number with reference modes, erasure of path markers and a shared phase convention. These supplied operations do not derive an absolute scalar history weight, a duration or a metric length. A nonzero determinant with the real contact does not imply convergence of every real Gaussian integral with a semidefinite imaginary part.
