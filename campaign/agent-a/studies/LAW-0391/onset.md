# How many bins defeat N massive poles?

[0390 rival](../LAW-0390/measurements.md) · [Constructive examples](edge.py) · [Resolution table](edge.log)

**Result.** For the positive N-pole class sharing the band gap, exactly $2N+1$ ordered, disjoint, positive-width top-hat bins suffice and in general are necessary if no other moment or total-weight calibrations are imposed. Count only the massive poles. One additional below-edge control suffices even if masses below the gap are allowed. No finite N-independent plan identifies a continuum.

Assume a unit massless reference, the identical nonsingular pair conversion of 0390 with known normalization and a calibrated linear readout of the cut, no unknown form factor, line shape, resolution tails or background. Use $S=(E_{\rm cm}L/\hbar c)^2$, $a=.25$. Below S=1, two massive legs in the same-gap class cannot open. Write
$$X=I-1,\quad F(S)=SX(S)/2=\int(S-s)_+\,d\nu(s),\qquad
F''(S)=\rho(S)=\frac{2\sqrt{(S-a)(2.25-S)}}{3\pi S}>0.$$
At a the continuum opens with exponent 5/2, a single edge pole with exponent one. For N positive atoms $F_N$ is continuous piecewise affine. Before its first knot $F-F_N>0$. Each of the at most N remaining pieces admits at most two zeros by strict convexity. If two continuous X curves have equal weighted means in a bin with positive interior weights, they have an interior crossing unless identical throughout it, which is impossible. Thus $2N+1$ such bins exclude every same-gap rival.

## Why the count is sharp

For ordered point samples in pairs, take the secant through each pair of F values. Successive slopes strictly increase. Each adjacent intersection lies in the intervening gap by strict convexity. The first secant meets zero after a and before the first sample. The maximum of zero and the N lines is a sum of N positive hinges. For a narrow bin [l,h] the effective affine sample is at the logarithmic mean $x=(h-l)/\log(h/l)$ with ordinate $x\bar X/2$. Intersections remain in the gaps by continuity. [The evaluator](edge.py) demonstrates N=1,2,5 at positive widths to error below $10^{-40}$.

The general finite-width necessity follows from positive quadrature. Here are details because ordinary polynomial quadrature does not directly apply. For $2N$ disjoint ordered bins let $h_i(s)$ be the bin mean of $2(S-s)_+/S$ and let B be the last right endpoint. On $[a,B)$ set $f_i=h_i/h_{2N}$. Extend to B by the last unit vector, already attained inside the last bin. The last function is 1. The target readings are the integrals of f against $h_{2N}(s)\rho(s)ds$, a positive density on the open interval.

All ordered minors of the matrix $f_i(s_j)$ are nonnegative. Indeed $(S-s)_+=\int {\bf1}_{u<S}{\bf1}_{s<u}\,du$. The ordered step matrices have minors 0 or 1 by successive row differences. Integration of a product kernel preserves the sign by the continuous Cauchy–Binet identity (expand determinants and symmetrize over the integration variables). Averaging over disjoint ordered S intervals and positive row or column factors also preserves it. The full determinant is positive on an open set by choosing a node inside each corresponding bin, giving triangular form.

Average f against a narrow Gaussian centered at s on [a,B], renormalized to unit integral separately at each s. The ordered Gaussian determinant is strictly positive for distinct ordered centers and arguments. Factor out the positive diagonal terms to reduce to exponentials with increasing exponents. Their linear combinations have at most degree-many zeros by repeated division by the lowest exponential and Rolle's theorem, and the determinant sign follows by coalescing points to the positive Vandermonde Wronskian. Cauchy–Binet now gives a strictly positive full determinant for the smoothed family. It is a Chebyshev system, still with last member 1.

Apply [Kreĭn's generalized Gaussian quadrature, Lemma 4.2](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928101) to these 2N functions. The N positive weights sum to fixed total mass. Compactness and uniform convergence of the smoothed continuous functions yield a limiting quadrature with at most N positive nodes after merging and discarding zero weights. If a node lands at B, move it to the interior of the last bin where f has the same value. Divide each weight by $h_{2N}$ there to recover a positive atomic ν. This proves simultaneous matching of any such 2N means. Smaller lists can be extended with additional ordered bins inside the open domain where space is available or handled by splitting bins and summing. The weights need not preserve the earlier G values. Those extra readings may reduce the necessary count.

## A nonzero precision target

Choose $[A,B]=[.26,.31]$. Place $K=2N+1$ equal bins separated by equal gaps of width $h=(B-A)/(4N+1)$. If all mean errors are at most τ, each bin contains a point with $|F-F_N|\le B\tau/2$ by the mean value property. Points before the first knot are impossible if $\tau<2F(A)/B$. Some affine piece must contain three selected points. The vertical sag at the middle point below the chord of the outer points is at least $\rho_{\min}h^2/2$, by subtracting $\rho_{\min} S^2/2$ from F. The error bounds permit at most $B\tau$. Thus the maximum discrepancy is at least
$$\tau_*=\min(2F(A)/B,\rho_{\min}h^2/(2B)),\qquad
\rho_{\min}=\frac{2\sqrt{(A-a)(2.25-B)}}{3\pi B}.$$
A conservative analytic lower check on F(A) follows by replacing $\sqrt{2.25-s}/s$ in its integral by $\sqrt{2.25-A}/A$, giving $8\sqrt{2.25-A}(A-a)^{5/2}/(45\pi A)$. Even N=1 uses the second term. [Lean curvature](Work.lean) checks the equal-spacing error algebra. The unequal-spacing and quadrature results are analytical.

N | Bins | Width and gap in S | Discrepancy floor, ppm of I normalization | Per-bin σ goal, ppm
---:|---:|---:|---:|---:
1|3|.010000|15.378|3.212
2|5|.005556|4.746|.921
5|11|.002381|.872|.154
10|21|.001220|.229|.0376
20|41|.000617|.0586|.00906
100|201|.000125|.00239|.000326

Require simultaneous error bars of half-width e with $2e<\tau_*$. For individual Gaussian errors take $e=\sigma\Phi^{-1}(1-.05/(2K))$ by a union bound. Use the unrounded [values](edge.log) and aim below them. For N=5 the largest full fractional energy width is $\sqrt{1+h/A}-1=.0045683$, about .457%. This is a sufficient-design bound. No discovery significance is claimed for synthetic data. Gain, vertex, resolution tails and background must be included in the error budget.

**Uncertain gap.** Add a control bin [B/2,a]. With exact zero all poles lighter than a are excluded by positivity. With error τ, poles at $s\le B/4$ have total weight at most τ, since their unit response is at least one in that bin. Every open massive pair in the test interval includes one such light pole. Its phase-space factor is at most $(1-s_{\rm other}/S)_+$. Counting both possible orders gives $X_{\rm pair}\le\tau X_{\rm linear}$, where linear denotes the sum with one massless partner. The linear-only residual in the test bins is therefore at most $\tau[1+X(B)+\tau]$. The earlier proof still applies to the hinge sum, even for thresholds below a. Requiring $\tau<\tau_*/(1+X(B)+\tau_*)$ suffices with the control, with $X(B)=.00164515$. Include this bin in the simultaneous correction. For five unknown massive poles the design uses **12** bins. An arbitrarily large finite pole list can still match any fixed finite set of linear readings. A finite tree itself eventually resolves into poles.
