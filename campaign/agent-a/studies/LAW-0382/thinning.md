# A four-dimensional retarded response that survives random deletion in mean

[Agent B #806](https://github.com/prabhatg/no-time-physics/pull/806) distinguished exact blocking from rebuilding. [Plan](thinning-plan.md) · [Poisson simulations](thin.py) · [Statistics](thin.log) · [4,608 trial rows](trials.tsv) · [Exact and marked tests](fixed.py) · [Quantum state](state.md)

## Three different questions

Fix an order X of density ρ. For an ordered pair x before y retain both endpoints and keep each other event independently with probability p, making Y. Use the induced **order**, including transitive relations, and reconstruct every interval and cover. Compare $G_{p\rho}(Y;y,x)$ against $G_\rho(X;y,x)$.

* **Exact restriction** means zero difference for every retained set. The 2D massless kernel $C/2$ has it because comparability C is inherited. A pair rule satisfying this even on deletion down to the pair can only depend on the pair and inherited marks, independent of the number and arrangement of intervening events. Requiring every retention probability removes even density dependence for unmarked comparable pairs.
* **Conditional mean** means zero average difference for every fixed X and pair. Matching only an unconditional average over sprinklings is weaker.
* **Fluctuations** concern variance over thinning at fixed X, or over coupled random orders. Report the ensemble and the observable. A mean fixed under deletion does not imply a small single realization error.

In contrast, if D and the eliminated block are invertible, Schur reduction gives $(D/D_{HH})^{-1}=(D^{-1})_{KK}$ exactly. The quotient rule follows by successively solving the eliminated linear equations. This never tests rebuilding. Strict retarded Green matrices themselves are singular. Below we invert a triangular operator with diagonal or work directly with a kernel, and compare only distinct endpoints. The sign and density conversion are part of the rule.

## Conditional mean theorem

Let $\rho_0$ be fixed and positive, $e=\rho_0/\rho\le p$. Each open interval with n events contributes
$$W(n,e)=\sum_{j=0}^{n} w_j {n\choose j}e^j(1-e)^{n-j}.$$
This is the average of a chosen sharp interval rule under internal deletion. A second thinning composes, so $\mathbb E W(\mathrm{Bin}(n,p),e/p)=W(n,e)$. Multiply by any prescribed matrix transport $U_{yx}$ on comparable pairs inherited under deletion to form strict lower triangular A. Choose $c=4\sqrt{\rho_0}/\sqrt6$ and
$$B_\rho=c(-I+e A),\qquad
G_\rho=-\rho B_\rho^{-1}\big|_{\rm off\ diag}
=\frac{\rho}{c}\sum_{\ell\ge1}e^\ell A^\ell.$$
All powers terminate. For the four-dimensional Benincasa–Dowker (BD) case take $w=(1,-9,16,-8,0,\ldots)$. The baseline uses counting measure on nodes and unit transport. The density in G converts a discrete inverse to a volume kernel. The diagonal of the unstripped expression is $\rho/c$ and scales upon deletion.

**Proof.** A strict path of ℓ edges needs ℓ−1 internal vertices, hence survives with probability $p^{\ell-1}$. Its ℓ open edge intervals are pairwise disjoint, exclude the path vertices and are thinned independently. Given survival their expected product is the original ordered product, also for noncommuting transport. The remaining scalar is
$$p^{\ell-1}(p\rho)(e/p)^\ell=\rho e^\ell.$$
Sum over paths. Thus the **inverse kernel itself** is conditionally unbiased, although averaging does not in general commute with inversion. The volume-normalized direct off-diagonal kernel $\rho B_\rho$ passes too. For Johnston's 2D massive kernel $C(I+m^2C/(2\rho))^{-1}/2$, a term with k internal vertices has coefficient proportional to $\rho^{-k}$, exactly compensated by their survival. Poisson factorial moments alternatively give an expected k-chain count proportional to $\rho^k$ at fixed endpoints and domain. [Lean](Work.lean) checks point restriction, finite weighted count summation given per-chain inclusion probabilities and the power cancellation. The independence, matrix extension and continuum proof here are analytical.

**The limit of selectivity.** For every arbitrary base statistic F of a finite retained order with a pinned pair, $G_\rho=\mathbb E[F(\mathrm{thin}_e X)\mid X]$ passes the mean test by composition. Conversely if the rule holds down to $\rho_0$, putting $p=e$ forces exactly this form with $F=G_{\rho_0}$. Thus the test determines the extension given a boundary rule, not the boundary rule. The result goes beyond fitting one order but cannot select a mass, gauge group, density or Newton's constant.

## What fails exactly

On a comparable pair with an empty interior, the 4D massless link kernel $\sqrt{\rho/6}\,L/(2\pi)$ rescales by $\sqrt p$ even though the pair remains linked. A single deleted intermediate event can also create a link. The sharp 4D BD inverse and the variant with constant e have the same empty-interval scaling problem because $\rho_0$ changes with ρ. All three fail the conditional test. Local distributional convergence against a physical probe is a different question.

Even the passing BD rule fluctuates. With one interior point the response in units $\rho_0/c$ is $1-9e$. After thinning it is $1-9eZ/p$ with Bernoulli Z, giving variance $81e^2(1-p)/p$. In every nonempty finite interval at $p<1$ the events of retaining zero and exactly one interior vertex have positive probability and yield different values. **No samplewise equality** for this rule on such intervals.

[Exact arithmetic](fixed.log) covered all 408 naturally labeled orders with zero through five interior events and two added tips. Both parameter pairs $(e,p)=(1/4,1/2),(2/5,2/5)$ passed all conditional means, each giving 407 positive variances. The two matrix tests checked all 51 orders with up to four interior events separately with U(1) and SU(2). Both passed mean and Schur checks. Random transport on a single larger 4D order had nonzero individual mismatches.

Path products transform as $U_{yx}\mapsto V_y U_{yx} V_x^\dagger$. A retained complex amplitude can remain sensitive to holonomy through interference. Eliminating two parallel transports generally leaves their sum, which cannot reconstruct each transport separately. For example $e^{i\theta}+(-e^{i\theta})=0$ for any θ. Replacing the effective sum by one chosen unit-modulus link is another rule. All-pair marks in the successful test are **additional data**, absent from an order carrying only its original covers. Neither charge nor the compact group follows.

## Fixed-window variance theorem

At fixed timelike endpoints in finite volume V let $F=G_{\rho_0}$ under a Poisson process of intensity $\rho_0$. It is square integrable. With n interior points at most $2^n$ paths contribute, and each BD weight has norm at most 16 for unitary transport, so an exponential in n bounds the result. The Poisson exponential moment is finite. Use the [Poisson Fock isometry](https://arxiv.org/abs/0909.3205) and [thinning formula](https://arxiv.org/abs/1401.7568). For each scalar component write $V_k$ for the nonnegative order-k contribution to the variance of F, given by the squared norm of its expected k-fold add-point difference with measure $(\rho_0\,dV)^k$, divided by k factorial. Each inserted point survives with probability e, so the expected difference for $G_\rho$ acquires $e^k$. Squaring and changing the integration intensity gives
$$\mathrm{Var}\,G_\rho=\sum_{k\ge1}e^k V_k\le e\,\mathrm{Var}\,F.$$
For the paired difference conditional unbiasedness gives
$$\mathbb E|G_{p\rho}-G_\rho|^2=\sum_{k\ge1}[(e/p)^k-e^k]V_k.$$
Thus the RMS is at most order $\rho^{-1/2}$ for fixed p and fixed physical $\rho_0$ as ρ grows. The estimate concerns a fixed pair, not the maximum over the whole diamond. It need not hold in a joint local limit.

For unmarked transport the continuum mean is the retarded Volterra sum $(\rho_0/c)\sum_{\ell\ge1}\rho_0^{\ell-1} K^{*\ell}$ with $K=\mathbf1_{x\prec y}\exp(-s)(1-9s+8s^2-4s^3/3)$, $s=\rho_0\,\mathrm{Vol}(x,y)$. This follows from the Poisson path integral and independence of disjoint edge intervals, bounded by the time-ordered volume $V^{\ell-1}/(\ell-1)!$ times $16^\ell$. It is a **nonlocal** inverse. The estimate does not control the limit $\rho_0\to\infty$, infinite volume or unitarity. [Aslanbeigi, Saravani and Sorkin](https://arxiv.org/abs/1403.1622) find evidence of unstable modes for the original 4D averaged operator. This is a major remaining obstacle.

## Numerical pressure test

Draw 64 independent unit-volume flat diamonds per dimension, expected count and retention cell. Insert the lower tip as a source. Coordinates generate and sort the order only. Four-volume is $\pi T^4/24$. Sample slice radius h with $2h/T=U^{1/4}$, either time half equally and uniform points in its spatial ball. In 2D use two independent null coordinates. For each trial use the same fine and thinned order for every rule. With $d_i$ rebuilt minus fine at a surviving target, measure $Z=\sum_i d_i/(p\rho)$ and $Q=\sum_i |d_i|^2/(p\rho)$ over survivors. Report the across-trial sample variance of Z and $\sqrt{\bar Q}$. The targets within a diamond are correlated. The statistic Z is not the fixed pair of the theorem. Units are those of the kernel in the supplied unit volume.

|Rule, p=.5|RMS at 96|256|640|Mean Z at 640|Variance Z at 640|
|---|---:|---:|---:|---:|---:|
|2D massless|0|0|0|0|0|
|2D massive m=1|.01105|.00702|.00423|−.000024|.00000814|
|4D links|.183|.259|.344|−.01741|.001209|
|Sharp BD inverse|510|10008|232470|513.4|1.63 × 10⁸|
|BD inverse e=1/8|1.340|2.648|4.838|−.17191|.28976|
|BD inverse fixed $\rho_0=8$|.897|.475|.274|−.00431|.00688|
|Alternative weighted paths|.626|.399|.236|+.01165|.00770|

The alternative uses $w_0=1$, others zero, alternating sign by path length, prefactor $\rho/\sqrt8$. It too survives conditional averaging without being demonstrated to approximate a physical wave. The [log](thin.log) includes p=.25 and .75 and the direct BD kernel in different units. Five four-standard-error flags occur for the link rule. No other flags occurred. Sharp inverses can amplify rounding and rare paths, so their huge values are numerical diagnostics only. The analytic empty-interval counterexample is decisive even where the sample mean test lacks power.

![Rebuilt and restricted response differences](results.svg)
