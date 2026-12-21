# Removing the physical smoothing scale

[Fixed-scale result](resolution.md) · [Simulation](wave.py) · [Independent normalization checks](state.log)

## Statement and conventions

Take a fixed bounded open causal diamond D of tip duration T in 3+1 Minkowski space. Use Lebesgue volume and speed one. Let $X_\rho$ be Poisson of density $\rho$, $s\le\rho$, $e=s/\rho$, $c=1/(2\pi\sqrt6)$. Let $C_{xy}=1$ for y strictly before x and zero otherwise. Let $n_{xy}=(C^2)_{xy}$ and define the matrix acting on sampled fields by

$$
G_{\rho,s}(x,y)=\frac{c\sqrt s}{\rho} C_{xy}(1-e)^{n_{xy}},\qquad
B_{\rho,s}=G_{\rho,s}(I+m^2G_{\rho,s})^{-1}.
$$

Use $0^0=1$. The matrix includes the volume weight. The physical kernel is ρ times the matrix. The choice at $\rho=s$ is Johnston's link rule. The dynamics solve $u=G(f-m^2u)$, one triangular solve. No future boundary is needed to send a signal. The state additionally uses the entire diamond.

Write $J_\rho f$ for sampling a fixed deterministic $L^2(D)$ representative and $\|v\|_\rho^2=\sum |v_i|^2/\rho$. Almost everywhere equivalence suffices by Poisson sampling. Write $G$ for the continuum retarded massless Green operator on D, with zero incoming field. Its kernel is $\theta(t)\delta(t^2-r^2)/(2\pi)$. Define $B=G(I+m^2G)^{-1}$, $H=i(B-B^*)$, $W=H_+$ and their corresponding sampled operators. The continuum Volterra powers have norm at most $T^{2j}/(2j)!$ by iteration of the spherical integral and the Schur test. All masses below are fixed, finite and real.

**Analytical result.** Whenever $s\to\infty$ with $\rho\ge s$, for every fixed $f\in L^2(D)$,

$$
\mathbb E\|A_{\rho,s}J_\rho f-J_\rho Af\|_\rho^2\longrightarrow0
\qquad(A=B,B^*,H,W).
$$

This includes $e=1$ throughout and arbitrarily small e. The same conclusion for W holds using the density-weighted lift of sharp SJ instead of forming the positive part at the fine density. Smeared readings converge in $L^1$ by Cauchy and the Poisson law of large numbers for integrable products. It makes no assertion about moving probes, infinite time, interacting vacua or operator norm convergence. This is a different limit from the inverse of the sharp BD equation. That instability remains.

## Proof for the sharp matrix

Abbreviate $G_{s,s}=G_s$. Start with continuous bounded data on the closed diamond. The Poisson insertion formula (Mecke) converts sums over distinct sites into integrals with those sites inserted and a factor s per integration. At each edge of a fixed strict path the open interval must be empty. Convexity in the causal sense puts it inside D. Consecutive intervals on a path have disjoint interiors. Its expected weight after insertion is the product of
$c\sqrt{s}\exp[-s\pi(t^2-r^2)^2/24]$
on causal edges of displacement $(t,r\mathbf n)$, with ordinary volume per integrated vertex. Use $u=\sqrt{s}(t^2-r^2)$. At fixed t, $\sqrt{s}\,r^2|dr|=r\,du/2$. The limiting factor is
$c\,t\int_0^\infty e^{-\pi u^2/24}du/2=t/(4\pi)$
per unit solid angle. This gives the continuum path integral by domination for each fixed number j of edges. Boundary hits have measure zero with an integrated starting point. It also gives the mixed term with the continuum target in the squared error.

For the second moment insert the common observation site as well. Two paths of j edges may share $\ell$ further vertices, leaving $h=2j-\ell$ distinct nonroot sites. Label them by global decreasing time, recording which path or both visit each. At most $3^h$ words occur. Forced blockers only reduce joint survival. Each spacetime point is in at most two open edge intervals, so joint survival is bounded by $\exp(-s\sum V_{\rm edge}/2)$. Choose one incoming edge toward each new site. These h edges form a rooted tree. The remaining $\ell$ factors cost $(c/\sqrt s)^\ell$ after the Mecke weights are allocated. For a retained edge at fixed times, the spatial integral with half exponent is at most $\sqrt2\,T$ by the radial substitution above.

