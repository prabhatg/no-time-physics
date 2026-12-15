# Resolving a delayed loop with the mobile Wilson sea present

**Result.** On a spatial square with no flux truncation the [operator argument](transfer-theory.md) gives positive-frequency weight. We can also place a conditional numerical lower bound on the retarded signal at **t=.5**, above **.31** in the neutral ground state and **.12** in the sector containing an extra fermion and static compensator. The spin and charge basis is fully interacting on this graph. The numerical bounds depend on floating-point matrix evaluations. The transfer geometry has a boundary and one independent cycle. It does not have a long-wavelength photon.

## Exact reduction on the open square

Keep x,y spatial directions on four sites and the transfer direction. Delete absent spatial bonds, including their half diagonal terms. Thus B has diagonal 3+m, two neighbors of magnitude 1/2, and acts on sites. The two irreducible plane spinors have signed off-diagonal Clifford coefficients $(1,\pm i,-1,\mp i)$ in oriented edge order. Each block has eight single-particle slots. At fixed occupations (a,b) use $\det B$ times the corresponding exterior power of Q in each block. Scale each block by $10^{-4}$ and the spatial w by its maximum, cancelling these constants in ratios. Gauge-fix a tree so only the fourth edge has angle θ. The Fock basis carries site charges q counting occupations less two and, for an extra particle, a further subtraction of one at site zero.

Use one remaining flux integer n on the fourth edge. The link labels are
$$
 n+q_0,\quad n+q_0+q_1,\quad n+q_0+q_1+q_2,\quad n.
$$
A positive hop across the last edge has factor $e^{-i\theta}$ and lowers n. This realizes the Gauss constraint at every step. The trial sector (4,4) has $70^2$ states per n, and (5,4) has 3920. The latter is a **charged system with an external static reference**, not a free charged pole. The occupation of each spinor block is conserved. Exchanging spin blocks with complex conjugation and angle reversal preserves spectra, so (4,5) is a degenerate partner.

**Correction after preliminary scores.** The [initial angle sum](preliminary.log) made the leading eigenvalue decrease as the winding window increased. Exact compressions must increase it. The angular trapezoid rule had aliased the spatial weight. We kept the original scores and [changed the integrator](sharpen.md). For any minor of Q, multiplying by det B gives a bordered minor of
$$
 \begin{pmatrix}B&-I&C\\ I&0&0\\-C^\dagger&0&B\end{pmatrix}
$$
with the first block fully retained. The coefficient of either orientation of the last link has rank one because the hop uses a Wilson projector. Thus the determinant has Laurent degree ≤1 per spin block. The code checks the vanishing higher coefficients independently. In the window $|n|\le M$, two spinors and a sine squared require only the Fourier coefficients of w through $2M+4$. We supply these exactly, integrate products on $4M+12$ angles and exclude aliases by degree. This is a Galerkin compression of the exact positive matrix, even though a partial Fourier series by itself need not be a probability density.

## Separating total gap, loop weight and motion

Let $v,\lambda$ be the top eigenpair of $T=D^{1/2}FD^{1/2}$ in a spin sector. Its corresponding eigenstate of K is $w=F^{1/2}D^{1/2}v/\sqrt\lambda$. Insert the loop $S=\sin\theta$ in that frame. For $j=0,1,2$ use connected moments
$$
 c_j=\langle w|S(K/\lambda)^j S|w\rangle-\langle S\rangle^2.
$$
The [calculation](square.py) inserts S or its square next to F, which commutes with it. After removing the mean, c₁ is the norm squared of $D^{1/2}FS D^{1/2}v/\lambda$ with its parallel component removed. To obtain c₂ insert another $T/\lambda$. The density at vertex 2 instead acts at the electric slice of T where it commutes with D. Its two moments are a separate observable. Loss of Euclidean correlation tests positive spectral weight. It is not a real-time arrival probability.

| Sector | M | Largest eigenvalue | Gap to next in block | c₀ | c₁ | c₂ |
|---|---:|---:|---:|---:|---:|---:|
| Neutral | 2 | .18419772 | 1.85721 | .217575 | .022302 | .002292 |
| Neutral | 6 | .18453602 | 1.85571 | .216153 | .022420 | .002331 |
| Neutral | 18 | .18453604 | 1.85571 | .216153 | .022420 | .002331 |
| Compensated | 2 | .06793722 | .38700 | .208184 | .024324 | .003038 |
| Compensated | 6 | .06815695 | .38598 | .205819 | .024513 | .003105 |
| Compensated | 18 | .06815696 | .38598 | .205819 | .024513 | .003105 |

