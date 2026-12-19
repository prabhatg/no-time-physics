# One commutator, two states, different clocks

[Protocol](clock-plan.md) · [Order and covariance calculation](clock.py) · [Data](clock.dat) · [Paired analysis](clock_stats.py) · [Report log](clock.log)

**A finite set of observables alone does not fix the discrepancy.** With the same canonical commutator, the order state and a continuum vacuum realization have a mean 3.08% covariance difference but a 16.23% difference in the centered response to the cubic displacement. The latter exceeds the 10% target. This is a test of a specified realization of the same abstract algebra. The continuum realization extends well outside the interior and need not implement the same local preparation.

## Construction

Use six paired massless 1+1 orders with 512 inner and 8,192 total events. The null square has inner half-height one and exterior factor four. Keep the two thresholds from LAW-0335. Each retained singular value s obeys $s/512 \ge z/(64\pi)$ inside and four times that bound outside. Let D be half the signed order relation, V the orthonormal retained host modes and $Q=VV^T$. Let E extend inner vectors by zero. Diagonalize the magnitude of $iE^TQDQE$, apply the inner cut and remove the constant component. P denotes an orthonormal basis of this inner smearing space. All comparisons use these same labels.

The order state S has real covariance and commutator

$$
C_S=P^TE^TQ|iD|QEP/2,\qquad M_S=P^TE^TQDQEP.
$$

For the native continuum construction B use the same P directly on averaged null rank bins inside. The commutator becomes $M_B=P^TE^TDEP$, generally different. For each axis use disjoint bins of equal width δ. The average of the log kernel between bins d positions apart is

$$
\log\delta-3/2+[f(d+1)+f(d-1)-2f(d)]/2,
\qquad f(s)=s^2\log|s|,\quad f(0)=0 .
$$

Add the two axis matrices with multiplier $-1/(4\pi)$ for the real covariance. The imaginary part is the exact sign kernel divided according to $W=C+iM/2$ because the bins do not overlap. All smearings have zero sum, removing the arbitrary infrared constant.

**Holding the commutator fixed.** On the entire host take $A=QEP$, $b=(I-Q)\mathbf{1}$ and

$$
T=A-b\frac{\mathbf{1}^TA}{\mathbf{1}^Tb}.
$$

This is the minimum Euclidean correction in the discarded subspace that makes every column integrate to zero. Indeed, the constraint on each correction reduces to its inner product with b, and the minimizer is parallel to b. The host projectors commute with D, so $b^TDA=0$. Antisymmetry gives $b^TDb=0$. Consequently $T^TDT=A^TDA=M_S$. Use T to compress the exact host rank-bin covariance, giving H. The largest measured relative commutator discrepancy is below $8\times10^{-15}$. The correction has only .0102 of the norm of A, but the outside rows of T have .854 of its total Frobenius norm. **This is a nonlocal instrument.** Restricting both states further to the kernel of $\mathbf{1}^TA$ removes the need for a correction. That control costs one additional direction.

## Physicality before scoring

For each positive C, let $d=\|i C^{-1/2}M C^{-1/2}\|_2$. The uncertainty condition $C+iM/2\succeq0$ is equivalent to $d\le2$, by congruence and spectral pairing. For $d>2$ pull back a unit eigenvector for −d through the whitening matrix. Its expectation of the two-point matrix is $1-d/2<0$. A post-score direct diagonalization and witness evaluation check this independently. The generator is never evaluated on invalid pairs.

|Covariance, commutator at z=1|Physical hosts|Mean d|Cubic gain|Cubic transfer error|
|---|---:|---:|---:|---:|
|Order S, order S|6/6|1.9980|.6847|.3351|
|Host bins H, order S|6/6|1.9861|.5344|.3725|
|Interior bins B, native B|6/6|1.9718|.4329|.3991|
|Interior bins B, order S|6/6|1.9712|.4302|.3972|
|Order S, native B|0/6|2.1500|invalid|invalid|

For the invalid swap, the commutator changes by only .0129 in relative Frobenius norm. It would take a mean 7.50% uniform increase in C to saturate positivity, since the minimum fractional increase is $d/2-1$. No such repair enters the test. At z=1.4 the same swap fails in every host with mean d=2.1074. Sensitivity to almost pure modes can make matrix norm proximity misleading.

## How the responses were compared

Compress the same inner-bin displacement vectors with P in all models. Whiten C and map each positive frequency argument y of $iC^{-1/2}M C^{-1/2}$ to $\log[(2+y)/(2-y)]$ with the declared occupation floor. Use odd extension, fix the center, multiply by −i and undo whitening. Reconstruct the output using P. Center each profile before comparing responses. The local consistency test uses the four outputs a,b,c,d for t, tx, $t^2+x^2$ and $t^3+3tx^2$. Fit three additive offsets on alternate interior rows from $tc-2xb-2(t^2-x^2)a=0$, then predict $d=3(t^2-x^2)a+6xb$ on the other rows. The centered geometric cubic norm normalizes both the transfer error and the direct S–H field difference.

For z=1 the direct field difference is .1623 ± .0131 and the paired gain shift H minus S is −.1502 ± .0132. The mean absolute change in transfer error is .0374 ± .0238, passing the .05 mean gate even though neither absolute error passes .25. The first three consistency errors are .0484 for S and .0478 for H. Quoted intervals are paired 95% Student half-widths across six hosts. At z=1.4 the direct difference increases to .1837 ± .0198. Dropping one further common direction gives .1599 ± .0140 and .1812 ± .0202, respectively. Lowering the occupation floor changes no score. No single comparison assigns the original failure wholly to the algebra or solely to the state.

For the Weyl phase control calibrate the group commutator of the projected linear and quadratic displacements to one signed radian in S. This is the symplectic pairing with the commutator matrix, up to the common sign convention. H matches identically. B gives 1.00021 ± .00086 radians. That single phase misses the direction that invalidates the naive swap. Physical access requires controlled displacement pulses and an interference reference. The mean temporal and spatial rank errors are .0260 ± .0125 and .0193 ± .0064. Both use supplied null orderings and uniformity. Neither duration nor proper distance emerges uniquely. A fundamental metric remains compatible.

## Replay

Use one BLAS thread. Run `python clock.py > clock.dat` and `python clock_stats.py > clock.log`. Input seeds and cutoffs are in the protocol. Adapted spectral routines are self-contained.

Columns 1–5 give n, family, z, outer rank, original inner dimension. Columns 6–10 give relative correction, exterior norm fraction, commutator closure residual and temporal and spatial RMS. Columns 11–13 give occupation floor, optional extra restriction flag and row type numbered 0–4 in table order. Columns 14–18 give relative covariance and commutator differences from S, phase, d and validity. Columns 19–22 give central and clipped counts, three-profile consistency and local transfer error. Columns 23–26 give the four gains. Columns 27–28 give the direct cubic field gap and the absolute change in cubic transfer error relative to S. Invalid cases have −1 in columns 19–28.