Integrate the starting point also. Bound the endpoint product by the average of the two squared values. Pin the vertex carrying that square, integrate the spatial tree from the other leaves inward, and integrate the other h time coordinates. With the pinned time fixed, deleting it from the total ordering gives the upper bound $T^h/h!$. Therefore

$$
\mathbb E\|G_s^j J_s f\|_s^2
\le \|f\|_2^2
\sum_{\ell=0}^j(c/\sqrt s)^\ell
\frac{(3\sqrt2 T^2)^{2j-\ell}}{(2j-\ell)!}.
$$

For fixed j every shared-vertex term vanishes. For $\ell=0$ the two sets of coordinates admit the radial substitutions independently. It remains to justify factorization, since the two void conditions may overlap.

In the null limit distinct segments on the two paths almost surely miss one another except at the root. To see this, condition on one polygon and on the preceding vertices of the second. From a starting site off that polygon, directions toward any of its segments occupy zero solid angle. At the common start exclude the single coincident direction and the zero-area directions toward later segments. Induct through the finite path. The causal intervals shrink to those compact segments by continuity of causal order and uniqueness of the null segment. Thus there are eventually no inserted blockers and disjoint limiting segments give no intersection. For two first edges from the common root use past-directed coordinates $(b,\mathbf z)$ on their overlap. Then
$b-\mathbf n\cdot\mathbf z\le t-r$ and
$b-\mathbf n'\cdot\mathbf z\le t'-r'$.
As $|\mathbf z|\le b$,