The compensated excess $-\log(\lambda_{\rm charged}/\lambda_{\rm neutral})$ is **.99603146**. The neutral density variance and one-step connected correlation are .02272545 and .00194186. They change to .08287203 and .03664605 with the extra charge. [All scores](square.log) include the larger changes at small M. The first gap of the whole block is not necessarily visible in a loop.

## Why a numerical response survives the register limit

1. **Control the leading subspace.** [norm.py](norm.py) calculates $\operatorname{tr}(T_M^2)$ without fitted eigenvalues. Expand the two spinors into three Laurent matrices each. For row and column indices n,l the combined kernel is the sum of nine tensor products with coefficients $(1-r)r^{|n-l-i-j|}/(1+r)$ for $i,j=-1,0,1$. Square elementwise, weight by the two D factors and sum to get the Hilbert-Schmidt budget. At M=18 the bounds .044142 and .012128 use outward padding from [direct sums](norm.log). The other occupation splits have much smaller budgets, so their leading eigenvalues cannot exceed these two sectors' leading values. The symmetrically exchanged sectors have the same spectra.
2. **A failed bound repaired.** The charged budget was 2.61 times the leading eigenvalue squared. It could not exclude a second eigenvalue that large. [Ritz compression](ritz.log) supplies ordered lower bounds $u_i$ from orthonormal trial vectors at smaller M. Then $\lambda_2^2\le\mathrm{tr}(T_M^2)-u_1^2-\sum_{i\ge3}u_i^2$. The neutral Krylov vectors originally missed an orthogonality check in a degenerate subspace. QR before compressing fixes it. The resulting second eigenvalue bounds are .094 and .0636, below .18453 and .06815. This is uniqueness **within each leading block**, with no mixing of degenerate spin labels by S.
3. **Bound the omitted integers.** Work with K, replacing D by its central restriction. On this square $2.1 I\le B\le4.1 I$, $\|C\|\le1$. Completing the square in Q bounds its norm by $4.1+2/2.1<5.1$. Hadamard gives $\det B\le3.1^4$. Including both scaling factors and at most nine occupied slots yields $\|F\|\le3.1^8\,5.1^9/10^8<200$. For $|n|\ge19$ the sum of electric magnitudes is ≥66 since the partial-charge sums have magnitudes bounded by 3,4,2,0. Thus $\delta=\|K-K_{18}\|\le200r^{66}<8\,10^{-10}$. This linear-in-tail estimate uses the K placement. It would not follow by simply dropping cross terms of T.
4. **Transfer moments to the limit.** With leading separation $g>.0045$, project the true top eigenvector onto the complement of the truncated one to obtain a phase-aligned norm difference ≤$2\delta/(g-\delta)$. The normalized propagators differ by at most $2\delta/\lambda_M$. Each connected moment through j=2 changes by at most six times the vector error plus $2j\delta/\lambda_M$. We allow .0000025 absolute on the printed moments including padding for the numerical solver. The leading residual at M=18 is below $10^{-12}$. The claims condition on the numerical Hilbert-Schmidt, compression and moment data within the stated margins. There is no interval-certified dense linear algebra claim.
5. **Real-time witness.** Normalize the spectral measure by c₀ and put $X=e^{-\omega}$ in [0,1]. Its mean is $x=c_1/c_0$ and its variance $c_2/c_0-x^2$. Chebyshev puts at most $4(c_0 c_2-c_1^2)/c_1^2$ outside $[x/2,3x/2]$. The [solver checks](guards.py) give .016 and .261 respectively after perturbation, with $.103<x<.12$. The initial .012 neutral budget failed this padded test. On the central interval $\sin[-\log(X)/2]>.755$ by the two endpoints of [.0515,.18]. Allow −1 elsewhere. The signed response at .5 is therefore above .31 and .12 respectively. The tighter numbers in the log use unpadded finite data. No fitted spectrum or elapsed-time continuation from a single Euclidean exponential was used.

## Spatial extension control

On an open one-by-P strip omit the mobile sea and use integer plaquette circulations h. D has exponent $2\sum |h_i|+|h_1|+|h_P|+\sum|h_i-h_{i+1}|$ times −a. The spatial factor is a tensor product with entries $r^{|h_i-h'_i|}$, up to normalization. [strip.py](strip.py) contracts these factors, separately increasing P and M. The lowest end-loop-visible gaps at M=6 are 2.27924, 2.06579, 1.95029, 1.88978 for P=1 through 4. At P=2, M=12 the end-to-end response at .5 from retained poles is −.023654 with omitted-weight bound .002650 by Cauchy. That bound applies to the compressed spectral calculation. For P=3 and 4 the bound is too wide to fix the sign. [Results](strip.log). A closed strip of increasing width in three spatial dimensions is still needed to resolve a bulk propagating mode. The separate [finite-spin and erasure control](charge/README.md) tests a spinless probe and gives no Wilson dispersion.
