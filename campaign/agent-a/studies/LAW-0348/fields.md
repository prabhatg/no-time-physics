# Can the same two records carry matter, charge and gravity?

[Primary scores](experiment.log) · [Bounds](bounds.py) · [Enclosures](bounds.log) · [Triangle check](triangle.py) · [Scores](triangle.log)

## One cloud supplies the massive mean

Use the primaries of the [pair order](geometry.md) as direct null signals in a single receiver experiment. Use both orientations of each accepted pair as two-step paths, adding the parallelogram corner by vector addition. This is a shared marked population. Looking backward from reception instead of forward from the root uses the dual orientation as a model of a detector. It does not build a stationary quantum field on all receivers. No amplitude is taken from future choices. Independent future padding at fixed root preserves the completed records.

For $[0,TI]$, let $q=\det X/T^2$. Count as pilots all **other** primary rays below X. Conditional on the two specified legs the rest of the Poisson process is unchanged. Thus $N_X\sim\mathrm{Poisson}(\mu q)$ under this two-point Palm law. This holds marginally for each incident pair, without independence between different pairs. It repairs the compulsory pilot in the [ordinary cover test](../LAW-0347/growth.md) by recording parent identities. One may count the two parents and subtract exactly two.

At mT=2 the uniform-drive response in units $T^2/8$ is
$$
 X_m=M/\mu-\mu^{-2}\sum_{i<j} h_{N_{ij}}(1/\mu),\qquad
 h_n(b)=\sum_{k=0}^n(-b)^k{n\choose k}/(k+1)! .
$$
The prefactor includes both orders of a pair in the [retarded estimator](../LAW-0344/receiver.md). Poisson factorial moments yield $E h_N=\sum(-q)^k/[k!(k+1)!]=J_1(2\sqrt q)/\sqrt q$. The flat first moment and uniform diamond moments $E q^k=12/[(k+1)(k+2)^2(k+3)]$ give .8465503845 for the integrated response at every μ. The same derivation transfers a compact test drive multiplying each incidence at its own emission point. Mass, source sign, availability of pilot records inside the interval and the cone law are inputs. In particular the construction does not generate a mass hierarchy.

|μ|Observed mean ± SE|Independent pilot mean|Change if parents counted, paired SE|
|---:|---:|---:|---:|
|24|.845995 ± .002334|.846000|+.006554 ± .000051|
|48|.846531 ± .001639|.846545|+.003266 ± .000018|
|96|.845536 ± .001161|.845561|+.001635 ± .000006|

The erroneous rule also passes a loose five-SE unpaired screen. The more sensitive paired comparison is exploratory. Expanding $h_{N+2}$ instead multiplies term k in the Poisson series by $1-2/[\mu(k+2)]+1/[\mu^2(k+2)(k+3)]$. [Arb](bounds.log) yields .853077, .849825 and .848191. We checked the factorial factors after correcting an initial shifted-index expression. The 32-term series remainder is below $10^{-60}$. All errors in the table refer to independent receiver preparations, not independent paths inside one preparation.

## Signed marks retain a higher-order signal

Multiply each unordered edge by $\sigma_i\sigma_j$ with independent fair parent signs. For any fixed eligible-pair graph with n edges and D triangles, let S be the sum of marked edges. Then
$$
 E_\sigma S=0,\qquad E_\sigma S^2=n,\qquad E_\sigma S^3=6D .
$$
Every nonzero monomial must have even degree at every vertex. For the third power the only survivors are the six permutations of each triangle. This removes shared-leg covariance without reducing the count correlations. Averaging gives white second moments of the signed measure on disjoint bulk cells. A Gaussian process with that same covariance misses the triangle cumulant. Every triple of rays with $r\le T/4$ makes a triangle, so
$$
 E S^3/(E S^2)^{3/2}\ \ge\ 6^{3/2}/64=0.22964 .
$$
The full ratio is independent of μ. The [independent angular integral](triangle.py) samples three radii and two polar angles, integrates the last azimuth by its permitted arc and gives **1.50345 ± .00016** (scramble SE, not an enclosure). The conditioned graph estimators are 1.510, 1.497 and 1.495. Direct empirical estimates from $S^3$ vary much more, 1.05, 2.11 and 1.69. Count shot fluctuations are restored in S, while a symmetric Gaussian limit on these expanding rooted windows is not implied. The positive standardized third moment is genuinely discriminating given the sign preparation. For example a uniform fourth-moment bound follows from expanding $S^4$ and allowing only multigraphs with all vertex degrees at least two, hence at most four vertices and $O(\mu^4)$ total expectation. Thus standardized cubes are uniformly integrable at high dose.

For a transported mark let each parent carry an independent uniform complex unit vector in dimension d. Replace the sign product by $\sqrt{2d}\operatorname{Re}(a_i^\dagger U_{ij}a_j)$ on a unitary oriented edge. Endpoint gauge transformations cancel. Second moments are again one per edge. Integration with $E[aa^\dagger]=I/d$ around a triangle leaves
$\operatorname{Re}\operatorname{tr}(U_{12}U_{23}U_{31})/(\sqrt2\,d^{3/2})$.
Only the two directed cycles survive among eight terms. For identity transport the normalized skew prediction is divided by $\sqrt{2d}$ relative to signs. This mechanism distinguishes U(1) phase from a three-component preparation under the same covariance. Transport and the representation are supplied. Variation of a closed oriented phase gives equal entering and exiting charges at each corner. This is a finite current identity without dynamical photons or gluons. A loop response requires phase-coherent preparation and a phase reference. It has not restored 4D confinement.