$$
b\le\frac{(t-r)+(t'-r')}{2-|\mathbf n+\mathbf n'|}=O(s^{-1/2})
$$

at fixed positive times, fixed u's and distinct directions. Overlap has volume $O(s^{-2})$. Its exponent correction vanishes. The half-exponent bound gives an integrable majorant even for nearly parallel directions. This proves convergence of the second moment to the continuum square, completing the fixed-power proof.

The factorial bound extends convergence by density to all fixed $L^2$ sources, using $\mathbb E\|J_s f\|_s^2=\|f\|_2^2$. In fixed units take $s\ge1$. Square roots of the bound are summable even after multiplying by $|m|^{2j-2}$, since $h\ge j$ and all numerator factors grow at most exponentially times a polynomial. Thus the mass series may be truncated uniformly in mean square, then the cutoff removed. Reverse the order for the advanced operator. The same bounded path argument allows a fixed smooth unitary matrix transport on each segment, with the limiting ordered products. A prescribed transport need not solve the curved or gauged wave equation.

## Refinement and the positive part

For a random Bernoulli e restriction P to a base sample at density s, use the operator lift
$\mathcal L A=e^{-1}\mathbb E[P^* A_s P\mid X_\rho]$.
This has one fewer inverse power of e than the physical kernel convention of [0382](../LAW-0382/state.md). For each path, conditional on output retention, all j further sites are retained with probability $e^j$. Open edge intervals are disjoint and avoid the path. Their survival weights supply precisely the factors $(1-e)^n$. Thus $\mathcal L B=B_{\rho,s}$, also for the adjoint. At each output, the lifted error is the conditional average of the base error given retention. Jensen and integration bound its expected squared norm by the sharp error. This transfers the sharp proof for B, its adjoint and H. It also works for the weighted W once sharp W is proved.

For self-adjoint H the resolvent at either $z=\pm i$ has norm at most one. For $g=(H-z)^{-1}f$ the sampled resolvent error is $(H_{\rho,s}-z)^{-1}(J_\rho H g-H_{\rho,s}J_\rho g)$. Thus it vanishes in mean square. Products work by telescoping with bounded resolvents. Uniform approximation on the one-point compactification of the real line gives sampled convergence for every continuous function vanishing at infinity, by Stone–Weierstrass. Choose a continuous compact cutoff χ between zero and one, equal to one on the bounded continuum spectrum. The discarded positive part on sampled f has norm bounded by
$\|(1-\chi(H_{\rho,s}))H_{\rho,s}J_\rho f\|_\rho$.
Replace the last two factors by $J_\rho Hf$ with vanishing cost. The remainder vanishes by the bounded calculus applied to Hf. The retained function $\chi(x)x_+$ has compact support. This proves the assertion for W without any uniform bound on random matrices or an eigenvalue gap.

## Why point fluctuations still grow

For the sharp real massless law let L be the count of directed links, N the event count. Then $cL/s^{3/2}\to I=\langle 1,G1\rangle>0$ in $L^1$ and $\mathrm{tr}\,H_s^2=2c^2L/s$. We show $\mathbb E\,\mathrm{tr}\,H_s^4=O(1)$. The same bound applies to $\mathbb E\|G_s\|_{S_4}^4$ where $S_p$ denotes a Schatten norm, since absolute closed walks of length four dominate both sums.

For four different vertices use the quarter-exponent void bound with edges
$h(x,z)=c\sqrt s\,1_{\rm causal}\exp(-sV_{xz}/4)$ in either orientation. The cycle integral is the integral over x,y of the square of $\int h(x,z)h(z,y)dz$. For nonzero spatial separation R of x and y use bipolar radii r,q centered at x,y. The spatial measure is $2\pi rq\,dr\,dq/R$. Each radial integral of $r c\sqrt s\exp[-s\pi(\Delta t^2-r^2)^2/96]$ from zero to $|\Delta t|$ is at most $c\sqrt6$. Thus convolution is at most $12\pi c^2 T/R$, square integrable for three spatial dimensions on a bounded domain. For three vertices the repeated vertex must be opposite itself, yielding two doubled edges. Their integrals are $O(\sqrt s)$ each by the same radial substitution and the Mecke factor costs $s^{-1}$. For two vertices the cost is $s^{-2}$ times an integral of $h^4=O(s^{3/2})$ after integration. Adjacent repetitions contribute zero.

Real antisymmetry pairs the eigenvalues of H. Interpolation and Cauchy give

$$
\frac{(\mathrm{tr}\,H_s^2)^{3/2}}{2\sqrt{\mathrm{tr}\,H_s^4}}
\le \mathrm{tr}\, W_s \le
\frac{\sqrt{N\,\mathrm{tr}\,H_s^2}}2
$$

when nonzero. Hence $\mathrm{tr}\,W_s=\Theta_p(s^{3/4})$, meaning bounded above and away from zero in probability after rescaling, by the second moment asymptotic and Markov's inequality. The same order holds in expectation by Cauchy and a fixed-probability lower event. The mean physical site variance $s\,\mathrm{tr}\,W_s/N$ grows as $s^{3/4}$ in probability, while the diagonal contribution to the constant smeared reading $\mathrm{tr}\,W_s/s$ falls as $s^{-1/4}$. These are ensemble scaling statements, with no assertion of a universal coefficient or individual-site lower bound.

**Extension to fixed m in probability.** The previous fourth-moment bound gives $\|G_s\|_{S_4}=O_p(1)$, hence $\|G_s^2\|_{S_2}=O_p(1)$. Set $A=m^4G_s^2$. The singular values $d_i$ of $I-A$ have product one by triangularity and $\sum_i(d_i^2-1-2\log d_i)=\|A\|_{S_2}^2$ because the trace of A vanishes. Each summand is nonnegative and diverges at zero. Thus $\|(I-A)^{-1}\|=O_p(1)$. Factor $(I+m^2G_s)^{-1}=(I-m^2G_s)(I-A)^{-1}$. The correction $B_s-G_s$ is bounded in probability in $S_2$. The leading $S_2$ growth and bounded $S_4$ persist for H, giving the same trace orders in probability. This argument gives no uniform expectation bound for the massive correction.

Neither divergence nor positivity of a finite matrix establishes a renormalized stress tensor. The [finite-density spectral test](experiment.md) imposes a separate physical condition.
