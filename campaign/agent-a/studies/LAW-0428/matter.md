# A change in particle number reverses the effect of a cut

[Plan for the equilibrium calculation](matter-plan.md) · [Code](matter.py) · [Output](matter.log) · [Experiment](lab.md)

## One microscopic interaction

Consider N source orbitals $a_i$ and N receiver orbitals $b_i$ with cyclic indices. A binary variable $x_i$ selects the only receiver to which source i can hop, either i or i+1. It can describe a reversible switch with a slow configurational degree of freedom. The candidate effective law has spinless, noninteracting fermions with energy scales $J>0,m\ge0$,

$$
H_x=m\sum_i(a_i^\dagger a_i-b_i^\dagger b_i)
-J\sum_i(a_i^\dagger b_{i+x_i}+b_{i+x_i}^\dagger a_i).
$$

The switches have equal bare energies and equal a priori measures. Work at thermal equilibrium with switches allowed to change. A constraint $x_0=1$ removes the previously allowed $a_0$ to $b_0$ interaction. It activates the alternative because one outbound interaction per source is an assumption. Simply cutting a wire without reassignment is a different intervention. The mirror control pins $x_0=0$. The two clamps must be randomized, with the system allowed to re-equilibrate after each. No outcome selection.

The number of incoming links and the number of imbalanced receivers are

$$
n_i=1+x_{i-1}-x_i,\qquad D=\sum_i(n_i-1)^2 .
$$

There are D/2 empty receivers and D/2 with two incoming links. Each change of switch direction is one domain wall. The outbound rule gives $\sum n_i=N$ even when D is large. Global conservation alone has no preference for a distant repair.

## Selection by filling the energy levels

The source-to-receiver matrix has a single 1 in every row. Its column Gram matrix is diagonal with entries $n_i$. Squaring the one-body Hamiltonian h or using singular vectors gives the paired energies $\pm E_{n_i}$ with

$$
E_r=\sqrt{m^2+rJ^2},\qquad r=0,1,2.
$$

Pair zero singular values globally. A receiver with two inputs has a bright and a dark source combination. At half filling K=N the N lowest energies sum to

$$
E_{\rm gs}(x)=-N E_1+\Delta D,\qquad
\Delta=E_1-\tfrac12(E_0+E_2)>0 .
$$

This is strict concavity in r. The balancing energy has now been derived **within the model** without a spring or a receiver penalty fitted to the repair. At $m=0$ each defect costs $(1-1/\sqrt2)J$. The first pair costs $(2-\sqrt2)J$. All-right is the unique switch ground configuration after the right clamp, since D = 0 requires every neighboring pair to agree. The fermion ground state can have degeneracies in other switch sectors.

The same inequality holds as an operator lower bound for the block-diagonal matter term even for a coherent state of the switches, provided the matter number is N. Thus $\langle H_{\rm matter}\rangle+NE_1\ge\Delta\langle D\rangle$. Equality requires the appropriate matter ground subspaces. This excludes any switching terms, reservoir energy and clamp work from the measured matter energy. The bound does not assume the matter actually follows the instantaneous ground state.

**A hole reverses the first pair's energy.** For $a=D/2$, the lowest K levels fill up to a levels at $-E_2$, then up to $N-2a$ at $-E_1$, then the remaining negative or zero levels at $-E_0$. On going from zero to one pair, every $1\le K<N$ gains $E_2-E_1$ in energy magnitude. At K = N−1 each further pair costs $2\Delta$. For N even and K = N/2 the ground energy decreases with each additional pair until a = N/2. The pinned ground pattern alternates. The distant switch at any odd offset is now reversed. Bare site energies alone do not give this effect. It comes from the single-particle spectrum and exclusion. Free bosons occupying only the lowest mode do not pay the half-filled fermion penalty.

The alternating state has **more local defects and lower total matter energy** at this filling. A positive energy-per-defect conversion of the [dynamical bound](bound.md) is justified here only at half filling.

## What the spectrum does determine

Within this family,

$$
D=\frac{\operatorname{Tr}(h^4)/2-N(m^2+J^2)^2}{J^4}.
$$

