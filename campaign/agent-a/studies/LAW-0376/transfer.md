# A bound on a pulse from two passive voltage records

[Protocol](protocol.md) · [Eigenvalue and circuit checks](transfer.py) · [Results](transfer.log) · [Sampling](sample.py) · [All scores](sample.log) · [Lean](Work.lean) · [Z3](gates.py)

## What is at issue

A real symmetric positive matrix A can be a stiffness, a capacitance or the quadratic kernel of a classical field. Suppose $0<aI\le A\le bI$, $a<b$, and two distinct unit coordinate ports i,j have graph separation at least d in its nonzero pattern, with $d\ge1$. Equivalently for this proof it suffices that $(A^k)_{ij}=0$ for $0\le k<d$. A local graph implies these zeros by multiplication. The converse need not hold. No homogeneity, lattice dimension or known internal couplings are used in the bound.

Write $P=(A^{-1})_{ii}$, $Q=(A^{-1})_{jj}$ and

$$
r=(A^{-1})_{ij}/\sqrt{PQ},\qquad
Y_s=((A+sI)^{-1})_{ij}/\sqrt{PQ}\quad(s>0).
$$

The normalization is held fixed. Set $m=(a+b)/2$, $w=(b-a)/2$, $x_j=m-w\cos(j\pi/d)$ for $0\le j\le d$, $D_s=\prod_j(x_j+s)$. Use the first-kind Chebyshev polynomial $T_d$.

$$
\delta=1/T_d(m/w),\quad C_s=D_0/D_s,\quad
M_s=\frac{s w^{d+1}}{2^{d-1}D_s\sqrt{(a+s)(b+s)}} .
$$

Then

$$
\boxed{|r|\le\delta,\quad |Y_s-C_s r|\le M_s\sqrt{1-(r/\delta)^2}
\le M_s\sqrt{2(1-|r|/\delta)}.}
$$

The second, looser error was frozen and used for every trial. The middle bound is an analytical refinement. At saturation **one static correlation fixes the entire shifted curve**, even for unobserved interiors and additional modes. The formula predicts an absolute normalized signal under the response assumptions below. The first inequality alone gives an upper bound on operator hops for nonzero r, $\operatorname{arcosh}(1/|r|)/\operatorname{arcosh}(m/w)$. It gives no number of metres.

## Proof

In an orthonormal eigenbasis with eigenvalues x, scale the components of the two coordinate vectors by $1/\sqrt{xP}$ and $1/\sqrt{xQ}$ respectively to obtain unit vectors u and v. Sums below are over modes with multiplicities. Then $\sum uv=r$, $\sum uv x^k=0$ for $1\le k\le d$, and $Y_s=\sum uv f(x)$ with $f=x/(x+s)$. Thus every polynomial of degree at most d integrates against uv as its value at zero times r. With $z=(m-x)/w$ and $T=T_d(z)$, this gives $\sum uvT=r/\delta$. Since $|T|\le1$, Cauchy–Schwarz proves the first bound. Equality restricts the visible weight to $T^2=1$, with $v=\pm Tu$.

Let $L(x)=\prod_j(x-x_j)$. The polynomial

$$
p(x)= f(x)+\frac{sL(x)}{(x+s)L(-s)}
$$

has degree at most d because its pole cancels. It agrees with f at the extrema and $p(0)=C_s$. Write $E=f-p$. Factoring through the second-kind polynomial $U_{d-1}$, or substituting $z=\cos\theta$, gives

$$
L^2=\frac{w^{2d+2}}{2^{2d-2}}(1-z^2)(1-T^2).
$$

The endpoint inequality $(a+s)(b+s)(1-z^2)\le(x+s)^2$ follows on subtracting the left side, leaving $(w-(m+s)z)^2$. Hence $E^2\le M_s^2(1-T^2)$. Apply Cauchy–Schwarz twice,

$$
(Y_s-C_sr)^2\le\sum u^2 E^2\le M_s^2(1-\sum u^2T^2)
\le M_s^2(1-(\sum uvT)^2).
$$

For the frozen version one can instead subtract the nonnegative $\sum(v\mp uT)^2$ from $2(1-|r|/\delta)$. This last finite inequality and the polynomial identities for d=3, [1,9] are checked in Lean. The spectral reduction, general polynomial proof and stronger middle bound here are analytical.

## Can the square root be replaced by a linear error?

Generally no. Start with the four-node matrix below and perturb both internal diagonals by h. Rescale the spectrum affinely to [1,9] after the change. Before rescaling the two reflection blocks have diagonal entries 5 and $5+h\pm2$, and coupling $-\sqrt8$. Thus the derivatives of the ordered eigenvalues at h=0 are $(2,1,1,2)/3$. After rescaling they are $(0,-1,-1,0)/3$. Smoothness and the two-sided maximum imply $1-r/\delta=O(h^2)$. The endpoint inverse entry has the same off-diagonal cofactor at every shift, so $Y_1/r$ equals the actual product of the four $x/(x+1)$. Its log derivative is $-(1/3)(1/3+1/7-1/4-1/8)=-17/504$. The error therefore has a nonzero linear term. The [checks](transfer.log) approach about .559 of the frozen bound. This does not show the prefactor optimal. The random chains are exploratory arithmetic checks, with eigenvalue normalization and no representativeness claim. The controls include both shifted interior eigenvalues, a missing link, a shorter path, and changes in scale and gains. A hidden bypass invalidates the moment condition.

