# What compression buys, and what enlarging the slab costs

[Independent forecast](audit-plan.md) · [Small numerical checks](audit.py) · [Results](audit.log) · [Earlier preparation](../LAW-0343/state.md)

**Result.** At fixed slab and launch scales, compressing before taking the positive part gives the continuum **finite-slab** Sorkin–Johnston (SJ) covariance on every bounded Lipschitz family of probes, in probability, including probes that vary inside cells. Trace per retained site can stay bounded. The result does not supply the Minkowski vacuum. For the prior null-cluster law any quantum preparation has mean trace cost at least $T^2/12$ per retained site in a slab of duration T. The obstruction survives arbitrary correlations. These are analytical claims, with finite algebra and quadrature checks below.

## Setting

Use a fixed periodic spatial box with temporal slab $[-T/2,T/2]$ of spacetime volume V. Choose the spatial periods larger than $4D$ so the within-cluster displacements lift uniquely. Take $D\ge T$, a fixed mass and fixed positive pilot calibration from the [two-flight null model](../LAW-0343/kernel.md). Restrict the commutator to active events in the slab, generating all relevant clusters including immigrants before the slab. Pilot marks can be generated from the full parent cluster. Intensity is ρ, expected active count $n=\rho V$, realized count N. Use length units fixed independently of n throughout.

Let $L=i\Delta_N$ in the volume-integrated convention, $A=i\Delta$ the continuum KG commutator on the slab. A deterministic bound $\|L\|\le C$ follows from the direct sum of three-site matrices and the fixed-mass mark bound. One may take $C^2=2(3D^2/4)^2+(3m^2D^4/4)^2\exp[m^2/(4\kappa)]$. The mean commutator identity is
$$
\mathbb E\,f_N^* L g_N=\langle f,A g\rangle,\qquad (f_N)_i=f(x_i)/\sqrt{\rho}.
$$
It holds also for cell indicators, by the cone measure and the bounded role averages. Cauchy–Schwarz and $\mathbb E\|f_N\|^2=\|f\|_2^2$ give $\|A\|\le C$. These arguments require bounded cluster size and weights in this design. They do not establish uniform estimates for a growing mass spectrum, varying D, the earlier global dyadic sampler, or a general order with dependent rows.

Partition the slab into k equal-volume boxes of diameter at most h, independently of the sample and probes. Write P for the continuum orthogonal projection onto piecewise constants. Let H have orthonormal columns proportional to the site indicators of nonempty cells, and R complete the orthogonal basis. In this basis choose
$$
W_N=\begin{pmatrix}
(H^*LH)_++\epsilon I & B\\
B^* & CI/2+R^*LR/2+B^*B/\epsilon
\end{pmatrix},
\qquad B=H^*LR/2 .
$$
The $CI$ term acts only on the unresolved space. This is precisely the earlier Schur prescription with the compressed positive part replacing the supplied vacuum. Conjugation interchanges the positive and negative parts of a purely imaginary Hermitian matrix. Thus $W_N-W_N^T=L$ and the Schur complement gives positivity. This uses the presymplectic algebra, allowing classical variance in central directions. Imposing extra exact field equations on the null space would require another test. If N is positive,
$$
\frac{\mathrm{tr}\,W_N}{N}\le C/2+\frac{k}{N}\left(C+\epsilon+\frac{C^2}{4\epsilon}\right).
$$
The bound is on a trace in the stated normalization, with no Hamiltonian energy interpretation.

## Simultaneous concentration, independent of detector choice

