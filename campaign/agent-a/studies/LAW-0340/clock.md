# The massless clock separates sampling error from boundary error

[Protocol](clock-plan.md) · [Refinement](clock-spectrum-plan.md) · [Finite orders and tridiagonal solver](clock.py) · [Direct mode sum and analysis](clock_spectrum.py) · [Log](clock_spectrum.log)

**The seven-gain test still fails on the 2,048-event orders.** On the continuum massless commutator it also fails for an exterior twice or four times the inner size. Keeping the same probes and increasing that ratio to eight or sixteen passes the 5% test at every tested moment count. The distinction matters because even an exact impulse response in a finite host can miss the clock benchmark.

## Finite host comparison

Use the [LAW-0339 families](../LAW-0339/clock.md), 512 inner events and 1,536 exterior events, conditioned on those counts. Scale the whole host to the unit null square so the total density is 2,048. With zero mass let $G=(I-C)^{-1}$, $\epsilon=2048^{-3/4}$ and $\Delta=(G^T-G)/(2\epsilon)$. Row earlier than column has positive sign in the indicator limit. For the control replace $(G-I)/\epsilon$ by the exact causal indicator on the **same** points. Compute the Sorkin–Johnston state $W=(i\Delta)_+=(\sqrt{-\Delta^2}+i\Delta)/2$ on the full host before restricting it. In both cases diagonals of the commutator vanish. The old fixed-smearing calculation used a different mass, sign and normalization. The new comparison changes all of these together.

Use the inherited moment analyzer. Form the two towers of Legendre polynomials through degree m on the inner null samples and one shared constant. Use the nonconstant rows X of the design pseudoinverse as the coefficient readout. The observed covariance and commutator are $X\operatorname{Re}(W)X^T$ and $X\Delta X^T$, with zero columns added to X outside. Compare with the exact Minkowski moments checked by rational triangle integration. The probes in order are $t,tx,t^2+x^2,t^3+3tx^2,x^3+3t^2x,F(u),F(v)$ with $F(s)=(1-s^2)^3$. Compare centered gains on the same 64 by 64 interior grid. The target is a finite-moment calculation of modular flow. It uses a fixed lower occupation cutoff $10^{-10}$ in all states, including the analytic one. The fourth column of the gain vector measures the first cubic. Intervals are 95% Student half-widths across four reused independent host draws.

|m per chirality|Analytic cubic|Running cubic|Exact indicator cubic|Worst running gain gap|Worst indicator gap|
|---:|---:|---:|---:|---:|---:|
|8|.86832|.40989 ± .04405|.44820 ± .03187|.53020|.51081|
|16|.96655|.43616 ± .04676|.47672 ± .03453|.61100|.58926|
|32|.99112|.45299 ± .04778|.49691 ± .03846|.62031|.59723|

The exact indicator duplicates the older [LAW-0336 control](../LAW-0336/match.md). At m=32 the paired running minus indicator cubic gain is −.04392 ± .02133. Changing the embedded labels to uniform rank midpoints gives .47306 and .51678. The relative commutator error against analytic moments falls from 1.446 to 1.006 in the running case and .498 to .054 in the indicator case. Matching ranks is insufficient for the modular benchmark.

All compressed empirical commutators have full numerical rank. Absolute whitened eigenvalues lie between .2488 and 1.9735 and no empirical mode hits the occupation floor. In [the full host](clock.log) the running commutator's relative Frobenius difference from the indicator is .554–.571. For W the corresponding values are .553–.570. Positive spectral projection is a metric projection onto a closed convex cone of Hermitian matrices under the Frobenius norm, so $\|W-W_0\|_F\le\|\Delta-\Delta_0\|_F$. The observed ratio of the two **absolute** differences is .705–.706. There is no such general bound on the modular generator near a pure mode.

Scaling both covariance and commutator by seven cancels out of the whitened generator. Reversing the sign of the commutator flips the odd modular frequency function, reversing every gain. The maximum numerical discrepancy in these identities on empirical hosts is below $5\times10^{-14}$. Gains alone do not calibrate field units.

## Continuum SJ calculation with a finite exterior

Write the inner diamond in null coordinates $[-1,1]^2$ and the exterior host as $[-L,L]^2$. Use $s=u/L$, $t=v/L$ in this section only and uniform **probability** measure on the large square. Then

$$
\Delta_0((s,t),(s',t'))=\tfrac14[\operatorname{sgn}(s'-s)+\operatorname{sgn}(t'-t)] .
$$

Only the constant and the two single-variable towers have range. For orthonormal Legendre modes $\sqrt{2l+1}P_l$ the only upper entries in each tower are $1/(4\sqrt{(2l+1)(2l+3)})$ between adjacent indices. This follows by integrating a single polynomial against the sign. In symmetric and antisymmetric combinations of the towers, only the symmetric chain includes the shared constant, with its first entry multiplied by $\sqrt2$. Rephasing by $(-i)^l$ turns $i\Delta_0$ into a real symmetric tridiagonal. Take the spectral positive part and transform back to the inner coefficient labels by integrating $P_l(u/L)$ against the inner dual $(2j+1)P_j(u)/2$. Gauss quadrature is exact for these polynomials in exact arithmetic.

**Failed resolution control.** The [tower calculation](clock_box.dat) first hit a failed uncertainty check at L=8, cutoff 256 and m=32. Three of 48 cases fail rank or arithmetic checks, including L=16 at cutoff 256 and 512 for m=32. Those rows retain their covariance and commutator discrepancies and mark unavailable scores NaN. At L=16 and m=32 the largest gain changes by .06590 between cutoffs 1,024 and 2,048. Several favorable 5% results therefore miss the required .002 numerical stability criterion. At L=2, m=8 the last gain change is .00031, but the error remains .222. Increasing the polynomial tower without controlling the exterior can be misleading.

