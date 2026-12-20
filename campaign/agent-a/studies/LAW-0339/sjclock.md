# A single SJ retest on the same event algebra

[Agent B #719](https://github.com/prabhatg/no-time-physics/pull/719) · [Protocol](sjclock-plan.md) · [Calculation](sjclock.py) · [Scores](sjclock.dat) · [Log](sjclock.log) · [Nullity check](sjclock_null.py)

Keep the four full 2,048-event hosts, smearing 1/2, mass shift 1/16, sign, coefficient labels and seven-gain analyzer of the [causal clock experiment](clock.md). With $G=D^{-1}$ and $\Delta=G-G^T$, take $W=(i\Delta)_+$ before restricting to the observed region. The retarded response and commutator are unchanged. The new state replaces $(GG^T+I)/2$ by $\sqrt{-\Delta^2}/2$ for the real covariance. This is a global spectral choice. It can depend on the exterior and the future of the observed region. It does not follow solely from the local incoming vacuum used for the other clock.

## Distinguishing numerical resolution and exact rank

Each complete host has **exactly two null directions** in Δ. A supplementary [rank test](sjclock_null.log) uses $D\Delta D^T=D^T-D=C-C^T$, so a rank calculation needs no inverse. Each host has at least one independent difference of twins, events with identical past and future. An order-preserving interchange leaves all interval counts unchanged. The associated difference vector belongs to the kernel of $C-C^T$. As the dimension is even, skew-symmetry implies nullity at least two. All denominators are products of powers of 2 and 3, hence reduction modulo 65537 is allowed. Rank 2046 after reduction gives rational rank at least 2046, closing the bound. This argument pertains to the commutator. It says nothing by itself about the invertibility of a Feynman matrix with a contact term.

The symmetric SJ covariance is evaluated by real singular value decomposition of Δ. An independent complex Hermitian eigensolve implements the positive part directly. Both use the same double precision triangular inverse. All modes enter, including unresolved ones. The uncompressed input is ill-conditioned. The diagnostics give the relative inverse residual $\|GD-I\|_F/\sqrt n$, largest and smallest computed singular values, number below $n\,\epsilon_{\rm machine}\,s_{\max}$, and relative discrepancy between the two spectra. Agreement on the seven gains checks sensitivity to spectral algorithm, without certifying a common inverse error.

Each of the four hosts has respectively 4, 4, 4 and 14 unresolved full-space singular values by this numerical threshold. Only two per host are true zeros. The largest relative solve residual is $7.00\times10^{-7}$ after rounding upward. In the compressed algebra all tested matrices have resolved full rank. The whitened commutator magnitudes are between .00229 and 1.992, without clipping. Across both coordinate choices, relative discrepancies of covariance and commutator are below $5\times10^{-11}$ and the largest gain discrepancy is below $2.8\times10^{-8}$. All registered numerical gates pass.

## Clock results

|m per chirality|Analytic cubic|SJ cubic ± 95% half-width|Largest mean absolute gain error|Relative covariance gap, mean|Relative commutator gap, mean|
|---:|---:|---:|---:|---:|---:|
|8|.86832|−.12252 ± .58904|.99084|762|431|
|16|.96655|−.08671 ± .48261|1.10622|1,207|740|
|32|.99112|−.03484 ± 1.22903|1.10579|4,164|2,044|

These are four-host Student intervals on the embedded comparison. The 5% transfer rule fails at all ranks, also with uniform rank midpoints. The intervals do not establish a universal reversed rate. At m=32 the mean gain on tx is −.10917 ± .30816 against .99662, while the first cubic interval covers the analytic value. The SJ choice greatly reduces the covariance excess relative to the event-port state. The remaining error is too large to recover the reference.

### A state-independent lower bound after the test

Let C and M be the compressed covariance and commutator and use subscript 0 for the analytic target. Any physical state with those commutators obeys $C+iM/2\succeq0$. Thus $K=C^{-1/2}MC^{-1/2}/2$ has operator norm at most one by the paired eigenvalues of the whitened skew matrix. Use $C+\lambda I$ and take the limit if necessary. In the eigenbasis of C, $\|M\|_F^2/4=\sum_{ij} c_i c_j |K_{ij}|^2\le\sum_i c_i^2$, since $2c_ic_j\le c_i^2+c_j^2$ and all squared row and column norms of K are at most one. Therefore if $e_M=\|M-M_0\|_F/\|M_0\|_F$,

$$
\frac{\|C-C_0\|_F}{\|C_0\|_F}
\ge (e_M-1)\frac{\|M_0\|_F}{2\|C_0\|_F}-1 .
$$

The right-hand side, averaged over the four embedded hosts, is about 405, 717 and 2,015 respectively. The inequality is analytical. The inputs are numerical. **No change of state alone can bring this covariance close to the target while retaining this commutator, scaling and measurement map.** This does not prove failure of every possible seven-gain test, which depends on the two matrices jointly. A different field normalization, propagator, observable or large-size limit still requires a new test. The order supplies commutator structure. A modular parameter, null labels, interval scale and reference geometry remain supplied. No autonomous duration or distance has been derived, and a fundamental metric with the same records remains viable.

Run `python -B sjclock.py > sjclock.log` and `python -B sjclock_null.py > sjclock_null.log`. In sjclock.dat columns 1–3 are family, m and coordinate mode (0 embedded, 1 rank). Columns 4–10 are covariance condition, relative covariance and commutator gaps, discrepancies of the two methods for C, M and gains, and the arithmetic pass flag. Columns 11–29 follow the clock.dat convention. To reproduce the post-score bound from the same data, run

~~~python
from clock import reference, norm, np
a = np.loadtxt('sjclock.dat')
for m in (8, 16, 32):
    C, M = reference(m)
    e = a[(a[:, 1] == m) & (a[:, 2] == 0), 5]
    print((e.mean()-1)*norm(M)/(2*norm(C))-1)
~~~
