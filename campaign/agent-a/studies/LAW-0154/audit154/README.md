# Independent geometric attack on row 1486

**VERIFIED scope.** I received the model, operators and charge conventions from the main protocol, plus the Oxford file. The calculation below uses an independent implementation of ambient line cohomology. No numerical amplitude, tolerances or geometry seeds were supplied. The last obstruction is exploratory. Write equation indices **one-based** here and zero-based in the logs.

## Two projected coefficients

**VERIFIED on the smooth free split family.** The ambient Koszul page for each bundle sums over equation subsets J. Subtract their degrees and compute product cohomology. For every field in [audit.log](audit.log), no nonempty pair of occupied cells is linked by any differential. A lift of a class with leading subset J can be supported on subsets of J, since the polynomial differential only deletes equations and the vertical homotopy preserves the subset. This reasoning applies to the kernels of vertical resolutions with zero ambient cohomology too. Equivalently, form the smaller Koszul complex on just those equations. The displayed classes lift through that smaller complex.

**VERIFIED replacement.** The three inputs S54, F24 and Hu have leading subsets {3}, {}, {1,2,4}. These partition the four columns. With the factors in the order of the configuration matrix, the leading Laurent powers are

- S54 uses powers (-1,-1) on factor 2 and (-1,-2) on factor 4.
- L24 uses (-1,-1) on factor 3 and (0,1) on factor 4.
- Hu uses (-1,-1) on factor 1 and all -1 on the last factor.

Other powers are zero. Including the equation characters gives raw geometric parities odd, odd and even. Each projected space has dimension one. Their product has power -1 everywhere. In the order S54, L24, Hu with Čech directions first, [audit.py](audit.py) gives upstairs trace **-1** in a monomial residue basis. An orientation change flips the sign. This establishes nonzero, independently of normalization. Switching L24 to d24 gives zero. No lower terms can contribute.

**VERIFIED TFF zero.** T3 and F24 are ambient, S13 lifts through {2,3,4} and F35 through {2}. Neither input uses equation 1. The intermediate bundles T1 and F15 for the two extension lifts have empty ambient pages **on every subset**, so primitives can be taken in this same subcomplex. Every contribution therefore maps through degree three of the partial Koszul complex for the trivial bundle. That group is zero. Its full page only has the empty subset in degree zero and all four in degree three. The result is identically zero for both polarizations of T3, before Wilson projection. It does not rely on commuting noncommutative Čech cochains. Changing the primitives in T1 or F15 cannot change the projected value, since their first cohomologies vanish. This conclusion concerns the single S13 coefficient. Higher dressings on other supports require separate treatment.

## Stronger obstruction to realizing the chosen support

**VERIFIED, exploratory.** The leading bundle obstruction has a component in H²(L4−L3). The product S41 times S13 has disjoint leading subsets {1} and {2,3,4}. The target has only the top subset with multidegree (-3,-3,-3,1,-4). The factors carrying free exponents are disjoint, so each of the 4 times 4 source basis pairs gives a different target monomial. The map on the upstairs tensor product is an isomorphism. The two invariant source subspaces each have dimension two, and their tensor injects with rank four into the eight invariant targets. Matrix composition has only one nonzero order. This is an actual quadratic obstruction to a neutral bundle deformation with both S13 and S41. In holomorphic Chern–Simons terms, it is dual to the S34 equation even if S34 is set to zero.

**VERIFIED in the regular fixed-geometry formal deformation model.** No later singlet correction can repair this obstruction locally. Take all ten types in the listed spectrum. For any word of charge 4−3, counting outgoing current first at 3 and then 1 gives

- n13 = 1 + n31 + n34 + n35
- n41 = n13 + n15 − n31 = 1 + n34 + n35 + n15.

Consequently every term factors through the four products of the invariant S41 and S13 coordinates. In an equivariant Kuranishi presentation the obstruction is a matrix on these products whose constant term has a nonzero four-row minor. This minor is a unit in the local ring, so on the zero locus every product vanishes. On a formal arc over a domain either the full S41 vector or the full S13 vector must vanish. The same balances apply to up 23 and up 33 with initial demand one or two. Only up 22 can remain, giving structural rank at most **one** on this locus. No assumption about a D-flat solution is needed for this upper bound. An extra 43 direction invalidates the graph argument and gives a positive Z3 control.

**CONDITIONAL physics.** Assume only the listed singlet modes, the split torus selection rules, no charged matter VEVs and a regular expansion near this split point. A singular effective description after integrating out a field massless at the split point is outside this argument. A kinetic or mass mixing with new light modes can change what is called the up sector. This test excludes a charge-preserving formal realization of this support in this local bundle problem. It does not exclude other vacua.

**VERIFIED replay.** From this folder run `bash replay.sh`. Optionally supply a path to the original Oxford sms202.m or its gzip file. [Lean](Obstruct.lean) checks the outer product implication given injectivity, current balance and the strict increase in order. [Z3 and exact monomials](obstruction.py) check the graph and injection. Spectral sequence, local-ring and physical arguments above are analytical.
