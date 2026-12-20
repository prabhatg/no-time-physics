# When a recorded event is also the load

[Design](protocol.md) · [Canonical enclosures](budget.log) · [Direct trace and lags](material.log) · [Phase and transport](spectral.log) · [Independent device](device.md) · [Correlated attack](cross.md) · [Apparatus cost](cost.md)

## Why the classical stable control can fail

In [0366](../LAW-0366/response.md), the probability of a mark was itself the mechanical load. A physical force meter might instead act on the individual observable that produces the mark. Take 512 conserved pilots assigned to 64 material cells, with zero-load weight proportional to $1/\prod_i K_i!$ at fixed total. At each occupancy k a separate equilibrium register has the same unstrained spectrum. Its binary projector $P_k$ has thermal mean $p_k=\min(1,4/(k+1))$. For compression e set
$$
 H_k(e)=H_0+e[g(P_k-A)+a(k-8)I]+Be^2 I/2 .
$$
A is the undeformed mean p, B=.04, a=0 for the primary case, and g sets the energy scale. All quoted material numbers set β=g=1 in thermal units. Cells are reference volumes. Pilot translation in a continuously deforming phase volume, a nonlinear contact term, or an extra load on the host changes this prediction.

Differentiate the canonical partition function, first tracing a register at fixed k, then summing over k. The isothermal modulus at unit RMS strain mode q is
$$
 M_q=B-\beta C_q-\chi,\quad
 C_q=\operatorname{Var}[\sum_i r_i (g p_i+a(K_i-8))]/64,\quad
 \chi=g^2 E_K\int_0^\beta\langle\delta P_k(-is)\delta P_k\rangle_k\,ds .
$$
Use imaginary evolution $e^{sH_0}P e^{-sH_0}$. The first subtraction describes redistribution of the pilots. The second is the internal response at fixed occupancy. Conditional independence of registers makes this second term common to all modes. The mobile and uniform values of C at a=0 are .0295921620 and .0042629580. A commuting sharp gate gives $\chi=\beta g^2 V$ with $V=E[p(1-p)]=.2207381010$. That is already much larger than B. Merely adding classical shot noise to an unchanged mean force would miss the effect. Such externally generated marks do not satisfy the operator coupling assumption.

## How much energy must an ideal read deposit?

Use the unobserved-outcome projection channel $\rho\mapsto P\rho P+(1-P)\rho(1-P)$ on a fresh preparation. The immediate average change in register energy is
$$
 W=E_K\langle[P_k,[H_0,P_k]]\rangle_k .
