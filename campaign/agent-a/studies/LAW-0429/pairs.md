# What can move when one particle is trapped?

[Two-particle code](pairs.py) · [Direct checks and partition functions](pairs.log) · [Experimental test](experiment.md)

Use energy units J and write u for attraction in those units. Freeze a real signed optimum with $A^2=16I$ and let $C_{ij}=A_{ij}^2$ be the ordinary unsigned support. Place two distinguishable particles in a separate empty realization with the same hopping. This avoids treating a doubly occupied orbital as a state of spinless identical fermions. A filled background or a finite-density interacting fluid would require a new calculation.

## The pair resolves the missing geometry

Let $T=-A\otimes I-I\otimes A$, P the span of coincident states $|i,i\rangle$, and $H_2=T-uP$. The free eigenvalues lie in {−8, 0, 8}. Direct multiplication gives

$$
T^3=64T,\qquad PTP=0,\qquad PT^2P=32I+2C
$$

on the pair subspace. Both hopping signs occur twice on moving the pair. For complex resolvent energy E outside the spectrum and a support eigenvector of eigenvalue c, the free projected resolvent is

$$
r_c(E)=\frac{E^2-32+2c}{E(E^2-64)}.
$$

The free spectral weights at −8, 0, 8 are $(16+c)/64,(16-c)/32,(16+c)/64$. The exact interacting resolvent at coincident endpoints is $r_c/(1+u r_c)$ by the resolvent identity. Thus visible energies satisfy

$$
E(E^2-64)+u(E^2-32+2c)=0 .
$$

Cancel common factors before counting modes. At c = 16 the surviving equation is $E^2+uE-64=0$. At c = −16 the only visible energy is −u. When u is zero only the free poles survive. Decoupled states do not appear in the projected measurement. The numerical calculation forms a separate three-dimensional rank-one perturbation for each c. Dummy poles with zero weight cancel when computing the change in the partition function.

For u > 0 one observed bright energy determines its support eigenvalue by

$$
c=\frac{32u-uE^2-E(E^2-64)}{2u}.
$$

A complete phase-resolved matrix of projected resolvents can recover the support directly by inverting the same relations, provided the ports are identified and the required inverses exist. Energies alone do not name sites. This is a conditional inverse measurement of a network whose one-body spectrum has collapsed to two values. It does not select the network from empty space.

In the three-dimensional witness the highest support eigenvalue at wave vector q is $16\prod_{j=1}^3|\cos(q_j/2)|$. This follows from the two by two all-ones port matrix times the product of three translation sums. It equals $16-2|q|^2+O(|q|^4)$ near zero. The lowest pair band starts at $E_* =(-u-\sqrt{u^2+256})/2$ and rises by

$$
\frac{4u}{3E_*^2+2uE_*-64}|q|^2+O(|q|^4).
$$

It is dispersive, with a quadratic minimum. This gives mobile composites in a chosen extended graph. There is no derived common light cone. The isolated particle has no long-distance transport and the pair dispersion depends on u. The cell unit and $J/\hbar$ remain inputs.

## Does pair mobility select an extended graph?

For any positive inverse temperature b and attraction u, consider the trace $Z_2=\operatorname{Tr}\exp[-b(T-uP)]$ for exactly one distinguishable pair. Restrict the following comparison to bipartite supports with $A^2=16I$, the same N and N divisible by 32. In this subclass **disconnected complete bipartite cells maximize the trace**.

The free contribution is $N^2\cosh^2(4b)$ for all candidates. In the imaginary-time ordered expansion each insertion of uP carries a positive coefficient. Cyclicity combines the end intervals of the trace. Between insertions the projected kernel is

$$
Pe^{-sT}P=\cosh^2(4s) I+\frac{\sinh^2(4s)}{16}C .
$$

This follows by taking the entrywise square of the real one-body kernel. Every contribution is a nonnegative linear combination of closed-walk counts $\operatorname{Tr} C^k$. Odd traces vanish by bipartiteness. For $j\ge1$,

$$
\operatorname{Tr}C^{2j}\le16^{2j-2}\operatorname{Tr} C^2=N16^{2j-1}.
$$

The inequality uses $|c|\le16$. Complete bipartite cells reach every bound. The fourth-power coefficient is strictly positive from the four-insertion term. Equality requires every eigenvalue to be 0 or ±16. Every connected regular bipartite component has a simple largest eigenvalue and its negative. Rank two then forces the bipartite adjacency block to have rank one. It has no empty row or column and only 0/1 entries, hence is all ones. Degree 16 fixes the cell. A Hadamard signing exists, so this bound is attained.

This is a statement about the free energy of an individual candidate in a specified probe ensemble. It does **not** settle the full graph ensemble with a finite density of mobile pairs, nor exclude nonbipartite rivals. It shows why mobile probes by themselves do not fix the selection problem.

## Checks

For u = 8 and b = 1 on 256 sites the natural log of the trace is 18.172637847 for the cells and 18.172305554 for the three-dimensional example. The difference is small. At $s=2$ the latter has probability .06914618 to find both particles together beyond two hops from their launch site. The cells have zero such probability by construction. The [replay](pairs.log) compares 24 time evolutions to direct two-body matrix propagation and three traces to full diagonalization. The initial direct implementation omitted the multiplier u on the interaction. The comparison caught the error and the corrected implementation passes.
