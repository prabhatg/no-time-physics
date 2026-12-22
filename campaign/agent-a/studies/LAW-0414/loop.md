# Can one quantum memory supply the missing phase?

**Exploratory extension.** The [second lock](loop-lock.md) followed the primary fit and the sight of one unconstrained phase. This is a risky way of making the state do some of the work. The group identity is standard quantum mechanics. No known physics requires its use in a quark vertex.

## One operation per path

Write $X|r\rangle=|r+1\bmod 3\rangle$, $Z|r\rangle=e^{2\pi i r/3}|r\rangle$. Acting on the same memory, ZX and XZ leave identical final records up to a phase. An erased path and an interference measurement can recover that relative phase. Use it as the sole relative phase in $T_{12}T_{23}\overline{T_{13}}$ for an upper triangular contact matrix. A reverse path convention conjugates the answer. A literal chain with only a positive sequential amplitude is rephasable to a real matrix and fails CP immediately. Here one grants a direct coherent alternative, zero extra relative delay and a readout that does not reveal the path. A different alphabet, or a phase on an elementary inverse transfer instead of the net transfer, is outside the lock.

## Conditional prediction, nine calibration numbers

Given the masses and three angles, vary δ over its circle, lift to the positive spectrum and try every ordering of the three eigenvalues. For each order, the Schur flag is unique up to phases. Rephasing its columns cancels from the loop. [Numerical roots](loop.log) at 4096 and 8192 subdivisions agree. Three orders have no success, three give respectively ±2.106374, ±.847045 and ±2.099548 radians. Empty orders retain their failed probability. At fixed other inputs the closest solution differs from 1.139 ± .023 by 12.69 quoted errors. The wrapped-Gaussian evidence ratio to uniform δ is about $10^{-34.03}$ for the frozen order and sign prior. This number is very sensitive to conditioning.

**The corner that changes the conclusion.** A joint excursion in $(u,c,t,\theta_{12},\theta_{23},\theta_{13},\delta)$ along $(-,-,+,-,+,+,+)$ reaches the negative loop phase in order (0,2,1) at 3.43106 standard errors per entry. Thus five marginal errors are feasible. At offsets 3 and 4 the arguments straddle the target. [challenge.py](challenge.py) also finds a solution of Euclidean pull 7.44 without proving optimality. One-at-a-time sensitivity missed this route. There is no universal five-error exclusion.

## All-branch interval test

The follow-up [Arb verifier](holonomy.py) excludes the whole three-error cube and the whole radius 5.25 Euclidean ball in the seven standardized coordinates. The latter includes directions with an individual pull greater than five. The interpolation scale is fixed. Down singular values never enter this loop. The argument is as follows.

1. Compute $S=V^\dagger$ with the diagonal phases of [the lift](math414.md). Its bounded solution satisfies $|\rho|<.001$ since $|\beta|<.0001$ and the slope of the diagonal-phase equation exceeds .97. Repeated substitution with intervals encloses the exact solution without relying on convergence of a point iteration.
2. For eigenvalue i of $T=US$ put $\lambda=rU_i$ with $.88\le r\le1.12$. Use the complementary two by two minor to solve for a right column v with component i one. The left column w solves the adjoint system. The verifier uses the determinant-one unitary cofactor identity to avoid subtracting nearly equal terms. For example the complementary minor is $U_jU_k\overline{S_{ii}}-\lambda(U_j S_{jj}+U_k S_{kk})+\lambda^2$. Divide by the two larger row scales to improve conditioning. If $a=(Sv)_i$, the real characteristic determinant is proportional to $D(a-r)$ with D the scaled minor. The checked real-part margins dominate its imaginary cross term at both endpoints. Hence a real root lies inside each disjoint bracket. Intersect with the real part of a to refine its enclosure.
3. For order i,j,k choose $x=v_i$, $z=w_k$, $y=\overline{z\times x}$. They are unnormalized Schur columns. Acting on the middle right eigenvector and its left counterpart shows the desired phase equals the phase of
$$
(j-i)(j-k)(x^\dagger v_j)(v_j^\dagger y)(w_j^\dagger z)(y^\dagger w_j)\overline{x^\dagger T z}.
$$
Only signs of the two real eigenvalue differences matter. All omitted normalization factors are positive. If this number has positive real part or its imaginary square differs from three times its real square, neither target is possible. Bisect unresolved boxes. Only discard a cell outside the ball with a verified lower distance bound. [Results](holonomy.log) include every ordering, without reliance on numerical root counts.

**Sensitivity with a parameter penalty.** Assume independent Gaussian calibration uncertainties in the six influential coordinates apart from δ. For their total squared pull X below $R^2$, every admissible wrapped δ residual has squared pull at least $R^2-X$. The prior weight of all roots cannot exceed one. Relative to free uniform δ the peak ratio is $\sqrt{2\pi}/.023$. Integrate the envelope $\min(1,\exp((X-R^2)/2))$ against $\chi^2_6$. At $R=5.25$, writing $t=R^2/2$, the upper bound is
$$
\frac{\sqrt{2\pi}}{.023}e^{-t}(1+t+t^2/2+t^3/6)<.062 .
$$
Nonnearest circular images add less than $10^{-100}$ by the Gaussian tail at π. This is a conditional predictive comparison with saturated calibration and independent errors. It does not model the full global CKM likelihood. Conditioning away zero-success orders would change the rule. The resulting lower odds of 16 to one for the free phase are more informative than the extreme central figure.

**Interferometer control.** A control qubit in equal superposition selecting ZX or XZ has Y expectation ±√3/2 up to the sign convention. With ideal preparation, 16 independent trials and random tie breaking, the wrong-sign probability is $1.7\times10^{-6}$. This tests gate coherence. Identifying that phase with quark CP is the unverified extra statement.