Let S be the unnormalized site-by-cell indicator matrix. Compare $M=(k/n)S^* L S$ with the k-dimensional representation of $PAP$ in normalized cell indicators. They coincide in expectation by the mean identity. The occupancy matrix $J=(k/n)S^* S$ has mean I. Both are sums of independent cluster contributions in a Poisson sum. For each cluster c, $S_c$ has at most three unit rows. Hence
$$
\|M_c\|\le 3Ck/n,\qquad M_c^2\preceq 3 C^2(k/n)^2 S_c^*S_c,
\qquad \mathbb E\sum_c M_c^2\preceq 3C^2(k/n)I.
$$
The same estimates hold for J with C replaced by one. To apply the [bounded Hermitian matrix Bernstein inequality, theorem 6.1](https://users.cms.caltech.edu/~jtropp/papers/Tro11-User-Friendly-FOCM.pdf), first approximate the fixed finite Poisson immigrant process by independent slots, each empty or carrying one independent cluster, with identical total expected count. Centering each slot at most doubles its bound and reduces its matrix second moment. Apply both signs and take the Poisson limit for the open tail event. For $C>0$,
$$
\Pr(\|M-PAP\|>Cu)\le 2k\exp\left[-\frac{nu^2}{k(6+4u)}\right].
$$
Use the same probability for $\|J-I\|>u$. Thus for $k\to\infty$ and $k\log k=o(n)$, both errors are $O_{\Pr}(\delta)$ with $\delta=\sqrt{k\log k/n}$ at fixed C. On $\|J-I\|\le1/2$ all cells are occupied and $H^*LH=J^{-1/2}M J^{-1/2}$ differs from $PAP$ by $O_{\Pr}(\delta)$. Also $N/n\to1$. The same convergence holds without Bernstein if $k=o(\sqrt n)$ by taking traces of the second-moment bounds and using the Frobenius norm. Neither proof treats entries sharing a cluster as independent.

## Positive part and continuum limit

The scalar Lipschitz estimate for positive part need not carry over in operator norm. For self-adjoint X,Y bounded by C, put $u=\|X-Y\|\le C$. The norm integral
$$
|X|=\frac2\pi\int_0^\infty X^2(X^2+t^2I)^{-1}\,dt
$$
holds by spectral calculus. The difference of integrands is bounded by the minimum of $1,u/t,2Cu/t^2$. The first bound follows since both operators are between zero and I. For the second write the integrand as the half sum of $X(X\pm itI)^{-1}$ and apply the resolvent identity. For the third use the same identity on $X^2+t^2I$. Integrating on $[0,u],[u,C],[C,\infty)$ and using $X_+=(X+|X|)/2$ gives an operator error $O(u[1+\log(C/u)])$. At u=0 use continuity.

In spatial Fourier modes the kernel of A is $i\sin(\omega(t-s))/\omega$ with $\omega^2=|\mathbf p|^2+m^2$ and the zero-frequency linear limit. Its time derivative has modulus at most one and the spatial gradient multiplier has norm at most one. Integration in s and Parseval give $\|\nabla_{t,\mathbf x} A f\|_2\le \sqrt2 T\|f\|_2$. The box Poincaré estimate yields $\|(I-P)A\|=O(h)$ and hence $\|A-PAP\|=O(h)$ by self-adjointness. Applying the preceding integral estimate with the compressed matrix embedded on the continuum cells and zero elsewhere gives a positive-part error $O_{\Pr}((h+\delta)\log(e/(h+\delta)))$ for small h,δ at fixed geometry. This step would require additional regularity for a different causal kernel.

For a bounded Lipschitz class with fixed amplitude and slope bounds, approximating a function by its cell averages costs $O(h)$ in continuum norm and $O(h)\sqrt{N/n}$ in sampled norm. The projected coefficients $H^*f_N$ differ from the continuum cell coefficients by $O_{\Pr}(h+\delta)$ because the sampled cell averages of the piecewise constant approximation are multiplied by $J^{1/2}$. The residual $\|R^*f_N\|$ is $O_{\Pr}(h)$. The cross term contributes at most $O_{\Pr}(Ch)$ and the unresolved quadratic form costs at most $O_{\Pr}((C+C^2/(4\epsilon))h^2)$. Altogether
$$
\sup_{f,g}\big|f_N^*W_N g_N-\langle f,A_+g\rangle\big|=
O_{\Pr}\!\left((h+\delta)\log\frac e{h+\delta}+\epsilon+\frac{h^2}{\epsilon}\right).
$$
All estimates are deterministic on the same occupancy and matrix concentration event. No selected detector list enters the state. For a regular four-dimensional mesh choose $k\asymp(n/\log n)^{2/3}$, $h\asymp k^{-1/4}$, $\epsilon\asymp h$ in fixed units. Then $\delta=O(h)$, the error vanishes as $O_{\Pr}(h\log(1/h))$, and $k/(N\epsilon)\to0$ in probability. Powers can be rounded to mesh sizes. The expectation of trace per site, setting the empty sample to zero, stays bounded too. Indeed $\mathrm{Var}\,N\le3n$ by the Poisson cluster second moment, and the exceptional event $N<n/2$ contributes $O((1+\epsilon^{-1})/n)$ using at most N occupied cells.

The unresolved term is real. A two-coordinate commutator with $\Delta_{12}=1$, first coordinate compressed, and probe $(1,h)$ gives variance $\epsilon+h^2(1/2+1/(4\epsilon))$. In [the checks](audit.log), at h=1/64 the choices ε=h, h² and h³ give .01965, .25037 and 16.00013. This witnesses the sharp worst-case leakage in the block argument. It does not assert that the same alignment is attained by a fixed KG probe. An excessively small slack can increase the error.

## Two decisive attacks

**Boundary selection.** At frequency $\omega>0$ the temporal commutator has rank two. Put $c(t)=\cos\omega t$, $s(t)=\sin\omega t$ and $c_0=\|c\|_2$, $s_0=\|s\|_2$. These modes are orthogonal in the centered slab. The positive eigenvalue is $c_0 s_0/\omega$. For real even and odd detectors with nonzero vacuum reading, the SJ-to-vacuum variance ratios are respectively
$$
\frac{s_0}{c_0}=\sqrt{\frac{\omega T-\sin(\omega T)}{\omega T+\sin(\omega T)}},\quad
\frac{c_0}{s_0}.
$$
These follow by projecting onto the normalized cosine and sine directions. Their geometric mean is one. At ω=1,T=1 the ratios are .29341 and 3.40822. At ω=π,T=1 they are both one. A commensurate calibration can therefore hide the boundary entirely. The same even probe supported in $|t|<.45$ has ratios .29341 and .61229 for T=1 and T=2. The independent 96-node matrix calculation agrees with the formulas to the registered tolerance. The mismatch survives the density limit with no change to the tested local commutator. Changing the slab changes the state. This is a global prescription using future information, with no local preparation established.

**Long slabs.** A positive state on the full graph satisfies $V_X+V_Y\ge|G_{YX}|$ from the XY principal minor on every retained adjacent pair, where V denotes the diagonal of the covariance in this formula. The XY pairs are disjoint across clusters, so arbitrary cross-cluster correlations preserve this cost. Conditional on X in the slab the probability of retaining Y is
$$
\int_0^T(1-r/T)2r\,dr/D^2=T^2/(3D^2).
$$
The expected number of X sites is n/3. Multiplying by $3D^2/4$ yields
$$
\frac{\mathbb E\,\mathrm{tr}\,W_N}{\mathbb E N}\ \ge\ \frac{T^2}{12}.
$$
This holds independent of mass and $D\ge T$. The ratio of expectations is the site-weighted mean. At high density the count of retained XY pairs concentrates by Poisson thinning for fixed T,D. In general, summing the minor bound over retained direct pairs of maximum incident degree d costs at most $d\,\mathrm{tr}\,W_N$. Any scheme realizing the exact massless cone as these pairs' mean integrated response on the whole slab therefore pays at least $T^2/(6d)$ per site, since the mean action on the constant positive drive, averaged over receiver time, is $\int_0^T t^2dt/(2T)$. This last bound assumes the normalization of the same sampled commutator. Increasing degree or changing the quadrature normalization changes the cost.

Thus the fixed-frequency large-T convergence of the SJ ratio cannot alone yield a uniform trace budget for this cluster family. The claim concerns trace per site with fixed physical units, not the renormalized vacuum energy. It leaves other states in a fixed slab, smooth switchings and unbounded-degree constructions open. Duration, spacelike separation, partition, physical density and the stationary preparation frame are supplied inputs. The records do not exclude an underlying metric with the same statistics.

Replay with **python -B audit.py**. The script needs NumPy. The conclusions about the continuum and the asymptotic rates are analytical.
