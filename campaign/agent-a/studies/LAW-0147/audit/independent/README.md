# Second resolution and a finite extension test

Run `python second.py` and `python extensions.py` in this directory with Python 3.11 or later and SymPy 1.14.0. Compare stdout with the accompanying logs. These scripts read no supplied maps, representatives, rank data or tables. They use rational arithmetic. The calculation is independent at the implementation level. We knew the target counts and read the original methods. Both approaches assume the Fermat cover, the same quotient and Euler–Jacobian description, the classical bundle model and the same physical assignment of Wilson characters. There is no independent reconstruction of the historical authors' representatives.

## Construction

The base consists of two Fermat cubic surfaces and the additional diagonal bilinear equation F. The monad runs from two Euler nodes to eight coordinate nodes to the three normals. Use the actual cubic gradients, with factor 3. In the exterior algebra ordered F, y cubic, x cubic, the Euler compositions are cancelled by minus the exterior generators with factors 1, 3, 3. The Hom differential is the graded commutator. Its characters are the Laurent weight with source generator added and target generator subtracted, using opposite weights for y.

Compute the total complex with the internal differential first, then y charts, then x charts. For each Laurent monomial contract at the **last** eligible chart. Projection at degree zero evaluates at chart 3. The y homotopy is used before the x homotopy, which acts on the surviving y component only. Starting at a survivor, sum directed paths with one internal arrow followed by either projection or negative signed homotopy and continuation. Every continuation lowers chart degree. The implementation stores constant sections as a single empty tuple. Polynomial multiplication preserves their constancy. The two factors' top classes instead start on the four-index face. This is a different elimination from the earlier x-first chart reduction.

For every simultaneous diagonal phase, SymPy computes the kernel and reduces it modulo the incoming columns. For each globally polynomial normal section s in charged degree one, put evaluation of a homogeneous map u on s into the off-diagonal block of a mapping cone, with sign (−1) to the internal degree of u. This sign makes the added arrow anticommute with the internal differential. The charged input has no chart degree. Every path crossing this arrow contributes to the reduced product. The input is a normal, so a path that has already lowered the source past the normal row can be discarded. Left null vectors of the charged differential give exact output coordinates in degree two, the last surviving ambient degree. An overall convention-dependent sign does not affect these ranks. Row and column spans bound the rank of every combination. A single integer vector of consecutive coefficients beginning at one attains the smaller bound in every sector simultaneously.

| Diagonal F | End tangent dimensions by character 0,1,2 | Each of 1122,2211 as columns/outgoing rank/incoming rank | Maximal linear ranks L,Q,Qc |
|---|---|---|---|
| 1111 and 2211 | 16,16,16 | 60/48/12 | 2,0,0 |
| 0111 | 26,24,24 | 60/46/12 | 5,2,2 |
| 1110 | 24,25,25 | 60/46/12 | 5,2,2 |

Thus the two disputed phase blocks are exact at the two full-rank points. This independently reproduces 16 invariant directions in the specified complex. Neither total 24 nor 26 at the special points equals the historical 20.

## Finite triangular families

Let A comprise the x Euler node, four x coordinates and x cubic normal. Let B comprise the analogous y nodes and the F normal. B is a subcomplex of the tangent resolution T and A is the quotient. In the chosen splitting the differential has diagonal pieces d_A and d_B and a degree-one off-diagonal entry from A to B. Add any closed invariant degree-one map from A to B. Every product of two such entries vanishes, giving an exact triangular family in the derived complex. Interchanging x and y gives the opposite construction. The extension space counts maps modulo coboundaries before quotienting by automorphisms of A and B. Its dimension need not be the dimension of distinct physical vacua.

For every tested geometry and either orientation the character-wise dimensions are

| object | h¹ by 0,2,1 | h² by 0,2,1 |
|---|---|---|
| A | 2,1,1 | 3,2,2 |
| B | 7,6,6 | 3,2,2 |
| T at zero deformation | 9,7,7 | 6,4,4 |

All h⁰ and h³ vanish. The original connecting map H¹(A) → H²(B) therefore vanishes. For a deformation with coordinates u the connecting map is **exactly linear** in u by additivity of the extension class, with no further terms. Its rank subtracts from both charged counts in that character by the long exact sequence. The computed extension dimensions are 3 at full rank and 5 at rank three. See `extensions.log` for the bases' phases and all matrices.

For 0111 in the x-to-y orientation, the two nonzero lepton rows are (−u4,−u3) and (0,3u5). The two colored columns each have one nonzero slot, ±3u2/2. The phase 1011 direction u2 alone gives (9+6,6+3,6+3) throughout the punctured line. For comparison, the original arrow list of a16 at 0111 has only x-to-(y,F) entries. Its phase is 1011 and its colored action is nonzero. Therefore it defines a nonzero element of the same one-dimensional extension phase as u2. This identifies the line up to a scalar and an extension coboundary without matching chart representatives. Mixed-phase coordinate normalizations can differ between the implementations. Both orientations attain (7+4,6+3,6+3) generically.

For 1110 the x-to-y lepton minor is 3(u2 u4 − u3 u5)/2 and the Q column is −3(u2,u3)/2. Qc vanishes. Equal coordinates give rank one in L. The consecutive witness reaches (7+4,6+3,7+4). The reverse orientation permits (7+4,7+4,6+3). Every one-way extension has at most one lift per colored sector since each colored H¹(A) has dimension one. A construction giving two in either sector must leave this class of extensions.

The cohomology statements are exact for the cone complexes. Near the central vector bundle on a proper base, a perfect family has an open neighborhood of vector bundles by openness of Tor amplitude zero, and slope stability at a fixed polarization persists locally if it holds at the origin. An invariant extension may be taken equivariantly by averaging for the free group in characteristic zero. The ranks are attained arbitrarily close to zero by scaling the same witness. These statements give no universal radius of stability, flatness under variation of the complex structure, normalized mass scale or proof of the full supersymmetric vacuum conditions. Independent turns in both directions generally have nonzero products and require separate Maurer–Cartan tests.