$$
This follows by expanding the two products and using $P^2=P$. The inequality of [Falk and Bruch, in the form of Eq. 5 here](https://arxiv.org/pdf/2106.00500) gives
$$\chi\ \ge\ \beta g^2 V\,\Phi(\beta W/(4V)),\qquad \Phi(y\tanh y)=\tanh(y)/y.$$
The statement uses the centered projector. For each pair of distinct energy levels i,j with positive gap Δ, its variance weight is $(\rho_i+\rho_j)|P_{ij}|^2$. Set $y=\beta\Delta/2$. The susceptibility per such weight in units βg² is $\tanh(y)/y$, while βW per weight is $4y\tanh y$. Diagonal and degenerate terms have the zero-frequency limits. The weights include the conditional occurrence probabilities. Convexity of Φ gives the bound. A spectral diameter D also implies $\chi\ge\beta g^2 V\,\tanh(\beta D/2)/(\beta D/2)$.

The available mobile stiffness is $b=B-C_{\rm mobile}=.0104078380$ in these units. Positive equilibrated stiffness requires, to the shown precision,
$$W>18.72639034\,k_B T,\qquad D>42.41766656\,k_B T.$$
These are separate necessary inequalities on this product realization. The nonnegative unmeasured probabilities and empty cells are included. [Arb](budget.py) sums the full conditional binomials and brackets both roots. The [Lean proof](Work.lean) independently gives a weaker spectral inequality $\chi(V+W/4)\ge V^2$ at β=g=1, yielding W above 17.8434. It uses $\sinh x\ge x$ to bound each spectral atom and a quadratic tangent to sum them. The stronger numerical limit uses the published convexity theorem.

**Single transition.** For a two-level register set $t=\tanh(D/2)$ and $u=(1-t)/2$. Use the identity for saturated sites and otherwise take a rank-one projector with ground overlap $z=(p-u)/t$. Prepare a different gate angle for each k at a known temperature, then hold it fixed while straining. Feasibility needs $D\ge\ln(513/4-1)=4.84615\ldots$. The D=4 rejection comes from a very rare occupancy. It is an exact-support statement, not a practical discovery test. With $R=E[z(1-z)]$ over unsaturated terms including their occurrence weight, $W=2DtR$ and
$$
 \chi=V-\left(1-\frac{2t}{D}\right)\frac{W}{2Dt}.
$$
This equality follows for any single nonzero transition frequency. The off-diagonal variance is determined by W. The diagonal remainder gives the population term. For the calibrated qubits, $\chi=\Phi(y\tanh y)V+(1-\tanh y/y)(S/4-V)/\sinh^2 y$, $S=\Pr(k\ge4)$ and $y=D/2$. It decreases throughout the feasible range. The first factor decreases by differentiation. For the second, $y\tanh^2 y<(y-\tanh y)(1+2y\coth y)$ at $y\ge2$ since the right side exceeds $(y-1)(1+2y)>y$. Thus both crossings are unique. The qubit mobile crossing almost saturates the general lower bound.

|Gap D|W per read|Internal χ|Uniform M|Mobile M|
|---:|---:|---:|---:|---:|
|6|2.6335|.073342|−.037605|−.062934|
|12|5.2976|.036790|−.001053|−.026382|
|24|10.5954|.018395|+.017342|−.007987|
|40|17.6590|.011037|+.024700|−.000629|
|48|21.1909|.009197|+.026540|+.001210|
|64|28.2545|.006898|+.028839|+.003510|

[Direct trace](material.py) diagonalizes the loaded qubits and extracts the coefficient of total occupancy 512 by polynomial convolution. The frozen finite differences pass 10⁻⁷. After complete internal equilibration but before the first walker update, stiffness has already dropped by χ. Apply the reversible rule of 0366 to the traced site free energies. For the periodic cube use a fair choice among incident bonds, followed by a palindromic sweep over all disjoint matchings so every bond refreshes. At zero load each walker stays with probability 1/2 and otherwise moves to a random neighbor. Stationarity predicts $M_q(t)=B-\chi-[C_q(0)-C_q(t)]$. At D=24 the lowest wave first goes negative at layer 480 on the ring and 7 on the cube, the staggered one at 1 on both. The two geometries have different physical wavelengths in edge units. Complete internal equilibration before each hop is a reservoir assumption. No common layer duration has been derived.

**What a calorimeter measures matters.** [The separate-device audit](cost.md) constructs feedback that restores the battery and probe on Gibbs inputs, with a remaining pointer. An energy-diagonal imitation can match all passive counts with no comparable excitation. Test repeatability and retain the relative phase history. The bound is neither minimum net work per tick nor a universal mass assigned to information. Moving energy from a nearby battery to the register also does not increase the isolated total exterior monopole.

**Collective readout.** The [independent construction](cross.md) extends the bound by tracing across modes. Conditional pair independence and stability in every strain direction force the sum of separate single-site injections divided by 64 above 18.5190, even with interactions. This allows cross susceptibilities. Two fixed-spectrum devices have the same unloaded binary distribution and linear spectra, yet separate injections of 21.19086 per site can coexist with simultaneous injection 16.51360. If each Hamiltonian term touches at most two measured sites and no dynamics intervenes, expansion of the dephasing maps gives $J=S/2+F/4$, for joint energy J, sum of separate energies S and global parity-flip energy F. Gibbs passivity then gives $J\ge S/2$. A three-site term can reduce the factor to one third. These are restrictions on measurement and Hamiltonian structure.

## Measuring the hidden sign without trusting a density meter

Write $d_1=E[\Delta p(\mathrm{Bin}(511,1/64))]$. Replacing a by $-2d_1-a$ reflects the one-particle amplitude without changing its square. The internal susceptibility is unchanged at zero load. Under opposite compressions of two material halves, net incoming minus outgoing pilots in the first half equal its final count minus its initial count by continuity. The direct trace gives **+14.42057 or −14.42057 per unit strain**. Follow the boundary of the same material cells. A fixed laboratory volume can add a convective term. A counting detector that removes a pilot invalidates the census.

A second method uses three **distinct** cells. At a=0, β=g=1, the mixed derivative $\partial_i\partial_j\partial_k F$ equals the connected third moment of the three binary records. Each distinct derivative inserts one conditional mean. There is no same-cell imaginary-time correction. Any additive, pilot-independent host energy involving at most two of the cells cancels identically. Read the stress in one block of 22 while independently straining two disjoint blocks of 21. The [exact combinatorial extension](device.md) predicts .000384272 versus .000997288 per cell in the first block. This exploratory amplification preserves the contrast at fixed block fractions in the large-system limit. A cubic test restricted to fixed total volume is susceptible to an unknown local cubic term. A genuinely three-block background can imitate the new signature. An empty-pilot control must keep that background fixed.

An interferometer can also read only the gate phase on one arm. For $U_\theta=e^{-i\theta P}$ the complex fringe factor is $1+(e^{-i\theta}-1)\langle P\rangle$. At θ=π/2 its imaginary slope is the negative gate slope. At D=48 the nonuniform gate slope is $-.029592162-\chi$ for a=0 and $+.021177573-\chi$ for the reflection. The opposite signs survive the common internal correction. A path-distinguishing memory can remove interference. The phase reference and independent launch count are required.

## The same operator in a closed pulse and in charged motion

For stationary ρ, expansion of $U_\theta$ gives $\Delta E=W(1-\cos\theta)$ for an ideal instant kick. The phase is action divided by ℏ in radians. At a sudden positive step $+egP$, the initial curvature of the positive stress **drop per strain** is $g^2 W/\hbar^2$ from the nested commutator. At a single nonzero frequency the full closed linear drop is $g^2 W[1-\cos(Dt/\hbar)]/D^2$. The isothermal population term requires thermal contact. These are familiar spectral sum-rule mechanisms, separate from the slow walker layer. [Closed tests](spectral.log) match all eight qubit phases. A square π pulse of duration $2\hbar/D$ delivers only .626 of the impulsive energy. A pulse of duration $.25\hbar/D$ delivers .984. This is a finite-bandwidth limitation.

The [transfer calculation](spectral.py) uses a one-particle ring with identity charge, supplied Peierls phase and a diagonal SU(3) holonomy, then changes basis independently at each site. Occupation projections commute with charge. The table in the log tests an additional staggered potential and compares the same phase per action against a 2% rival. In the twisted homogeneous case a π/2 kick would miss the deposited energy by .01359 in hopping units under the rival. This is a dimensionless protocol conditional on a supplied quantum law. No measured value of Planck's constant or new non-Abelian dynamics follows. A separate dynamical two-state gauge link respects the joint Gauss constraint with a fixed background charge and gives gap 2.15407 in its physical subspace.

For local occupations define $D_{ij}=\langle[P_i,[H,P_j]]\rangle$. Charge conservation gives zero row sums. Thermal passivity makes D positive semidefinite. Pair-kick tomography gives a second spatial reading using the quadratic form of its pseudoinverse on $e_i-e_j$. In a uniform eight-cycle its ratio to the adjacent reading is $d(8-d)/7$. All four prepared rings pass all 28 distances to 1%, with a supplied ring topology. This is not general metric reconstruction. In the frustrated triangle the long squared distance is 3.28157 against 3.05842 for the sum of the short ones. The square root still has the Euclidean triangle inequality. One nonzero hopping at .846664 is invisible to this edge response. Thus even an accurately measured energy matrix need not define graph adjacency or physical length.
