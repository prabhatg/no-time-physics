# Actual fields on the same orders

[Design after review #723](link-plan.md) · [C++](fields.cpp) · [Statistics](fields.py) · [Raw data](fields.dat) · [Intervals](fields.log)

A detector reading $\phi$ is distinct from testing its equation. For the localized unit shell of [link.md](link.md) we evaluate two field predictions on each order, with no adjustable gains.

* Link propagation sums the unit source over actual empty-interval predecessors, times $\ell^2/(2\pi\sqrt6)$. Its exact expectation and shared-blocker variance bounds are independent of the simulator. The readout uses a supplied density and detector with no adjustable k.
* Minimal causal inversion solves $\phi=k^2 J/\beta+C\phi$ in chronological order, $\beta=4/\sqrt6$. C is the strict pair matrix of [the weak test](weak.md). A control retains only one edge from the source. The inverse adds one common length k. The isolated point operator and the smooth work integral have different units or target signals and cannot be ranked by this same relative field error.

Data columns are density in L units, draw, total Poisson count, active source count, links from source, link field, k/L, full inverse, single-edge field, largest scaled local substitution residual. We sampled the entire past v≤2, discarded u>.25 (outside every possible causal chain from the source to the detector), then propagated only forward-reachable events. Any intermediate point of such an edge is also reachable. Explicit scans in the first two realizations per density check ranks. All 576 orders enter, with no missing or empty-source trials. The C++ standard library random generator also fixes the sample. Run on the pinned platform for exact replication.

|Density|Link mean|Predicted link mean|Link SD / mean|Full inverse SD / absolute mean at k=.4|At k=.25|At k=ℓ|
|---:|---:|---:|---:|---:|---:|---:|
|256|.08873|.08535|.293|2.40|43.97|43.97|
|1024|.09070|.08962|.196|1.21|2.67|1197|
|4096|.08941|.09166|.162|.694|1.37|15.01|

Sample means near zero make some ratios unreliable. At 4096 the bare inverse has SD 286 [247,328] and mean 19.06 [−19.53,62.26]. Single-edge SD is 1.086 there. The corresponding link SD is .01450 [.01231,.01678], versus .13502 [.119,.151] for the k=.25 inverse. Intervals are nominal 95% bootstrap intervals with 2000 draws. All finite-run settings miss the precision gate. The mean link residuals at the two endpoints are about +1.8 and −2.2 sample standard errors. The calibration was held unchanged.

## Dependence on scales

With L=1 in box units, $n=(L/\ell)^4$, $h=k/L$, $b=a/L$, the [direct link bound](link.md) yields relative noise asymptotic to $\sqrt{8/(\pi\sqrt6)}\,(\ell/L)b^{-3/2}$ in the narrow-source regime. It gives the finite laboratory upper bounds as well.

Here is a separate analytical result for the **actual triangular inverse**, for fixed positive h and b. Denote by F the unit-density continuum solution in dimensionless coordinates after restoring the factor $h^2/\beta$ on the input. Set
$$
(C_\lambda f)(x)=h^{-4}\int_{y\prec x}\lambda(y)W\left(h^{-4}\int_{I(y,x)}\lambda\right) f(y)\,dy,\qquad
F_\lambda=(I-C_\lambda)^{-1}(h^2 J/\beta).
$$
Use the same W as in weak.md. Write $F=F_1$ and $Q(z)=\delta F_\lambda(0)/\delta\lambda(z)$ at one. The two terms in the derivative of C are a source-end factor and the change of the interval weight. Explicitly with $d_{xy}=V_{xy}/h^4$,
$$
Q(z)=\left[(I-C_1)^{-1}B_z\right](0),\quad
B_z(x)=h^{-4}1_{z\prec x}W(d_{xz})F(z)
+h^{-8}\int_{y\prec z\prec x} W'(d_{xy})F(y)\,dy .
$$
Then for the random field $\Phi$ in L-squared units,
$$
\mathbb E\Phi=F(0),\qquad
\operatorname{Var}\Phi=n^{-1}\int Q^2\,dz+O_{h,b}(n^{-2}).
$$
For nonzero mean the relative SD therefore has leading scale $(\ell/L)^2\|Q\|_2/|F(0)|$. This coefficient is an integral function of both ratios, **without a bound uniform as h tends to zero**.

**Proof.** The disjoint-chain argument of [pole.md](pole.md) applies to intensity $n\lambda$ with the kernel parameters frozen. Differentiating the Poisson expectation in a bounded intensity direction inserts one point, hence $n\mathbb E D_z\Phi=Q(z)$ almost everywhere. The finite-volume exponential majorant below also justifies differentiation. The projection variance is then exact. Apply the twice-iterated inequality of [chaos.md](chaos.md) to the remaining centered part. Conditional on N sites in the hull, each chain of j edges has weight bounded by $(B/n)^j$ apart from the fixed source prefactor. An extra interior point contributes one additional factor at most $B/n$ by the binomial forward difference bound, including two insertions in one edge. If r of two inserted sites are chain vertices, the number of chains is at most a fixed constant times $\binom N{j-r}$, since causal ordering fixes their positions. For the others at most $(j+1)^2$ choices of disturbed edges are needed. Thus the second difference is bounded by $C_h n^{-2}(1+N/n)^2\exp(B_h N/n)$ by summing the three possibilities. The square has expectation $O_h(n^{-4})$ by the Poisson exponential moment. This proves the remainder estimate. Finally Q has a jump at the outer source edge v=1+b on an open patch of small positive u. The delta source term in F jumps by $h^2/\beta$. The strict resolvent kernel multiplying F(z) there tends to $h^{-4}$ as u tends to zero, by vanishing interval volume. The remaining integrals depend continuously on z by dominated convergence on the finite cone. Thus the leading coefficient is nonzero. If the mean vanishes only the absolute variance statement applies.

At fixed h this beats the link noise exponent, but the constants may be enormous and the mean itself has an [unstable pole](pole.md). Nothing here passes the $10^{-3}$ laboratory test for the full inverse. A precision estimate at a particular delayed pulse would require the two actual numbers $F(0)$ and $\|Q\|_2$ plus control of the higher terms at that scale. Conversely a quiet positive shell cannot test phase cancellation of a signed source.
