# The same neutral line in the positivity test

[Weak-coupling calculation](../LAW-0284/twist/README.md) · [Symbolic and numerical checks](checks.py) · [Results](checks.log) · [Lean implications](Transfer.lean)

Use the first spatial axis at x₄=0 and zero transverse coordinates on the same even torus. Multiply the charged measure by det(I−b(P+P†)), where P is the periodic covariant Dirac shift on that ring, with relative sign s=± on the cut. Hopping b is real. All four interior measurements are disjoint from the line. The line coupling is a new input. This section takes the fixed-K strong-volume limit at each fixed N and b.

Write x,y for the independent SU(2) traces of the line holonomy and W=x+y. Set q=bᴺ and p=p_N at index N of the recurrence p₀=2, p₁=1, pⱼ=pⱼ₋₁−b²pⱼ₋₂. Expanding a cyclic determinant for one eigenphase gives the matching polynomial p and the two directed cycles −2s q cos φ. Each conjugate pair therefore gives one square. The exact neutral factor is

    Dₛ=[(p−s q x)(p−s q y)]².

The polynomial identity is analytical. An independent numerical check compared 180 complex cyclic determinants at sides 4 through 32, including zeros and negative hopping, within 10⁻⁹ times max(1,|target|). The weak first harmonic 8(4/5)ᴺ multiplies Lᴺbᴺ cos φ in log Z at K=0. This coefficient does not determine strong-coupling transport.

## Strict interior statement

Averaging D over the two relative signs makes it even under the central flip of any one line link. Apply the change of variables separately to every link. At leading power all charge volumes now double exactly as in the original theory. At each line center at most one of the two opposite line rays is used. Integrating an unused line link makes the holonomy Haar conditional on everything else. Hence the **unnormalized** leading functional averaged over signs equals the original one multiplied by

    E Dₛ=(p²+q²)²>0.

Use E x=0, E x²=1 and independence. At b=0, p=1. At b≠0, q≠0. No assumption of independence between occupied links was made. In particular the two leading cross moments cannot both vanish. With each sign separately the number of leading volumes is still even. The neutral determinant is invariant under the Clifford interchange of the two chiralities. Equivalently, at each line center the transverse rays still enforce even volume count. Thus both diagonal limits vanish in the scaled numerators separately.

For every b at least one relative sign fails the interior test at sufficiently large finite t. With positive partition weights, a sum of two positive reflected forms would be positive, contradicting the averaged form. A negative determinant also survives any finite nonzero scalar normalization. For each sign individually the leading unnormalized cross is a polynomial of degree at most 4N in b with nonzero constant. There are at most 4N real exceptional values per sign and fixed probe. At an exceptional value the argument is inconclusive. It does not imply positivity.

## If the boundary holonomy is readable

Allow a real reflection-even function H of the holonomy on the fixed plane to multiply both states. This test adds boundary support. Choose H=(p+s q x)(p+s q y). Then H²Dₛ=D₋ₛDₛ is even on every line link. Its mean is (p⁴−2p²q²+2q⁴)²>0 by E x⁴=2. The same strict interior overlap therefore survives for **each sign and every real b**, with this extra observable. No singular inverse determinant is needed.

Even the Dirac trace alone suffices. Use H=(5+zW)². The odd part of H²Dₛ can contribute only when every line link occurs oddly in the charged volume terms. Each axial direction belongs to at most two volume factors and each such factor chooses one axial ray. Both links at each center must then occur exactly once. With all other transports fixed, change one link to the line holonomy. Its dependence in the charged factor is linear in matrix entries of either chiral block or its adjoint. Averaging against a class function projects to a scalar times the corresponding character moment. Exchange symmetry of the two chiralities makes these moments equal. It suffices to set E[W H²Dₛ]=0. The even part factors through an unused link as before.

At z=−2 the moment is

    −20(180p⁴+837p³u+1516p²u²+1309pu³+472u⁴),  u=s q.

At z=2 reverse the overall sign and replace u by −u. The [exact check](checks.log) integrates the polynomial by SU(2) moments E x^(2m)=binom(2m,m)/(m+1), odd moments zero, then excludes a nonnegative value at the first endpoint for p=1 by Z3. Homogeneity covers p≠0 and the last coefficient covers p=0. Continuity supplies a root in between. The remaining mean E[H²Dₛ] is strictly positive because a nonzero squared polynomial is positive on an open set of Haar support. This filter depends on the known action and sign. No data fitting or negative sampling weights enter. Measuring a Wilson trace on the plane is an additional resource. The result makes no claim that this resource belongs to every strictly interior observable algebra.
