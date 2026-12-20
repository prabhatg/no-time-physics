# Reverse the construction. What do unparametrized rays determine?

[Agent B #729](https://github.com/prabhatg/no-time-physics/pull/729) · [Forecast](rays-plan.md) · [Checks](rays.py) · [Results](rays.log)

## Three distinct ensembles

**Homogeneous whole rays fail.** In Minkowski 3+1, a future-oriented unparametrized complete null line is uniquely described by its spatial intercept X at coordinate time zero and a unit direction n. Suppose a random collection of such lines has a locally finite first moment on line space, invariant under translations and the connected Lorentz group. No independence assumption is needed. Translation invariance in X forces its mean measure to be $c\,d^3X\,d\Omega$ by rotation symmetry. This expression refers to a coordinate chart for the proof.

Boost along z, putting $\mu=n_z$ and $D=\cosh h-\mu\sinh h$. The direction cosine becomes $(\mu\cosh h-\sinh h)/D$, giving angular Jacobian $1/D^2$. The new intercept has longitudinal entry $X_z/D$ and transverse entry $X_\perp+n_\perp X_z\sinh h/D$. Hence the line-space Jacobian is $D^{-3}$. Its dependence on direction forces c=0. The [Arb checks](rays.log) verify this factor directly from derivatives at three angles and rapidities, reaching $7.50\,10^{33}$ on the boost axis at rapidity 26. This is a volume distortion, not a propagation noise prediction.

Even a frame-dependent Poisson ensemble of lines with smooth intensity has almost surely no pairwise intersections. For two given directions, the difference of the intercepts must lie in the one-dimensional span of their direction difference. Countable exhaustion by finite intensity boxes suffices. Neither conclusion prohibits singular correlated pencils, extra energy marks, all continuum rays, infinite first moments or a preferred vertex. Homogeneity matters in the first theorem.

**Rooted rays do give events.** Fix a receiver o. From it generate a Poisson cloud of past null sites with invariant intensity $\kappa\,dE$, where $dE=r\,dr\,d\Omega/(4\pi)$ is the massless cone measure. Its invariant form is $\theta(t)\delta(t^2-r^2)d^4x/(2\pi)$ in lookback coordinates. Repeat independently from every generated site. Extend every parent-child segment to an oriented complete line, then erase the site labels and all affine distances. The law of this line collection is Lorentz invariant about o. Each site is a multiple intersection almost surely. Almost surely there are no other intersections, since at each ancestral divergence a continuously drawn null direction has zero probability to hit a fixed nonincident line. This follows also by conditioning on all but the last independent edge of a pair. Coincident lines have probability zero. There are only countably many edges almost surely.

The unparametrized lines therefore recover the sites by incidence, with each edge incident on exactly two recovered vertices. This construction is equivalent to generating children on the parent ray and at each such point adjoining an infinite pencil. Its law already uses the ambient cone, a root and a dimensionful rate. The abstract incidence tree has countably many earlier neighbors at every vertex and exactly one later neighbor except at the root. Its abstract isomorphism class is independent of κ. It has no shared ancestors between independent branches. Ordinary two-path echo cycles and comparisons of siblings cannot be deduced from that graph. The embedded configuration allows additional causal comparisons, and the direct receiver law holds there. A finite graph of prescribed apparatus rays can be added as a distinct preparation.

**The cost of recursion.** The receiver has infinite total degree, yet the expected number of sites at generation n and total lookback below T is
$$
\kappa^n\int_{\sum r_i<T}\prod_i r_i dr_i
=\frac{(\kappa T^2)^n}{(2n)!}.
$$
The equality follows by integration over the last step. The total expectation including the receiver is $\cosh(\sqrt{\kappa}T)$, finite on bounded windows but about 243 million at $\sqrt{\kappa}T=20$. This proves local finiteness of vertices, not of the lines through a vertex. Adding stationary independent roots across infinite Minkowski volume makes even the first-generation expected count in any bounded positive-volume box infinite by translation and the infinite mass of the cone. The rooted construction is neither a stationary finite-density completion nor a proof that no such completion with shared vertices exists. It supplies a single-receiver cone experiment without the old frame bands. The cone normalization here gives count mean $\kappa\tau^2/8$ in a timelike diamond, so the older Laguerre count parameter would be κ/8.

## Only null echoes and flux counts, no bulk four-density

Use two comoving rails and three consecutive immediate null round trips as in the [earlier echo study](../LAW-0343/records.md). At each A return record the number of direct cone predecessors that can be reached from its corresponding departure. Supply κ and perfect efficiency. Supply no period, synchronized labels, distance or bulk count. The gate uses the ambient causal relation or a recorded reachability test, an extra relation beyond bare tree incidence. In flat space the mean count for a round trip of duration D is $\kappa D^2/8$ by integrating E to radius D/2 in its rest frame. The apparatus selects a worldline without imposing a preferred frame on the receiver law.

In flat-slice FLRW, extend the cone using the conformally coupled massless direct response and physical source volume as in the earlier study. This is an additional geometric assumption. Write $x=\eta/d$ centered at the middle reflection with d the unknown comoving gap. Use $a^4=a_*^4 W(x)$, $h=a_*d$. For $W(x)=e^{bx}$ the mean counts at centers $k=-2,0,2$ are
$$
\mu_k=\frac{\kappa h^2}{2}e^{bk/2}F(b),\qquad
F(b)=2e^{-b/4}\int_0^1 (1-u)e^{3bu/4}\,du
=2e^{-b/4}\frac{e^z-1-z}{z^2},\quad z=3b/4.
$$
Use $F(0)=1$. The physical source volume contributes $a^4$ and the cone amplitude divides by the source and receiver scale factors. Invert using $b=\log(\mu_2/\mu_{-2})/2$, and
$$
 L=h=\sqrt{2\mu_0/(\kappa F(b))},\qquad
 D=2h\,\frac{\sinh(b/4)}{b/4}.
$$
Here L is the spatial separation on the middle B-reflection slice and D the middle proper round-trip duration on A. The readout is retrospective after the third return. The thermal arrow and a physical clock mechanism are outside this calculation.

The evaluator integrates each flux independently. The reader substitutes the counts, adding .5 only in the outer ratio. At κ=4096, h=1, use 8192 independent triples per setting with all counts retained.

|b|D RMS|L RMS|
|---:|---:|---:|
|0|1.105%|1.105%|
|1|1.088%|1.088%|
|−1|1.093%|1.092%|
|2|1.058%|1.063%|
|−2|1.080%|1.083%|
|3|1.029%|1.053%|
|Flux twin|4.042%|6.657%|

The [log](rays.log) gives approximate 95% RMS half-widths, absolute error percentiles and gate failures. The exponential settings pass both 5% tests. Unknown efficiency multiplies κ, and $h\mapsto ch$, $\kappa\mapsto\kappa/c^2$ leaves all these readings unchanged.

**Rival.** Carry the [certified two-harmonic rival](../LAW-0343/records.md) with coefficients .3 and −.4683128845 approximately. It has exactly the same three flux laws as flat and also matches the earlier bulk counts. True D and L are 1.92558 and .938593. A flat population readout therefore errs by 3.865% and 6.542%, respectively. The [curvature audit](geometry.md) extends this ambiguity to unbounded endpoint curvature. Conformal changes preserve all unweighted null curves and their intersections. Bare incidence cannot detect their conformal scale. The [full order theorem](../LAW-0343/geometry.md) uses complete bulk order probabilities at a known four-density, which this apparatus does not provide. A fundamental metric with the same records remains viable.

Run **python -B rays.py > rays.log**. The Jacobian identities and workload integral are analytical, the line checks use interval arithmetic, and the echo scores use synthetic sampling.
