# A retarded Weyl stencil meets a positivity obstruction

**All 36 shared 3+1 samples have an exact obstruction.** In each there is an event where a linear, unit-contact, strictly past-dependent Weyl difference operator cannot reproduce all affine spinors and also give positive canonical anticommutators. The obstruction survives giving the operator exact coordinates, every predecessor and an arbitrary positive step size at that event. It concerns those specific requirements. It leaves open nontrivial contact metrics, approximate consistency, changed boundary rules and enlarged states.

[Original design](protocol.md) · [Wave probes](test.txt) · [Positivity follow-up](extension.md) · [Full matrices](car.txt) · [Complete-past challenge](row.md) · [Rational witnesses](witness.txt)

## The fermionic requirement

Use column spinors. Write the dimensionless kinetic matrix as $D=I+L$. Its block at row j, column i can be nonzero only for i earlier than j, apart from the unit diagonal. The response $K=D^{-1}$ is the finite series in $-L$ and vanishes outside the causal order. Use the convention in which K gives the retarded anticommutator after stripping the conventional factor $-i$, with its **full** unit equal-event contact. Assume the fields satisfy $\{c_{j,a},c_{j,b}^\dagger\}=\delta_{ab}$ at each event and zero anticommutator at incomparable events. The full unequal-event anticommutator expectation must be a positive semidefinite matrix, since every linear combination d obeys $\langle dd^\dagger+d^\dagger d\rangle\ge0$. Here that matrix is fixed,

$$
C=K+K^\dagger-I,\qquad D C D^\dagger=I-LL^\dagger.
$$

Consequently **positivity is equivalent to $\|L\|_2\le1$**. In particular each component row has squared norm at most one. Conversely a positive C can be factored as $VV^\dagger$ and represented by linear combinations of ordinary annihilators. This constructs a finite canonical anticommutation relation (CAR) algebra. Establishing a closed local Hamiltonian, a state, a positive energy spectrum and continuum propagation requires more. The convention is consequential. An independently supplied inner product or a different relation between the source and the anticommutator changes the problem.

## An exact test on the whole past

Choose a right-handed massless branch $\partial_t+\sigma\cdot\nabla$, with Pauli matrices in 3+1 and a single right mover in 1+1. Demand that D applied to any affine spinor at event j give h times this derivative, for some $h>0$. In the flat case form the real design A whose rows are $(1,X_i-X_j)$ for **all** predecessors. Then the block row obeys

$$
L_j (A\otimes I_s) = [-I_s, h I_s, h\sigma_1,\ldots,h\sigma_{d-1}].
$$

Here $s=d/2$ and d counts spacetime dimensions. The minimum-norm solution multiplies the right side by $A^+\otimes I_s$. Every other solution adds an orthogonal nullspace vector. In 3+1 let $G=(A^tA)^{-1}$, indexed by constant, t, x, y, z. In the spin-up row the two scalar targets are $(-1,h,0,0,h)$ and $(0,0,h,-ih,0)$. Its minimum squared norm is

$$
a h^2+2bh+c,\quad
a=G_{11}+G_{22}+G_{33}+G_{44}+2G_{14},\quad
b=-G_{01}-G_{04},\quad c=G_{00}.
$$

The infimum for positive h is $c-\min(b,0)^2/a$. This bound already allows arbitrary complex coefficients. Omitting some predecessors cannot improve it. The same obstruction covers the opposite 3+1 chirality when the spin label is reversed, since complex conjugation of the transverse target leaves its real quadratic form invariant.

[witness.py](witness.py) searches numerically, then reconstructs each selected event's entire causal past using exact rational Minkowski inequalities on the represented binary coordinates. It recomputes the inverse Gram matrix and bound with rational arithmetic. Each of the 36 samples has a certified row with squared norm **at least 1.019** even after optimizing h. [witness.txt](witness.txt) records N, history index, zero-based event index, past size and the rounded-down thousandfold lower bound. A numerical search failure cannot silently pass the replay. The witness proves a finite-instance obstruction for the supplied sample coordinates, without generalizing to every random interval.

