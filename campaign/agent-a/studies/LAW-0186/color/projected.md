# A separate gauge obstruction with nearest matter

The shortest-path matter test alone cannot diagnose the compact gauge term. Here the scalar uses **only nearest neighbors**. The following SU(3) completion and its U(1) reduction both fail positive one-step transfer even after the Gauss projection with one fundamental scalar. The argument is conditional on this action. There is no exclusion of other completions of the same quadratic symbol.

## Definition

Use the Wilson plaquette action β(1−Re tr P/N), β=2, N=3 or 1. Define C=(P−P†)/(2i), taking its traceless part for SU(3) only. For each orientation add

$$
-\frac{β}{2N}\sum_x\operatorname{tr}\left[C(x)(D C)(x)\right],\quad
D=\frac{X_j+X_k}{12}-\frac{X_j X_k+X_k X_j}{96}.
$$

Here j,k are complementary directions. Write X_j=2−T_j−T_j† using one-link adjoint parallel transport from the neighbor to the base point of P. Plaquettes use the common lower corner. This symmetrizes the two orders of transport. In a flat background the quadratic weight is 1−D, the b=1/48 stencil of LAW-0185 for each Lie algebra component in the trace metric. No averaging over other anchor choices is assumed. Any construction that makes time reflection fail would have an additional problem. A failure on the test below already suffices.

Take a periodic spatial 2³ slice and one step in the fourth direction. The same obstruction by analytic continuation works at any even spatial periods. Project by integrating each temporal link Vₓ against normalized Haar. The kernel is invariant under separate changes of frame on its two boundaries. In particular any finite matrix of boundary values must be positive semidefinite if the projected operator is positive. To see necessity, approximate point sources by compact wave packets and gauge-average the packets. Continuity gives the matrix inequality in the shrinking-support limit. Multiplication of rows and corresponding columns by positive factors preserves this test. Remove the positive one-slice factors, including the spatial scalar action, throughout.

## A finite Abelian Gram test

Let f be checkerboard parity in {0,1}. Use boundary spatial pure gauges Gₓ G†_{x+i} with Gₓ=exp(ifₓθ) for U(1). The second boundary has angle θ′. For now fix temporal links to identity. Magnetic plaquettes are trivial and the electric sines alternate in sign on all three axes, so D has eigenvalue 1/3. Writing δ=θ−θ′, the restricted kernel relative to zero is

$$
k(δ)=\exp\{48[\cos δ-1+\sin^2δ/6]\}.
$$

The factor 48 counts 24 electric plaquettes times β. Embed the same test in SU(3) with G=diag(exp(ifθ),exp(−ifθ),1). All transporters commute with the tested sine components. The factor becomes 32. Exact finite Fourier sums on 128 rotations give the following eigenvalues of the Gram matrix divided by 128. [Arb enclosures](obstruction.log) at 220 bits test the discrete sums directly.

| Fixed temporal links | Mode | Corrected weight | Wilson control |
|---|---:|---:|---:|
| U(1) | 37 | −8.016 × 10⁻¹⁴ | +6.023 × 10⁻⁸ |
| SU(3) | 27 | −2.752 × 10⁻¹⁰ | +1.227 × 10⁻⁶ |

For a scalar of amplitude L on both slices along the first color, the temporal scalar factors after removing constants are exp(2h L² Re V₁₁). Divide by their positive Haar integrals. As L grows the resulting probability measure concentrates at the maximizing set. For U(1) this fixes V=1. Thus the negative eigenvalue persists for some finite L on the **physical** matter-plus-gauge space. Tiny amplitudes in an equilibrium histogram cannot invalidate a counterexample to operator positivity. For SU(3) a single scalar leaves a stabilizer, so the unprojected number in the table alone is insufficient.

## Keeping the SU(2) stabilizer

The maximizing set for SU(3) is V=diag(1,H), H in SU(2). Left invariance on this subgroup fixes the limiting measure to Haar there. Now choose

$$
G_x=\mathrm{diag}\,[\exp(-2if_xθ),\exp(if_xθ),\exp(if_xθ)].
$$

In this limit the electric plaquettes have the form diag(exp(−2isδ), exp(isδ)W), where s=±1 alternates, and W=H_{x+i}H_x† up to conventions. The spatial transporters centralize these blocks. Consequently D acts as an ordinary translation polynomial on all the relevant components and has norm 1/3. All terms involving magnetic plaquettes vanish. After stabilizer integration the kernel K depends only on δ. Its continuation is entire and periodic because the integration domain is compact and tr Re P and the sine have analytic representatives tr(P+P⁻¹)/2 and (P−P⁻¹)/(2i). In the action continue the bilinear trace without complex conjugation.

Suppose K were positive. All Fourier coefficients would be real and nonnegative, by testing on Fourier waves. Entire periodicity gives absolute convergence of the Fourier series at every finite imaginary displacement by contour shifts. Each coefficient gets multiplied by cosh(ky) when averaging the two signs. Hence

$$
[K(iy)+K(-iy)]/2\ \ge K(0).
$$

At ±iy the leading term of C is ±i times a staggered Hermitian matrix proportional to diag(2/3,−1/3,−1/3). Its norm per plaquette is t=√(2/3) sinh(2y), and it is an eigenvector of D with eigenvalue 1/3. The remaining traceless projection of the two-by-two block has Frobenius norm at most u=√2 cosh y. Using the Cauchy bound on the two mixed terms and the remainder, for y>0 one gets

$$
\log |K(±iy)|\le16\left[\cosh(2y)+2\cosh y-3+
\frac{-t^2+2tu+u^2}{6}\right].
$$

The factor is 24β/3. At y=5 the right side is below −210 million. At zero, Re tr P≥−1 in every block and D is positive on the real subspace, giving K(0)≥exp(−64). Contradiction. Closure of positive kernels under limits implies failure for some finite scalar amplitude. This argument does not assert failure on the vacuum-only pure gauge Hilbert space. Nor does it estimate a typical low-energy contamination.

## When both stencils change

The parent supplied the shortest-path test. Its SU(3) extension uses uniform diagonal links diag(−1,−1,1) along a single spatial axis, all other links identity, and the uniform scalar along color one. Compare the x and y choices. In the temporal term of the improved scalar, the conditional fraction of paths with a spatial hop preceding the time hop is obtained by integrating over the time hop's uniform rank u. Each axis contributes (1−u)y_i(A)+u y_i(B), with y_i=2/3+cos p_i/3 on the selected color. Their product integrates to 1/3 on both diagonals and 11/27 off diagonal. The Gauss average includes the strictly positive Haar cap Re V₁₁>9/10 at every site. On this cap the off-diagonal exponent per site exceeds the diagonal upper bound by a positive multiple of L² since .9×11/27>1/3. All gauge factors on this finite compact domain are bounded above and away from zero independently of L. A negative two-by-two determinant follows at sufficiently large L. This second failure applies to the joint b=1/48 proposal even without the previous argument.

No string tension is inferred for the improved model. Its projected kernel fails the positive-energy interpretation before a loop decay can be called a static potential.
