# Adversarial review of the simultaneous extension test

**VERIFIED first-order scope.** This review saw the [tetraquadric census](../tetra/README.md) and uses the sharp polynomial from its log. The five obstruction components survive unrestricted *first-order* gauge-bundle variations. At the tested reduction the compact gauge group's invariant inner product splits its adjoint into the five commuting adjoints and their orthogonal complement as representations of the product group. This gives a holomorphic splitting of associated bundles, also after descent since the lifted deck generator preserves each summand. The obstruction from the product connection lies in the five summands. A cohomology class nonzero there cannot become exact by adding a variation in the complement. This argument says nothing about products of variations at higher order.

## Why five are necessary at this point

**VERIFIED.** Keep the corner-supported sharp shape, extensions of L⁻¹ by L with all four entries ±1, and the product test with individual deck lifts up to centers. Allow arbitrary linear combinations of extension classes of the same deck sign and even relax invariance under the second involution r. Only two negative entries in L can contribute to the rank by the restriction sequence. Let S denote those two positions. All six orientations have a rank-four square block on the four corner rows and columns, checked by [drift.py](drift.py) over the rationals. The extra plus row and column indexed by 11 vanish. Thus every plus factor tests at most 1111. A minus factor never tests 1111, so one plus is compulsory.

**VERIFIED.** A minus factor with 0 outside S sees at most two odd output rows, since one output index must equal one and the other is even. A minus factor with S={0,i} sees at most four odd output rows. Any four-factor solution must therefore use one plus and three minus factors all of this latter type, or its total rank is below 13.

**VERIFIED.** The other twelve odd coordinates have exponent one at position 0 and at exactly one more position. Group them into three 2×2 matrices indexed by the two remaining positions i,j with exponents in {0,2}. A minus extension for {0,i} tests such a matrix by contraction in slot i with the two components of its kernel vector in columns 10 and 12. Entries with the other columns cannot contribute to odd shapes. A minus extension for {0,j} tests the other slot. The third species misses the matrix. If the testing vectors in each of the two slots span less than dimension two, an outer product of nonzero vectors in their annihilators survives. To kill all three matrices at least two species must each span dimension two. Hence at least four minus factors are necessary. [Z3 check](drift.log). Passage to unfiltered bundles can only reduce the obstruction rank. Five factors attain this lower bound and consume at least 20 of the 24 available units per divisor for index-one embeddings in this class. No lower bound on unrelated bundles is inferred.

## A second-order drift with all five bundles present

**VERIFIED exact counterexample.** Let [ijkl] denote a basis monomial with those four second-coordinate powers. Use the same deck involution as before. Set
$$
P(t)=P_{\rm sharp}+t[0110]-t^2[1010].
$$
For S={0,1} replace only the minus extension vector e₁₀ by e₁₀+t e₀₁. Both entries have minus deck sign. The change t[0110] contributes t² times the target vector at row 10, exactly canceling the contribution −t² there from [1010]. The original vector alone would leave −t² in that row. The other two extension vectors on S={0,1} use columns 12 and 11, untouched. The two vectors on S={0,2} also stay fixed because both edits have a one in slot 2. All five identities are polynomial in t. In particular the kernel vectors are actual sections of the relative kernel, without requiring constant rank of the complete cohomology groups. The relative two-term complex gives the families of extension classes over a small affine base.

**VERIFIED.** The lifts continue to square as before and combine in E₈. No extension vector becomes zero. The slope proof is unchanged. The corner coefficients never change, so the deck action stays free on each smooth member. Smoothness persists near zero by openness. As a separate control Singular finds unit Jacobian ideals on all 16 affine patches at t=1 at both primes. In the local marked shape slice, 0110 and 1010 are independent coordinates of even and odd parity respectively. The connected ambient reparametrizations commuting with the deck involution are diagonal and cannot erase the nonzero 1010 coefficient. The path changes an odd coordinate at second order while the first derivative remains entirely even.

**REFUTED.** Vanishing of all first-order odd shape tangents does not by itself imply that maintaining bundle holomorphy fixes every original odd shape coefficient to zero on a neighborhood. **UNRESOLVED.** The trajectory breaks the specified r symmetry, so it cannot refute selection by a dynamical requirement of an r-invariant vacuum. A full potential could lift this trajectory. No claim that every odd direction can drift or that any particular visible particle coupling varies.

**VERIFIED replay.** [Design and chronology](design.md). The formulas use only the inherited sharp coefficients. From this directory run

```bash
sha256sum -c design.sha256
python drift.py | diff -u drift.log -
```
