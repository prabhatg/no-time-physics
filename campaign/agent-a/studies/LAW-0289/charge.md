# A precise confinement comparison

Use the [LAW-0287](../LAW-0287/model.md) projected lattice on the infinite cover, with integer tensions of finite support, force zero, and parity equal to the prescribed center defects at every vertex. Take the unscreened electric term alone, $J\sum_b m_b^2/2$. Two separated odd sources are inadmissible by the earlier layer law. Put four defects at the corners of an R by h rectangle in the xy plane.

**Exact minimum.** Project the odd bonds onto xy, collapsing parallel projected edges modulo two. Pure z edges cancel from incidence. Write A, B and D for the degrees modulo two of the projected horizontal, vertical and diagonal graphs. Modulo two the x and y forces imply A+D=B+D=0. Total incidence is A+B+D. Thus each graph separately has odd boundary exactly the four corners. Projected odd edge count never exceeds the original squared cost.

* The two horizontal rows need 2R bonds. The two vertical columns need 2h.
* Each component of the diagonal graph decomposes into paths pairing its odd vertices and cycles. Each step changes x by one. For h=1 the same-end corners have opposite checkerboard colors and cannot pair by diagonals. Hence two paths each span at least R. For h=R every pair of distinct corners is at least R diagonal steps apart.
* For h=1 take R adjacent unit squares with alternate signs. Each square has +1 perimeter and −1 diagonals before the sign. Internal sides cancel. For h=R run straight chains of +1 along the four sides and −1 along the two diagonals. At integer crossings both lines balance separately. All intermediate parities are even, the corners odd. Only one axial copy is needed.

Consequently the minimum is **J(2R+1)** on the strip and **3JR** on the square. The strip has exact tension 2J per unit increase of R. [Witnesses](charge.log) reach R=32. [Z3](charge.py) excludes cheaper parities for the first five geometries on open boxes with two z layers, using projection before solving. The path proof gives the unbounded result.

This is a static energy for two dipoles. There is no inferred SU(3) representation, asymptotic freedom, hadron spectrum or Polyakov-loop transition. Adding independently available odd matter at energy M per charge supplies an upper bound 4M by screening all four defects at the corners with m=0. That control changes the allowed matter sector. The bare linear energy does not persist to arbitrary separation in that rival.

## Mobility checks

The sourced gravitational vector constraint is distinct from the old link force. Merely attaching a momentum label does not relax the latter. In the old sector the elementary odd hop remains forbidden, and the paired quartet still winds at order 2L with the stated vacuum moves. In a fixed segment-trace projection the elementary square hop is absent. On the untwisted even rail the parity-dressed SU(2) uses equality of the two pair hopping operators. Independent electromagnetic phases or species-dependent momentum couplings need not conserve it. The new continuum charged doublet can carry momentum, but this report provides no embedding of the discrete quartet into its constrained physical Hilbert space. The inherited half-filled stiffness therefore remains a separate result.

The missing band velocity of a restricted charge would not imply successful cold dark matter. A pressureless component in an expanding metric must develop momentum in a potential gradient to fall and cluster. With the ordinary dust equations a velocity fixed identically to zero in a chosen frame requires zero spatial force there. An external holding stress would itself gravitate. Comoving coordinates for geodesic dust do not establish microscopic immobility. No relic abundance, perturbation growth or galactic lensing prediction is supplied.
