# Confinement with magnetic moves

**Scope.** Use the original [compact Hamiltonian](../LAW-0287/model.md), with cutoff four, no mobile screening matter, and $-h[S(2w)+S(-2w)]$ per translated vacuum move. Each link parity is conserved separately. Compare the vacuum component to the component of the alternating xy string of [LAW-0289](../LAW-0289/charge.md) of width one and length R. The latter has horizontal copy-zero bonds on both rows, two vertical end bonds, and both diagonals per square odd. This specifies much more than four endpoint charges. The answer need not minimize over all parity sectors.

## Three-dimensional strong coupling

At h=0 saturating the electric bound within this parity pattern forces zero on all even bonds and ±1 on every odd bond. Corner force balance fixes each end triangle up to sign. At an interior boundary the transverse force makes the two incident diagonals opposite and the horizontal equation then fixes the next horizontal. Thus there are two overall signs. No move or two moves connect those signs at large R, since their difference has support $4R+2$ and each undoubled stencil has at most 38 bonds. In particular use R≥20. The vacuum is nondegenerate. A permitted directed move costs $2J(\|w\|^2+\sigma m\cdot w)$ with $\sigma=\pm1$. Different directed moves reach distinct states for boxes large enough to avoid wrapping. The vacuum shift cancels identically on disjoint translates. Thus the coefficient of $h^2/J$ in the excess potential is

$$\sum_{w,\sigma}\left[\frac{1}{2\|w\|^2}-
\frac{\mathbf{1}_{|m+2\sigma w|\le4}}{2(\|w\|^2+\sigma m\cdot w)}\right].$$

Here the cutoff is componentwise. [Exact rational enumeration](bulk.py) uses the [same nine stencils](stencil.py) and generates all possible overlaps by matching oriented bonds and copy. A translated local neighborhood away from the two ends repeats up to global sign, which interchanges the directed summands. The stencil spans at most two cells, so adding a unit length once the ends separate adds a fixed coefficient. Comparing R=20 to 21,22,24,28,32,40 gives the same answer. Contributions per step are −1/7 and −1/48 for xy squares, +1/44 for the xy shear, −2/105 for xz copy zero and zero otherwise.

$$\sigma_{\rm fixed}/J=2-\frac{2957}{18480}(h/J)^2+\cdots.$$

This is a **coefficientwise** large-R statement from finite-box perturbation theory. There is no bound here on the uniform remainder or on continuation to a transition. In particular the cutoff excludes some shear excitations even at this order.

## Finite-width control

[Finite boxes](strip.py) are open R by 1 plaquettes, zero z thickness, both axial copies. Only xy squares fit. Write the two integer amplitudes at square i as $(a_i,b_i)$, a odd for the string, even in vacuum, b even in both. Horizontal tensions are a,b, diagonals $-(a+b)$ and vertical tensions are adjacent sums by copy with zero padding. Every induced tension must satisfy cutoff four. The program includes all such configurations in that square span and parity pattern, allowing disconnected components. Moves change one amplitude by two. The R=1 sign pair splits at first order and R=2 has second-order off-diagonal paths. Interior allowed energy costs for the two copies on the string are $(4,20)$ and $(8,16)$ in J units. Vacuum costs are all 12. Hence the large-R strip coefficient is $1/3-1/4-1/20-1/8-1/16=-37/240$, independently recovered by R=4 minus R=3 at second order.

**Numerical**, with residual norm below $10^{-8}$, [full log](strip.log). The R=4 basis contains 45,031 vacuum and 18,980 string configurations. The positive-start lowest Ritz calculation is a numerical check, without a certified eigenvalue enclosure.

| h/J | 0.05 | 0.2 | 0.5 | 1 | 2 | 5 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| V(4)−V(3)/J |1.999733|1.999875|2.000322|1.837419|1.303097|0.477188|0.555226|

The upturn is a warning against extrapolation in a truncated Hilbert space. Neither the bulk tension at large h nor simultaneous deconfinement and soft gravity is established. The earlier [compact harmonic analysis](../LAW-0288/compact.md) itself lacks a second soft axial mode, and the proposed Einstein field is separate. A dipole string in a parity-conserving sector does not demonstrate a color Polyakov-loop transition. A separate SU(3) Yang–Mills sector with quarks would introduce at least its own coupling and matter content. No reason to infer SU(3) or its confinement scale from this evidence has emerged.