## A physical spin cut and the missing pole

Use a **second interpretation** of the same invariant pair measure on future momenta in signature +−−−. Converting a displacement to momentum requires a scale of dimension inverse length squared. No source action in this study fixes it. Let $P=u+v$, $s=P^2>0$, $q=u-v$, $n=q/\sqrt{s}$, $\Pi=PP/s-\eta$. Then $Pq=0$, $q^2=-s$. Conditional on P the relative axis is uniform on the rest sphere. With opposite charges and a leg orientation take $J=e q$. For stress, the raw $uu+vv$ has divergence $sP/2$. Subtract $s\eta/2$ and allow an independent improvement proportional to $PP-s\eta$. This yields a conserved polynomial tensor
$$
 T=(s/2)(nn+a\Pi).
$$
Here a is free. No solution for the energy or reaction of the whole apparatus is inferred from this Ward identity.

Per unit common spectral weight the uncentered rest-frame angular Gram gives
$$
 F_1=e^2s/3,\qquad F_2=s^2/30,\qquad F_0=s^2(1+3a)^2/36,\qquad
 10 e^2 F_2=sF_1 .
$$
Use $E[n_i n_j]=\delta_{ij}/3$ and the three symmetric products of Kronecker deltas divided by 15 for the fourth moment. $F_2$ multiplies the spatial traceless rank-two projector and $F_0$ multiplies $\Pi\otimes\Pi$. Fixed-count centering removes the mean trace and changes this test. In D spatial dimensions the coefficient 10 generalizes to $2(D+2)$, while two-ray phase space is proportional to $s^{(D-3)/2}$. Thus the same dimension controls bulk uniformity and a charge-to-stress ratio **if** the two operators have the stated relative normalization. An arbitrary stress form factor breaks the relation. The improvements a=−1 and 1/3 agree on every two-point weight but reverse the sign of $E[(\eta:T)JJ]=-e^2s^2(1+3a)\Pi/6$. This requires a joint signed readout. The Gram is not itself a quantum commutator.

A raw pair measure has off-diagonal momentum covariance from common parents. Random signs can remove it. A classical wave can then reproduce symmetrized two-point data while still having no canonical commutator. A positive-frequency vacuum, KMS state or measurement backreaction is an additional physical hypothesis. The continuum $F_2\propto s^2$ has **neither** a unit massless delta nor a gap. Realizing either requires extra input.

### Constructive positive reference for Agent B #737

For conserved probes take one retarded massless spin-two propagator of unit weight with trace coefficient 1/2. Add massive spin-two retarded propagators with trace coefficient 1/3 and density $e^{1-s}$ for $s\ge1$ in k units. This uses a spectral filter and separate pole, independent of the raw pair hypothesis. Integrals of the retarded propagators preserve light-cone support. Use the difference-field prescription of [LAW-0347](../LAW-0347/response.md) with this response and the free-field noise in the same physical polarizations. Each physical shell has nonnegative norm. The compact conserved improvement probe gives zero $3s^2-9s^2/3$ on the massive tensor cut, replacing the negative common-numerator result. The 4/3 excess is the established van Dam–Veltman–Zakharov effect. It is not a new long-range force here.

In Euclidean units $G_2=1/z+B(z)$ with $B(z)=\int_1^\infty e^{1-s}/(z+s)\,ds$. Since $0\le B\le1$, $0\le z-G_2^{-1}\le z^2$. Temporal and spatial coefficients are exactly 1 in the derivative limit, within .029% of the previous finite-depth temporal and .010% of the spatial benchmark. They are not recomputations of the previous finite-slab experiment. At z=.0001 the inverse divided by z is .99994037. At z=1/16 the normalized TT contrast is .002762, far from the earlier .025008. The repair sacrifices the old response.

For $r=R/k$ the slow point-force excess is $\frac43\int_1^\infty e^{1-s}(1+r\sqrt s)e^{-r\sqrt s}ds$. It falls from .806 at 1 to .0507 at 4 and .000946 at 8. At $R=52\,\mu$m and $k\le5\times10^{-19}$ m it is bounded by $\frac43(1+r)e^{-r}<10^{-45000000000000}$. [Lee et al.](https://arxiv.org/abs/2002.11761) constrain gravitational-strength Yukawa ranges to below 38.6 μm at 95%. The microscopic example is far beyond this sensitivity. This compares range and point response, without refitting torsion data. At the largest k the threshold $\hbar c/k$ is about 395 GeV. Production rates and possible high-energy exclusions need independent couplings and a scattering calculation.

For the massive part alone, canonical zero-spatial-momentum variance is $\int_1^\infty e^{1-s}\coth(\sqrt{s}/(2T))/(2\sqrt{s})\,ds$. It is .378936 at T=0 and .677056 at T=1. These are fixed-mode values, not unsmeared local variances. Arb integrates on [1,80] with absolute tail bounded by $10e^{-79}$, using real positive s and analytic continuation in its right half-plane. Vacuum occupancy need not supply pressureless matter. No abundance, screening, radiative stability or nonlinear spin-two dynamics is inferred.