## Physical implementation and units

Use the four-node circuit in the protocol, with $C=C_* A$. The three mutual capacitances in nF are $\sqrt8,2,\sqrt8$, and the grounded capacitances are $5-\sqrt8,3-\sqrt8,3-\sqrt8,5-\sqrt8$. All are positive. With $G=I/R$ the grounded conductance matrix, the classical equilibrium Langevin dynamics is
$C\dot V+G V=I_{\rm ext}+\eta$, $\langle\eta(t)\eta(t')^T\rangle=2k_BT G\delta(t-t')$.
The stationary covariance is $k_BT C^{-1}$ by the Lyapunov equation. Any positive symmetric G with the matched noise gives that covariance. Signed correlation is immune to unknown constant positive gains, provided offsets and independent and correlated added noise are removed. It uses pairs of simultaneous records, with no time intervals needed in the statistic itself.

Disconnect the noise estimate from the drive analysis. Inject known charge q at port 1. The integrated current gives $C\Delta V=q e_1$. The grounded network and source return carry the balancing charge. For the ensemble-mean, baseline-subtracted signal,

$$
\sigma\int_0^\infty e^{-\sigma t} V_4(t)\,dt
=\frac{q}{C_*}[(A+sRG)^{-1}]_{41},
\qquad \sigma=1/(sRC_*).
$$

This follows by integrating the differential equation, including the impulse exactly once. Divide by $(q/C_*)\sqrt{PQ}$ using the passive endpoint variances in calibrated units. At homogeneous loss the target is $Y_s$. The direct determinant is $(s+1)(s+3)(s+7)(s+9)$ and the cofactor 16. Here $P=Q=65/189$ and $r=16/65$. For 1 pC the ideal stored energy is $q^2P/(2C_*)\simeq1.72\times10^{-16}$ J, eventually dissipated. This is an effective low-frequency network with finite wiring and a physical source. Its inverse matrix is no signal-front model.

|s|Weight time|Normalized target|Weighted voltage|Doubling internal conductance|
|---|---:|---:|---:|---:|
|1|100 µs|.07269231|25.000 µV|15.810 µV|
|4|400 µs|.00929532|3.197 µV|1.384 µV|

The population equilibrium voltage rms at either end is 1.1935 µV at 300 K in both devices. The rival replaces the two inner 100 kΩ resistors by 50 kΩ ones. It defeats inference from the snapshot law alone. Time-resolved noise or independent resistance checks distinguish it. In particular the rival does not violate fluctuation–dissipation. A second [two-port design](bench.md) exploits more of the noise spectrum.

## Error budget and a blind test

1. Verify isolation, topology, spectral enclosure, common resistance, temperature, negligible stray leakage, probe impedance and absence of shared pickup independently of the driven output. A build at the precise theoretical edge needs an enlarged certified band for fabrication tolerances. For example a symmetric perturbation of norm ≤.001 warrants [.999,9.001] by the variational bound. Recompute the interval with that band. A new direct parasitic link changes the graph even if tiny. For norm-bounded errors in the shifted operator ≤η below $a+s$, a conservative additive error in the unnormalized inverse is $\eta/[(a+s)(a+s-\eta)]$ from the resolvent identity. Bound static and dynamic terms separately. For s=1, .1% diagonal resistance-scale error alone in RG costs below .00073 in normalized response for the nominal P,Q.
2. Record equilibrium pairs before driving. Estimate zero-referenced correlation. The exact Gaussian sampling reduction draws the squared length of the first sample vector, the independent standardized parallel component of the second, and its orthogonal squared length. These have laws $\chi_n^2,N(0,1),\chi^2_{n-1}$. Intersect the guard with the physical band. For interval [L,U], use the extreme linear terms $C_s L,C_s U$ and the largest error bound at the smallest absolute r in it. Count empty intersections as failures. The fixed guards are design tolerances. The simulation evaluates their behavior at one true r and with exact nominal normalization.
3. At 15 slow times per draw, 250000 draws take about 3375 s, or 56 minutes. Residual modal memory is at most $e^{-15}$ in the ideal network. This approximates independent preparations. Shorter high-rate records need an effective sample analysis. Resolve frequencies well above the fastest pole, 1.59 kHz. De-embed finite bandwidth and loading. Keep residual uncorrelated rms noise below about 5% of the thermal rms per channel or subtract its measured variance. At the limit that biases r by about .00062. Bound correlated pickup independently. Modulate polarity and swap ports. Cooling alone suppresses the calibration signal.
4. Lock the prediction before revealing the driven result. Record actual current and normalize by its Laplace transform for finite pulses. Compare transients of both signs, avoiding heating and saturation. Truncate after 15 weight times or bound the tail. For a single ideal shot the positive normalized integration kernel implies rms thermal error ≤1.194 µV by covariance Cauchy–Schwarz. With 100 independent shots that falls below .120 µV. A 1% gain or charge error costs .25 µV at the primary target. Include baseline drift, timebase, loss calibration, covariance normalization and parasitics before any rejection. A failure can indicate an apparatus model error.

Of 4096 trials per budget at s=1, all contained the homogeneous target. Only two small-budget intervals excluded the altered device. All high-budget intervals excluded it and met the width target, with median half-width .00876. At s=4 all high-budget trials passed as well. These are correlated targets on synthetic data. No hardware record is being claimed. The test uses calibrated elapsed time for the drive and has no geometric length inference.
