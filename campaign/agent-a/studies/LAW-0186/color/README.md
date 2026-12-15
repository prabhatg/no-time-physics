# Color, mobile matter and a transfer test

**Verdict.** The proposed four-dimensional b=1/48 compact gauge completion fails physical one-step positivity even with nearest-neighbor matter. [The proof](projected.md) includes the residual SU(2) Gauss average. Independently, improved shortest-path scalar hopping fails for SU(3). These tests exclude this route to a positive static spectrum. They leave other nonlinear gauge completions open. The nearest Wilson control admits a positive transfer, explicit loss of a center selection rule, and a finite dynamical demonstration of screening. The screened energy fails a cutoff check.

## Controls and normalization

Use one complex fundamental scalar, N=3 for SU(3) or N=1 for U(1), unit charge, h=.25, m=.1. The action sums h times the squared covariant difference on each edge, m² times the squared field per site, plus Wilson β(1−Re tr P/N) with β=2. These are parallel group controls. No mixed gauge ensemble or fermionic QCD is implied. A 1+1 open spatial strip with L links has no transverse photon. Its U(1) harmonics count flux. The transverse free Wilson benchmark in four dimensions has energy 2 asinh √(Σ sin²(kᵢ/2)), by setting the discrete Laplacian to zero at imaginary frequency. A scalar adds m²/(4h) under that root. No interacting speed is inferred here.

On links the normalized Wilson convolution has eigenvalue

$$
a_R=\frac{\int \operatorname{Re}\chi_R(U) e^{β\operatorname{Re}\operatorname{tr} U/N}dU}
{\dim(R)\int e^{β\operatorname{Re}\operatorname{tr} U/N}dU}.
$$

These are nonnegative by expanding the exponential in tensor powers of fundamental and conjugate characters. With z=tr U the SU(3) characters are z, |z|²−1, (z²+tr U²)/2. The respective coefficients are .128627785, .016774333, .012344851. Use two uniform angles, the third fixed by determinant one, weighted by the squared Vandermonde divided by six. For U(1) use harmonics 1,0,2 giving .697774658,1,.302225342. Doubling 128 angular nodes per variable changes averages by less than 1e−11. Without matter, one fundamental string of R links has exact strip energy −R log a_F by independent electric convolutions and Gauss matching on the open chain.

On the single five-edge cycle with directed paths of two and three links the bare four-edge action vanishes. Haar therefore gives zero fundamental response as in the LAW-0185 center test. With a dynamical scalar, distribute each holonomy eigenphase θ evenly. The product of the five inverse propagator eigenvalues m²+2h−2h cos((θ+2πk)/5) is proportional to 1−2ξ⁵ cos θ+ξ¹⁰, where ξ=exp[−2 asinh(m/(2√h))]. Multiply Haar by the reciprocal for every eigenphase. The normalized SU(3) fundamental and adjoint averages become .122830112 and .016973141. U(1) harmonics one and two give .368490337 and .135785129. This breaks the center argument for exact zeros. One such cycle cannot determine a tension.

## Dynamical strip

Write transfer as V K V, with V the exponential of minus half the spatial hopping action. K combines Wilson convolutions and independent temporal kernels

$$
\exp[-(h+m²/2)(|x|²+|y|²)+2h\operatorname{Re} x^†y].
$$

Gaussian integration gives ground function Ω proportional to exp(−d|x|²/2), d=m√(m²+4h). Normalize its eigenvalue to one. The linear and centered bilinear modes have ratios ξ and ξ². All degrees have nonnegative ratios by the Gaussian expansion. Equivalently the cross exponential expands into positive tensor kernels. Temporal Haar averaging projects onto physical states with the specified static source indices. These operations preserve positivity.

Fix spatial links to identity on the open chain. External indices at a,b transform as a matrix, with lines restored uniquely on the tree. Use the Ω² expectation of tr(X†Y)/N. Include the string S=I and every ordered pair of sites i,j, with

$$
X_{ij}=φ_iφ_j^†-δ_{ij}I/d,\quad B=dX/√N,\qquad D=d\operatorname{tr}(X)I/√N.
$$

B joins a to i and j to b, D joins a to b and j to i. Their unit Gram block has off-diagonal 1/N, different pairs are orthogonal. Collapse B=D for U(1). The vacuum uses only the constant and D family. Project each factor separately to these bases. This defines finite positive dynamics, with no claim of a variational bound for the original theory.

For K the vacuum pair has ratio ξ² times a_F to the power |i−j|. For external pairs sort a,b,i,j as u≤v≤y≤z. Factor out ξ² times a_F to the power v−u+z−y for singly crossed links. On the middle y−v links use the following eigenchannels, raising each coefficient to that link count.

* If the D pairing intervals have disjoint interiors and lie one before the other, D gives unity and the orthogonal combination gives the adjoint coefficient, from 3 times conjugate 3.
* For separated B intervals exchange B and D.
* Otherwise the two lines are parallel in color orientation. B+D gives the symmetric six and B−D the conjugate three. For U(1) use harmonic two in this case and zero otherwise.

Normalize in the Gram metric. Endpoint ties with zero middle length are immaterial. For V divide by the common vacuum Gaussian expectation. Put G=d(dI+h∇ᵀ∇/2)⁻¹ on sites, using open differences. Wick contractions give V_SS=1, V_SB=(Gij−δij)/√N, V_SD=N V_SB. Between pair types X,Y at ij,kl use Gram(X,Y) Gik Gjl + V_SX V_SY with the corresponding site indices. Both endpoints can move. The small comparison keeps only S and B_ab with a constant vacuum.

## Screening and failed stability check

Divide transfer eigenvalues λ by the largest vacuum eigenvalue. Insert the straight string on the leading vacuum vector, mapping each D to D. Its squared overlaps p give C(t)=Σ p λᵗ and effective energy log[C(t)/C(t+1)]. The relaxed energy uses −log max λ. In the logs “full” means the one-pair space. Tiny negative eigenvalues near zero are roundoff in an analytically positive matrix product.

The follow-up split replaces m² in K by m²+2qh and the spatial Laplacian in V by ∇ᵀ∇−2qI including endpoints. Update d, ξ, G accordingly. This cancels exactly in the unprojected product up to overall normalization. The projected matrix elements exist since d>qh.

| Group, L=12, R=8 | q | Pure | Small | One pair | Leading overlap | Initial effective energy |
|---|---:|---:|---:|---:|---:|---:|
| SU(3) | 0 |16.407|3.923|7.911|3.53e−5|15.913|
| SU(3) | .5 |16.407|2.474|3.660|4.37e−10|16.222|
| SU(3) | 1 |16.407|2.487|3.570|1.77e−11|16.299|
| U(1) | 0 |2.879|2.879|2.850|.99946|2.851|
| U(1) | .5 |2.879|2.474|2.436|2.58e−5|2.847|
| U(1) | 1 |2.879|2.487|2.577|5.53e−6|2.857|

At q=1 the SU(3) effective energy reaches 3.570 at t=8. The U(1) value still reads 2.842 at t=32. Both groups fail 10% stability across equivalent splits. Neither a physical breaking scale nor a four-dimensional tension follows. Time steps and spatial separations are independent background inputs. Record-equivalent metric models remain allowed.

Run `bash replay.sh`. See protocol.md, split.md and improved.md for sequencing. Lean and Z3 check finite algebraic obligations only. Gaussian integration, representation decompositions, limits and spectral interpretation remain analytic arguments. The logs include L=8,12,16 and all lags tested.
