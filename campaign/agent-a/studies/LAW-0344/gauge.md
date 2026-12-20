# Transporting a compressed charged cell

[Independent forecast](gauge-plan.md) · [Evaluator](gauge.py) · [Results](gauge.log) · [Earlier four-ray measurement](../LAW-0343/gauge.md)

**Result.** Exact response between the original endpoints and exact gauge covariance can coexist with a first-order loss in the positive-part state. A single unresolved charged cell with nonzero flux suffices. A second color multiplet restores the missing local information.

## Calibration and observer

Take a four-event diamond with two future null routes from X through U or V to Z. The two middle events form the proposed cell. Use unit transfer modulus on each leg, with a prescribed external connection. This is a deterministic test of a physical cell with coherent auxiliary rays. It requires an arranged causal diamond, beyond a single three-site cluster. Give the observer both route transports and the selected source anchor. Allow independent phase frames at all sites. No background field equation, prescribed detector basis for the state, or mass feedback is used.

Write A,B for the first transports, C,D for the second. In site order X,U,V,Z the strict matrix G has these four forward entries. Set $K=i(G-G^\dagger)$. Compress the two middle sites by a single color copy embedded by $H_{\rm mid}=(A,B)^T/\sqrt2$ and retain X,Z unchanged, defining H. Under local gauge transformations $g_x$, the matrix H transforms on the left in all site frames and on the right by the inverse of the X,X,Z frames. The compressed transfer $T=H^\dagger GH$, Hermitian matrix $K_c=H^\dagger KH$ and state $[K_c]_+$ all transform by coarse conjugation. The opposite embedding $(C^\dagger,D^\dagger)^T/\sqrt2$ anchors at Z and uses information from the later end. Blind averaging of components without transporting them fails even on a gauge transform of zero field.

For complex representations, the complementary reversed-charge sector is essential. The spectral identity $[K_c]_+-[-K_c]_+=K_c$ holds, where the second matrix is the conjugate of the positive-part matrix for the conjugate representation. Positivity of this pair is a matrix statement. A temporal translation vacuum would require further assumptions.

The endpoint Ward identity for unit-charge link phases follows by differentiating the X-to-Z frame law. With phase shifts $\delta\theta_{yx}=\alpha_y-\alpha_x$ the incident minus outgoing phase derivatives of $(T^2)_{ZX}$ at site j equal $i(\delta_{jZ}-\delta_{jX})(T^2)_{ZX}$. One must differentiate H too. Neutral mixing between charge sectors still requires $(q_i-q_j)M_{ij}=0$. These equalities constrain relative charge and endpoint current. There is no Gauss equation for a dynamical electric field, conserved stress for the external drive, or derivation of absolute charge from these tests.

## The spectral price of a flux

Choose frames setting three transports to the identity. The remaining unitary has the spectrum of the closed holonomy $(CA)^\dagger DB$. Work in one eigenchannel $e^{i\phi}$. The two-step identity is exact in all frames,
$$
(T^2)_{ZX}=CA+DB=(G^2)_{ZX}.
$$
Indeed the incoming column already lies in the retained subspace. This identity also holds for the opposite anchor by applying the same argument to the outgoing row. It need not hold for a one-arm-only embedding.

The two endpoint columns coupling to the middle space in K, up to i, are the columns of
$$
F=\begin{pmatrix}1&-1\\1&-e^{-i\phi}\end{pmatrix}.
$$
Let $c=|\cos(\phi/2)|$. The full K has eigenvalues $\pm s_+,\pm s_-$ with $s_\pm=\sqrt{2\pm2c}$. The compressed matrix has eigenvalues $0,\pm\sqrt{3+\cos\phi}$. The fractional loss $1-\|T\|_F^2/\|G\|_F^2$ is $(1-\cos\phi)/4$. A projection onto *any* one middle vector can retain at most the top eigenvalue of $FF^\dagger$, giving a minimum loss $(1-c)/2$. This bound already lets the optimizer know both incoming and outgoing legs. For a d-dimensional unitary, the top d squared singular values are the d upper branches, so even a color-mixing projection retaining d of 2d modes obeys the channel-averaged bound.

Compare $W_c=[K_c]_+$ with $W_f=H^\dagger[K]_+ H$. The endpoint block of $W_f$ is $(F^\dagger F)^{1/2}/2$, whereas that of $W_c$ has rank one. A unit endpoint combination in the compressed null space therefore misses at least $s_-/2$ variance when the flux is nontrivial. In the weak-field limit this is $|\phi|/4+O(|\phi|^3)$. In fact the corresponding relative Frobenius error is $|\phi|/8+O(\phi^2)$. To see this, the retained middle vector has squared overlaps $(1\pm c)/2$ on the high and low left singular vectors near zero. The discarded endpoint direction contributes $s_-/2$ at first order, the retained middle diagonal and the other endpoint entries in the singular basis differ only at second or higher order, and $\|W_f\|_F\to2$. The off-diagonal endpoint-to-middle block is exactly the same in both states. The effect is specific to this cell and spectral prescription. A separate argument is needed to pass from such cells to extended interacting fields.

|Flux in radians|Leg loss|Optimal loss|Relative state error|
|---:|---:|---:|---:|
|0|0|0|0|
|.05|.0312%|.0156%|.625%|
|.1|.1249%|.0625%|1.2515%|
|.5|3.060%|1.554%|6.420%|
|2π/3|37.5%|25%|33.18%|
|π|50%|50%|44.72%|

The .1-radian case misses the 1% state target while passing the leg test. Both nontrivial SU(3) center elements have the 2π/3 result. A noncentral SU(3) commutator of independent seeded special unitaries gives 27.8% leg loss and 27.5% state error. A complete two-copy basis using $(A,\pm B)^T/\sqrt2$ makes H unitary, so positive projection commutes with the basis change exactly. This doubles retained middle modes and removes the intended compression on that cell. The source anchor is compatible with a forward preparation, but computing the positive part over the whole diamond still uses the future.

## Matched strong-sector rival

Prepare unpolarized fundamental color and interfere the two routes. The destructive-port probability at mean normalized real trace M is $(1-M)/2$. At one fixed area choose a smooth commuting field with phases $(\pi/2,-\pi/2,0)$ and the independent thin center disorder of LAW-0343 with $\sigma A_0=\log3$. The orientation is fixed, and both projected areas scale by r. The two contrasts are
$$
M_{\rm smooth}(r)=(1+2\cos(\pi r/2))/3,\qquad M_{\rm sheet}(r)=3^{-r}.
$$
The two rivals agree at r=1 on M, the unresolved dark probability and *mean* leg loss. Full holonomy data or additional shot correlations can already distinguish them. At $r=1/16$ the expected dark probabilities are .0016051 and .0331795. With 65,536 independent shots for each geometry and a fresh sheet draw per shot, the quadrature standard error is .0007169 and the expected separation is **44.04 combined standard errors**. This is an analytic power estimate, not observed significance. Fixed disorder over shots would require independent patches or a different error calculation. The thin sheet model spends an independent tension and has a linear small-area deficit where a smooth connection gives a quadratic one. Its area law alone does not establish a positive dynamical confining theory or nuclear masses.

All angular, temporal and length standards for the diamond are supplied by the apparatus. Causal comparisons and coherent transports determine the compression. Neither absolute duration nor distance follows from the cell alone, and a fundamental metric with identical records remains compatible.

Run **python -B gauge.py**. The check uses NumPy and SciPy with seeded frame rotations. All entries use the full stated settings, with residuals below 1e−12 displayed as zero in the first table.
