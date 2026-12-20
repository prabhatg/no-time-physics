# Two commuting readings that require entangled inputs in this circuit

[Design](split-plan.md) · [Evaluator](response.py) · [Trials](response.dat) · [Means and intervals](response.log)

Let the incoming oscillators have $[q_i,p_j]=i\delta_{ij}$ and let the observed vector be $\Phi=(Gq-p)/\sqrt{2b}$. Its commutator divided by i is $(G^T-G)/(2b)$. Set $X=f^T\Phi/n$, $Y=g^T\Phi/n$. A partition of oscillator labels into banks gives partial commutators
$$
c_j=\sum_{i\in j}\frac{f_i(G^Tg)_i-g_i(G^Tf)_i}{2bn^2}.
$$
For any preparation separable between these banks,
$$
\sigma_X\sigma_Y\ \ge\ \frac12\sum_j|c_j|.
$$
For a product state variances add, so Cauchy–Schwarz followed by the local Robertson inequality proves this bound. For mixtures, total variance dominates mean conditional variance in both readings. Apply Cauchy–Schwarz again. The same argument permits arbitrary intrabank entanglement, local ancillas and shared random displacements. A quantum ancilla coupled to both banks can instead create the excluded resource.

This bound is an infimum for two readings. In each bank a nonzero commutator gives a canonical pair after rescaling, extendible to a symplectic basis. Choose a pure Gaussian with equal variances $|c_j|/2$ on those two readings. For a commuting span, complete its independent directions to position coordinates and squeeze them jointly toward zero. This gives the optimal floor for arbitrary global states using just one bank, and for independent oscillators using singleton banks. It need not produce the SJ covariance on every other probe. Vanishing variance may require infinite squeezing.

## Where the gap comes from

Write $A=u(1-u)$, $B=v(1-v)$, $H=AB$, $K=(2u-1)H$, $L=\partial_u\partial_v+M$, $f=LH$ and $g=LK$. The retarded and advanced inverses each recover H on f and K on g by the zero boundary data on both respective pairs of sides and Volterra uniqueness. Both probes therefore lie in the kernel of the continuum commutator and its SJ covariance. Yet
$$
fK-gH=-2A^2 B(1-2v).
$$
The empirical bank sums converge in probability to half the integral of this expression on each bank by the [inverse result](spectral.md). The diagonal cancels exactly. On $v<1/2$ the result is $-1/960$ because $\int_0^1 A^2du=1/30$ and $\int_0^{1/2} BB'dv=1/32$. The other bank contributes $+1/960$. Uniform marginal rank consistency gives the same answer for rank midpoints. The separable noise floor therefore tends to **1/960**, while the global floor and the SJ product tend to zero, for every fixed M. The cancellation is only asymptotic on sampled orders.

There is also a cost even if the preparation can entangle. Let l be the coefficient vector of X on all input quadratures. For fixed-count sampling,
$$
\|l\|^2=\frac{\|G^Tf\|^2+\|f\|^2}{2bn^2}\sim \frac r2\int H^2=\frac r{1800}
$$
in probability. Indeed $G^Tf/(bn)$ converges to H in empirical mean square and $bn=r+M$. A passive mode rotation makes $X/\|l\|$ one position, preserving total oscillator number. If its variance is v, conjugate variance is at least $1/(4v)$. Total mean input occupation is at least $(v+1/(4v)-1)/2$. Approaching zero variance for X thus requires mean occupation growing faster than r, in the specified oscillator units. Changing the port, field realization or energetic reference changes the inference.

## Finite challenge

Split rows record n, M, mode, draw, two partial commutators, bank, singleton and global floors, two SJ variances, SJ product of standard deviations, unsqueezed product, best common diagonal squeeze, violation and strict bank improvement flags. Modes 0,1,2 are coordinate, rank and massless direct-indicator control respectively. At 64 events the first two modes violate the separable floor in 5/12 and 8/12 trials for each mass. Neither reaches the 10/12 resolution criterion. At 1024 all four settings give 12/12. These are paired trials, not 48 independent samples.

|M|Probe labels|Bank floor|SJ product|Best common squeeze|
|---:|---|---:|---:|---:|
|0|Coordinates|.001379 ± .000127|.000714 ± .000039|.008821|
|0|Ranks|.001371 ± .000060|.000710 ± .000026|.008852|
|1|Coordinates|.000919 ± .000084|.000544 ± .000029|.007373|
|1|Ranks|.000914 ± .000044|.000541 ± .000020|.007407|

The intervals are nominal 95% Student half widths over synthetic orders. This certifies a necessary input resource conditional on oscillator commutation, specified gains and the tested target covariance. It is not a spacelike Bell violation. An ordinary quantum apparatus in a background metric is compatible. A laboratory test needs independently calibrated quadrature gains, repeatable preparations, both bank responses, shot statistics and a loss budget. The [prior energy-conserving Bell protocol](../LAW-0339/physical.md) at four copies predicts CHSH 2.42837 at ideal efficiency and 2.29174 at .95 under its stated loss rule. Retain every trial including no-clicks, use independent settings after heralding and spacelike separated readouts, and test the local bound two with a predeclared finite-sample procedure. This separate controlled preparation does not implement the full inverse.