[Full numerical scan](row.txt) includes every full-rank event with at least $2d+2$ predecessors. In 3+1 at N=512, even with supplied positions, 862 of 2,899 tested events exceed one by more than .0001 at the density step. Allowing independent positive steps leaves 534 failures. This all-row tally uses floating point. In 1+1 with supplied coordinates, optimizing h still leaves a violation in 11 of 12 histories at N=512. The count-based frame has numerical violations in all histories. These statements do not forbid dropping more boundary events, changing the contact or taking a limit in which only averaged affine consistency is required.

## The actual transport test

[weyl.py](weyl.py) implements a specific candidate on the same 72 intervals. Its frame options are deliberately unequal in information.

* **Counts.** Estimate past and future tip proper separations as $p=2[(1+n_p)/(N+2)]^{1/d}$ and f by the future count. Set $u=(p^2-f^2)/4$, $t=1+u$, and use $r^2=t^2-p^2$ as a regression feature. From the rows of the joined causal profiles $[R,R^t]$ project out $1,u,u^2,r^2,u^3,ur^2$. Use the leading $d-1$ left singular directions, normalized to the spatial component variance $d/[(d+1)(d+2)]$ for this assumed uniform unit-radius diamond. The code checks a gap at the truncation. This is a global geometric prescription using both past and future counts, with a chosen dimension and calibration. Field propagation on that fixed geometry is retarded. Geometry reconstruction is not an online past-only update.
* **Given.** Use the actual embedding coordinates. For scoring the counts branch only, align true spatial probes with its axes by one orthogonal Procrustes map with no rescaling, allowing a reflection. That optimistic alignment cannot establish a physical choice of handedness.

Use $h=(V/N)^{1/d}$. Select the latest $2d+2$ predecessors by frame time, including ties. Fit their spinors to a constant and the scaled coordinates $(X_i-X_j)/h$ by ordinary least squares. Subtract the fitted intercept from the current spinor, then add the fitted temporal coefficient and Pauli-contracted spatial coefficients. This is exactly the minimum-norm row on that restricted stencil. Insufficient or rank-deficient rows are independent initial data, with $D_{jj}=I$. Derivative tests use active rows only. The full inverse and CAR tests include the initial rows.

For unit charge multiply each earlier-to-later coefficient by a parallel transporter. The [pilot](test.py) uses straight phases from the embedding on all comparable pairs. In [car.py](car.py) only covers receive the shared $qF=1.3$ phase. Sum products along saturated paths by triangular recursion and use the phase of that sum, checking nonvanishing before division. This uses the same cover input even for long hops. Both prescriptions transform as $U_{ij}\to g_j U_{ij} g_i^*$. Site covariance, triangular inversion and incomparable zeros are checked on the matrix subset. A moving response can depend on the external field. For N=512 in 3+1 the two counts-frame straight-phase responses change by .167 and .124 in relative Frobenius norm.

**No sea from this determinant.** Every finite D here has determinant one. A nonidentity triangular permutation term would require at least one strictly positive index displacement with zero total, impossible. The same argument for invertible field-independent contact blocks gives their determinant product. Consequently using this retarded determinant alone as a Grassmann weight produces zero link response, even though K changes. This says nothing about an independently supplied quantum state, a closed contour, or boundary identifications.

## Can positivity be repaired?

The original rows fail in all 48 full CAR checks, covering both frames, both fields (zero or cover-gauged), both dimensions, all three sizes and histories 0 and 1. For example in 3+1, N=512, counts, history 0 with cover phases, the minimum CAR eigenvalue is −29.8975 and 248 eigenvalues are below $-10^{-8}$.

For each nonzero block set $w_{ji}=\|L_{ji}\|_2$, $r_j=\sum_i w_{ji}$ and $c_i=\sum_j w_{ji}$. Replace each block by $L_{ji}/\sqrt{r_j c_i}$. The squared output at j is bounded by $\sum_i w_{ji}\|x_i\|^2/c_i$ by weighted Cauchy–Schwarz. Summing over j proves contractivity. This repair uses future incidence in the column normalization. It preserves charge covariance and strict support. It passes the 48 positivity tests, raising that example's minimum to +.22791. But it leaves a median .853 dimensionless response to a **constant** field on those N=512 counts geometries. It loses the massless mode.