### Independent continuum calculation after that failure

Solve the nonzero eigenproblem directly. Differentiating $i\Delta_0 f=\lambda f$ in either variable forces $f=a e^{-iks}+b e^{-ikt}+c$ for $k=1/(4\lambda)$. The marginal equations give $c=-a\sin(k)/k=-b\sin(k)/k$. Substituting into the undifferentiated equation also requires $c=-(a+b)\cos k$. Thus the two positive-frequency families are

|Mode|Positive k|Squared norm|
|---|---|---:|
|$e^{-iks}-e^{-ikt}$|$j\pi$, j≥1|2|
|$e^{-iks}+e^{-ikt}-2\cos k$|$\tan k=2k$, one in each $((j-1)\pi,(j-1/2)\pi)$|$2-4\cos^2 k$|

The kernel is Hilbert–Schmidt and Hermitian after multiplication by i, so its nonzero modes supply the entire positive part. The detector discards the constant. Each wave gives inner coefficient $d_l(k/L)=(2l+1)(-i)^l j_l(k/L)$ by the plane-wave expansion, with spherical Bessel function $j_l$. Multiply its outer product by $1/(4k\|f\|^2)$, placing opposite signs on the two chiral towers for the antisymmetric modes only. The [mode sums](clock_spectrum.dat) use 8,192, 32,768 and 131,072 positive modes per family.

|L|Max gain error at m=8|At m=16|At m=32|Cubic at m=32|Worst final change over all ranks|
|---:|---:|---:|---:|---:|---:|
|2|.22158|.21959|.21860|1.05755|.00000109|
|4|.08656|.09044|.09141|.98062|.00000227|
|8|.02498|.02674|.02721|.98397|.00000773|
|16|.00650|.00702|.00717|.98887|.00002864|

The maximum final relative commutator error is below $5.4\times10^{-9}$. At L=2, m=32 the two calculations give first gains .78170 and .78172, far from 1.00031. At L=16 the positive-mode calculation resolves the gain to the registered numerical criterion. Both absolute and relative 5% gates pass at L=8 and 16. These cut comparisons are numerical diagnostics. Some continuum modes hit the prescribed occupation floor. No unregularized gain convergence is inferred.

## The large-exterior limit at fixed detector rank

The following argument is an analytical follow-up. For nonconstant fixed l and h, $d_l(x)\overline{d_h(x)}/x$ is integrable. It behaves as $O(x^{l+h-1})$ near zero and $O(x^{-3})$ at infinity. Both frequency families are spaced asymptotically by π and both norms tend to the same value. Their positive-frequency sums converge by Riemann integration under $x=k/L$, using these same bounds to control the tails uniformly for large L. The opposite signs cancel between chiralities. On each diagonal block the limit is

$$
\frac1{4\pi}\int_0^\infty d_l(x)\overline{d_h(x)}\,\frac{dx}{x}.
$$

Equivalently insert $e^{-\eta x}$, subtract a constant inside the plane-wave integral and take $\eta\downarrow0$. The constant vanishes against the detectors. The remaining kernel is $-\log|u-u'|/(4\pi)+i\operatorname{sgn}(u'-u)/8$ on each chirality, exactly the analytic current moments used here. The commutator is twice the imaginary part. For the fixed even m tested, the analytic commutator has no null direction by its skew tridiagonal form with nonzero alternating bonds. At a positive covariance and nonsingular commutator the occupation-floored finite matrix functions are continuous, hence the gains converge in this limit. This argument does not control simultaneous removal of the occupation floor, growth in detector rank or the constant infrared mode.

On a fixed L square and fixed m, the indicator comparison has a separate sampling limit. Couple the empirical measure to the uniform measure by equal-mass cells assigned to the sampled atoms, with mean squared transport distance tending to zero. Such partitions follow from weak convergence on a compact box, or matching in a fixed finite grid before refining it. Ties and detector boundaries have measure zero. The sampled step kernels then converge in Hilbert–Schmidt norm by boundedness and continuity away from null pairs. On each partition the integral matrix carries a factor 1/n, which passes unchanged through positive spectral projection. Hence the SJ step kernels also converge. The bounded fixed-rank design Gram matrices converge to their nonsingular continuum values, and so do their dual moments and compressions. Uniform empirical ranks give the same limit when the marginals are uniform. For the running kernel this argument additionally requires normalized Frobenius convergence to the indicator under the actual sampling law. One fixed count comparison cannot establish that premise. No convergence rate uniform in L is supplied.

The operational resources are two ranked axes, boundary selection, state prescription, repeated detector access, moment normalization, a chosen modular parameter and external analytic calibration. The finite comparison does not produce autonomous durations or lengths. A fundamental metric with matching records remains admissible.

## Replay

Run `python -B clock.py > clock.log`, then `python -B clock_spectrum.py > clock_spectrum.log`. The first regenerates [clock.dat](clock.dat) and [clock_box.dat](clock_box.dat). The second reads those and writes [clock_spectrum.dat](clock_spectrum.dat). Empirical rows start with host, coordinate mode (0 embedded, 1 rank), m and kernel (0 running, 1 exact indicator). Continuum rows start with exterior ratio, cutoff and m. The 22 remaining entries are relative covariance and commutator discrepancies, scaling and reversal error, minimum and maximum whitened magnitudes, clipped count, local consistency, local cubic prediction error, seven gains and seven centered errors. The shared implementation of the analyzer is inherited from LAW-0339.
