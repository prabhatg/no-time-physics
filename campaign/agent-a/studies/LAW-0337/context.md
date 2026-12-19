# Independent comparison for review 714

## What the layer construction adds

[Benincasa and Dowker, Eqs. 7–9](https://arxiv.org/pdf/1001.2725) already give intermediate-scale smearing in four dimensions. [Dowker and Glaser](https://arxiv.org/pdf/1305.2588) extend the prescription to other dimensions. [Aslanbeigi, Saravani and Sorkin, Eqs. 3.14 and App. D](https://arxiv.org/pdf/1403.1622) supply both the generalized layer family and a damping prescription for that family. [Belenchia, §3.5](https://arxiv.org/pdf/1510.04665) obtains the universal curvature coupling $-R/2$ under continuum assumptions. None of this establishes that the inverse of a finite-slab mean Hessian is a physical propagator.

In [LAW-0336 conventions](../LAW-0336/moments.md), write $Q(p)=\sum_n v_n(p)_n/n!$ and $M(p)=\Gamma(p)Q(p)$. The standard four-dimensional conditions reduce to zeros at $1/2,1,3/2$, normalization $Q'(3/2)=-2/3$ and isolated-element weight $3Q'(1)$. The 192 coefficients lie **inside** the generalized family. The specific choices worth testing here are the extra constraints $Q(2)=Q'(2)=Q(5/2)=0$, the least squared norm solution and the correlated response of several polarizations. I found no priority proof for this combination.

### A competing action with comparable cost

Take the original $v=(1,-9,16,-8)$ and thinning fraction $0<e\le1$. At fixed microscopic density absorb the change in inverse squared length into the weights. The isolated coefficient is $\sqrt e$ and the pair weights are

$$
w_n=e^{3/2}\sum_{j=0}^{\min(n,3)}v_j {n\choose j}e^j(1-e)^{n-j}.
$$

A Poisson interval count of mean $z$ thinned independently has mean $ez$ and remains Poisson. Thus $W_e(z)=e^{3/2}W(ez)$, where $W$ is the Poisson mean of the original pair weight. By change of variables $M_e(p)=e^{3/2-p}M(p)$. This preserves the Newton derivative at $3/2$ but gives $M_e(2)=-1/\sqrt e$. **No positive normalized mixture of these original smearing scales can remove the leading pole at two.** Signed combinations and smearing of already generalized kernels evade that argument.

Conversely ordinary smearing easily competes on the single-pair cost. Counting the overlap $l$ of two subsets of size $j,k$ and summing over $n$ gives

$$
\sum_{n\ge0} w_n^2 =
\sum_{j,k=0}^3 v_jv_k\sum_{l=0}^{\min(j,k)}
{j+k-l\choose j}{j\choose l}
\frac{e^{3+j+k}(1-e)^{j+k-2l}}{[e(2-e)]^{j+k-l+1}}.
$$

At $e=4/5$ this is $121220/2187=55.43$ rounded, below the [192-layer cost 57.12](../LAW-0336/reserve.log). At $1/2$ it is $6916/2187=3.16$. This comparison is analytic and retrospective. To test variance superiority, compare the same realizations at comparable bias, including the change of effective density. The [eight-host SD ratio](../LAW-0336/hosts.log) compares with the unsmeared action only. [Fluctuations and Correlations in Causal Set Theory, §5](https://arxiv.org/pdf/2407.03395) explains why interval covariances matter. [Boguñá and Krioukov](https://arxiv.org/abs/2506.18745) use a different local construction with timelike and spacelike distances. Its field convergence tests do not measure action variance.

## Which two-dimensional prediction is legitimate?

[Glaser, O'Connor and Surya, Eqs. 17–18](https://arxiv.org/pdf/1706.06432) give the finite-size peak fit used in [phase-plan.md](phase-plan.md). Multiplying by $N\epsilon^2$ gives $1.66+(4.09/\epsilon-27.77)/N$ to the retained order. A fit to Gibbs ensembles supplies neither a Euclidean matter operator nor a Wick rotation of a causal diamond.

For positive Euclidean $\Delta=-\nabla^2$ the [Polyakov term, Codello Eq. 16](https://arxiv.org/pdf/1004.2171) in $\Gamma=-\log Z$ is $-c\int\sqrt g\, R\Delta^{-1}R/(96\pi)$. On a flat reference torus at fixed area, project out the constant mode. With $g=\exp(2\sigma)\delta$ one has $R=2\Delta_g\sigma$. Thus the Weyl contribution to $\log Z$ is $+c\int|\nabla\sigma|^2/(24\pi)$. The coefficient of amplitude squared for a cosine is $cq^2/(48\pi)$ per reference area. For the [chosen unit-square mode](induce-plan.md), $\int|\nabla(\sin 2\pi u\sin 2\pi v)|^2=2\pi^2$, verifying $+c\pi x^2/12$. This is an imposed one-mode benchmark. A discontinuous cell reconstruction would have divergent gradient cost without smoothing. Susceptibility also depends on the order measure and all omitted modes.

A retarded matrix with constant diagonal $d$ has determinant $d^N$ in any topological sorting. Adding phases only below the diagonal leaves it unchanged. Its Hermitian square gives $|d|^{2N}$ and a strictly retarded matrix is singular. A real quadratic form uses the symmetric part, whose positivity needs a separate check. A pinned graph Laplacian defines yet another measure. These facts preclude extracting the Polyakov response from that triangular determinant alone.

For pure Maxwell on a smooth closed oriented two-surface, every nonzero scalar mode supplies two one-form modes by $d$ and $*d$. The ghost and gauge oscillators cancel exactly, $\det'\Delta_0/(\det'\Delta_1)^{1/2}=1$. [Donnelly and Wall, §§IV–V](https://arxiv.org/pdf/1206.5831) discuss zero modes and flux sectors. There is no automatic $+1$ in local central charge. Boundaries, interactions and charged matter require a separate calculation. A cycle-count factor varying across cover graphs can change the ensemble at fixed $N$ without representing a continuum Maxwell anomaly.