## Wave and extra-mode diagnostics

Use the supplied position probe $e^{ik(\hat n\cdot x-t)}$ with both signs along every spatial axis, for k of 1 and 2. Apply D to the appropriate unit spinors. Divide the RMS residual by $2kh$, the continuum wrong-branch amplitude. The desired and opposite helicities should give zero and one. In 1+1 use the two directions instead. Neither construction passes the 1% test on both waves in any history.

| N=512, median | Active events | Right k=1 | Opposite k=1 | Right k=2 | Repaired right k=1 |
|---|---:|---:|---:|---:|---:|
| 1+1 counts | 479 | 1.206 | 1.443 | 1.235 | 5.154 |
| 1+1 given | 479 | .152 | 1.003 | .308 | 4.724 |
| 3+1 counts | 240.5 | .810 | 1.064 | .822 | 1.691 |
| 3+1 given | 240.5 | .180 | .987 | .339 | 1.539 |

All eigenvalues of D are one, so an eigenvalue count cannot serve as a dispersion measurement. [test.txt](test.txt) gives smallest and largest singular values of D, counts below .1 and .01 in sampling units, and the sum of their logarithms. [car.txt](car.txt) gives maximum squared component row norm of L, smallest CAR eigenvalue, negative count, smallest singular value of D, count below .1 and log product. At N=512 in 3+1 with counts and cover phases, 8 and 4 singular values are below .1 in the two histories. The repair gives zero in each. These counts measure finite forced responses including boundary sensitivity. They cannot count physical species.

For static high momenta, vary $kh$ from $.6\pi$ to $1.4\pi$ in 17 steps on each signed axis, minimizing the active-row RMS over a common unit spinor at each wave. No original sample triggers the .1 warning. [controls.py](controls.py) detects the zero at $\pi$ on the naive spatial lattice. On a full periodic grid of 16 modes per spatial axis the symbol $H=\tau_z\otimes\sum_i\sigma_i\sin p_i$ has 2 and 8 zero momenta, with vanishing signed orientation sum in each chirality block. Adding $\tau_x\otimes I\sum_i(1-\cos p_i)$ leaves one zero and mixes chiralities. For one momentum, propagating six slices with $e^{-iH}$ gives positive CAR of rank equal to the initial spin count. These are diagnostics on a supplied lattice. A finite irregular interval lacks its Brillouin zone. Missing a high-frequency axis zero while failing the desired low-energy branch gives **no evidence of a doubler-free physical spectrum**.

## Charges and the three-family target

Spin and handedness enter the stencil. Unit gauge charge enters the connection. For comparison [controls.txt](controls.txt) enumerates the even exterior occupancies of five binary modes, a Spin(10)-type chiral 16 target. With the first three slots color and the last two weak, assign $6Y=-2n_c+3n_w$. For left-handed labels the resulting multiplicities are $6,3,3,2,1,1$ at $6Y=1,-4,2,-3,6,0$. The sums of Y and its cube vanish. So do the net color orientation count and the two mixed quadratic-index sums. There are four weak doublets. All these arithmetic tests persist for one, two, three or four copies. Three copies give 48 labels by input alone. The code does not supply a Spin(10) gauge sector, dynamical chiral measure, mass generation, anomaly inflow or a family-number mechanism.

**Time.** Tip duration two and density normalization are supplied. Counts produce a coordinate estimate on a fixed interval. Retardation assumes orientation. **Distance.** The count frame borrows the spatial variance of the target diamond. The other frame uses the coordinates directly. No absolute length emerges and a background metric with the same records remains allowed.

Run `bash spin/replay.sh` from LAW-0188 with the parent requirements and Lean 4.19. [Spin.lean](Spin.lean) proves the displacement, row-bound and family arithmetic steps. [guards.py](guards.py) uses Z3 for the optimized quadratic inequality, positivity implications, bounded determinant controls and a family rival. The CAR congruence and Schur bound are analytic. The rational witness computation is separate. The local hashes distinguish the pre-score design, the positivity extension and the subsequent optimized-row challenge.