This follows by summing $(m^2+n_iJ^2)^2$. When the family and scales are known the total imbalance is spectral. Moving the walls without changing their number preserves every energy. Even the two perfect patterns are isospectral. The spectrum cannot specify which port has moved, nor a length in metres. The claim is conditional on the prescribed bipartite allocation and known J and m. Compare the [single-edge counterexample](spectrum.md).

## Clocks and operational range

A single probe on a receiver in a separate, empty copy of the frozen configuration has transition probability to the source subspace

$$
P_i(t)=\frac{n_iJ^2}{E_{n_i}^2}\sin^2(E_{n_i}t/\hbar)
$$

with zero for an isolated site. The initial escape curvature in units $2J^2/\hbar^2$ is $n_i$. Equivalently the initial energy spread in units J is $\sqrt{n_i}$. A redistribution therefore changes local rates while conserving the sum of the squared spreads. At m = 0 the bright oscillation frequency relative to a singly occupied receiver is $\sqrt2$ for two inputs. An empty receiver has no oscillation. Averaging the curvature measures $\langle n_i\rangle$. Squaring a mean is insufficient for $\langle D\rangle$. Measure joint occupancies or the fourth spectral moment. The formula describes a separate probe or an equivalent one-body response with Pauli blocking accounted for. It does not predict a universal atomic clock shift.

A direct source-to-receiver hop is one step if selected, absent otherwise. In a frozen configuration there is no alternate path from that source to the other receiver since the sources each have degree one. The ring is a graph of **eligible** interactions, not a connected path through the instantaneous matter links. A reallocation mechanism, permitted switch dynamics and equilibration bath are additional physical inputs. The observed response at offset five is a change of a distant adjacency. It is not a signal traversing five active fermion links.

## Temperature and conserved number

For a switch distribution equilibrated with the grand canonical fermions at zero chemical potential let $\beta=1/(k_BT)$, $A_r=2\log[2\cosh(\beta E_r/2)]$. The trace over matter gives log weight $NA_1-bD$ with $b=A_1-(A_0+A_2)/2$. Each opposite wall costs b in log probability. Positivity follows from the decrease of $\tanh y/y$ for positive y. Set $z=e^{-b}$ and $u=(1-z)/(1+z)$. Counting even wall sets with the first switch fixed gives

$$
P(\text{full repair})=\frac{2}{(1+z)^N+(1-z)^N},\qquad
P(x_j=1\mid x_0=1)=\frac12\left[1+\frac{u^j+u^{N-j}}{1+u^N}\right].
$$

For instance at N = 12, m = 0 and βJ = 10, the opposite switch follows with probability .756387 and the entire ring repairs with probability .549382. At fixed nonzero temperature and J the opposite-site contrast vanishes as N grows. The zero-temperature and large-size limits cannot be exchanged casually.

**For exactly K particles**, use the coefficient of $y^K$ in

$$
\prod_{r=0}^2[1+2y\cosh(\beta E_r)+y^2]^{c_r},\qquad
(c_0,c_1,c_2)=(D/2,N-D,D/2).
$$

Multiply by $\binom ND$ for even D and normalize. At fixed D all wall sets are equiprobable. The chance of disagreement at offset j is the fraction of sets with an odd number of walls in the first j positions, calculated by a hypergeometric sum. The grand canonical and canonical predictions differ substantially near zero modes.

|K of 24|m/J|βJ|Follows pin at offset 5|Follows at offset 6|Mean D|
|---:|---:|---:|---:|---:|---:|
|12|0|20|.999429|.999413|.002154|
|11|0|20|.469730|.454585|2.000398|
|6|0|20|.017200|.982313|11.934738|
|12|0|10|.848556|.844650|.609348|
|6|0|10|.391679|.601905|10.028505|
|12|1|20|.510801|.508057|3.312809|
|6|1|20|.102119|.895139|11.599069|

The [raw output](matter.log) gives more digits. For the one-hole zero-temperature limit D = 2 and the offset-five probability is $1-35/66=31/66$. A particle-number error can dominate the experiment.

The [replay](matter.py) diagonalizes all 4,096 one-body Hamiltonians at each mass. The fixed-number extension sums elementary symmetric polynomials of the single-particle weights and separately uses the wall-count formula. It followed the initial equilibrium calculation. The filling contrast is exploratory. These are exact finite-model predictions evaluated numerically. No measured sample or priority claim.
