# Does one chirality repair the strong phase?

[Agent B review #610](https://github.com/prabhatg/no-time-physics/pull/610) · [Additional forecast](late-plan.md) · [Physical cut](planes/README.md) · [Lean identities](Wedge.lean) · [Tensor and scale checks](late.log)

## What is a cross term?

The [incidence audit](planes/README.md) changes how to interpret the wedge suggestion. At the actual axial site mirror no simplex joins the two strict halves. The fixed-site Grassmann variables are shared. The formal block of direct strict couplings is empty. Of the 176 straddling simplices at a half-height cut, 48 have an apparent 2|2 split about their center, but this pure mirror interchanges different site types. The valid diagonal mirror has 96 straddlers, each with three fixed vertices. There are no four independent strict spokes there either. The full diagonal boundary transfer after integrating the shared variables has not been diagonalized.

For comparison, split four independent vector slots formally. The tensor factors f are even, so exchanging them produces no extra Grassmann sign. In the bivector basis (12,23,31,34,14,24), Hodge star J interchanges the two triples and reflection R negates the second. The wedge form has inertia (3,3,0). RJ is real skew, with eigenvalues ±i each threefold. Its symmetric part is zero. A skew matrix has no real symmetric inertia. Reflection interchanges the self-dual and anti-self-dual triples. For formally distinct left and right channels the symmetric off-diagonal completion of an orthogonal block B has quadratic form 2xᵀBy. Changing to x±By gives opposite squares. [Lean](Wedge.lean) checks these paired identities. The exact finite matrices are in [late.py](late.py).

| Symbol under the indicated independent-slot assumption | Positive, negative, null |
|---|---|
| 1 against 3 and transpose, vector versus dual trivector | 4,4,0 |
| 2 against 2 skew symbol, symmetric part on same slot space | 0,0,6 |
| 2 against 2 with two distinct slot spaces, symmetric completion | 6,6,0 |
| Curvature bivector against independent triangle two-form, completion | 6,6,0 |
| Positive identity propagation of four components | 4,0,0 |
| Fixed-site bare mass polynomial after saturation, unnormalized | 3,2,0 |

Only the mass row is an actual fixed-plane Gram calculation. The other rows are diagnostics for the named symbols, not exact transfer inertias of a shared-boundary Grassmann lattice. A general criterion for reflection-positive couplings depends on the algebra and reflection used, as discussed by [Jaffe and Janssens](https://arxiv.org/abs/1506.04197). The direct separated tests give stronger evidence about this particular observable family than the symbol alone.

## Two precise chiral prescriptions

In Euclidean signature let E_abcd=ε_abcd and D_abcd=δ_ac δ_bd−δ_ad δ_bc. Twice the self-dual projection of the wedge gives T=E+D. The opposite projection in the same orientation gives E−D. All input coefficients are real. The reflection used here is antilinear with order reversal on Grassmann products. Complex conjugation does not exchange these real internal triples back. The orientation reversal interchanges them. A second spatial sign reversal makes the combined map orientation preserving, hence preserves chirality, but moves the spatial observations too. That map requires its own positivity test.

1. **Alternating prescription.** Antisymmetrize the four slots of T with the original facet orientation. The metric contraction cancels identically and E remains. All parent failures and the relative harmonic follow without approximation.
2. **Ordered prescription.** Keep T/√2 on an ordered facet, with its spatial orientation sign. At a center order the four rays by the four old classes. At an old root use the center first and the other old vertices in class order. This adds a pairing convention. The geometric mirror exchanges handed actions, so the single-handed action is not by itself closed under that reflection. Even the following singlet tests with the inherited geometric readout fail.

The squared tensor norm changes from 24 to 48 before normalization, with E and D orthogonal. On a doubled central facet the four private radial integrations give 2⁴ times that norm divided by 2·120². The normalized weight is again 1/75. Each unmarked top contribution is unchanged. The four separated marks leave n−1 doubled stars and give the same nonzero overlap as [LAW-0285](../LAW-0285/separation.md). Its two- and six-mark diagonals still vanish because the top central facets must double by link parity. Thus the old one-against-three obstruction and the present two-against-two matrix survive.

For the [LAW-0284 strict single-edge test](../LAW-0284/reflection.md) at K=0 do not assume the old global Clifford symmetry for the ordered model. With two marks v≤2n−1 volumes. Equality would require only center roots and violate even radial parity. At v=2n−2 the residual old cost is 3a+2m=4, forcing zero old roots and two old monomer pairs. All doubled weights therefore agree. The leading single-edge form is u(J₄−I₄) with u>0 in the parent rescaling, hence one positive and three negative directions. This is a leading singlet comparison, without claiming a reflection-invariant all-order chiral theory.

At weak coupling on the specified line, the two opposite-facet volumes have the same ordering of the other three rays. Summing over those three tensor indices gives 12δ instead of 6δ in every axial slot. Normalization restores 6δ. The [original line derivation](../LAW-0284/twist/README.md) therefore gives 8(4/5)ᴺ for the joint Lᴺbᴺ cosine coefficient as before, or 2048/625 at side four. This uses the relative neutral spinor and is not a strong-phase transport measurement. Neither prescription generates a new symmetry enforcing the six Einstein conditions. A canonical self-dual connection theory would have additional variables, constraints and reality conditions. Only the two explicit substitutions above have been tested.

## The length comparison

The strip eigenvalue ratio concerns [one selected, fully saturated family](../LAW-0283/loops/README.md). The line length concerns a weak-series coefficient on an added neutral line. Their arithmetic ratio log(76/55)/log(5/4)=1.449291960933608 is exact up to the displayed rounding. It does not supply a universal operational ratio. The leading amplitude at fixed coupling magnitude p=|Lb| scales as 8(4p/5)ᴺ. Its apparent decay length divided by the strip length is r=log(76/55)/log(5/(4p)). At p=1/4 and 1/8 the leading N=8 to N=4 amplitude ratios are 1/625 and 1/10000. These are truncated predictions. For a controlled weak test let L,b approach zero jointly. Analyticity and the nonzero leading terms make the exact size ratio asymptotic to (4p/5)⁴. It cannot be constant in a neighborhood of zero. No identification with a simultaneous bulk strip measurement follows.

For a proposed two-size experiment take independent Gaussian log amplitudes at N=4,8 with common known variance σ² and unknown intercept. With λ=log(76/55), model mean μ_N=C−Nλ/r. Eliminating C gives Fisher information 8λ²/(σ²r⁴) for r. For the two illustrative p values the factors are 513.2234/σ² and 2150.1675/σ². Noise on log amplitude could become very large as the signal fades. Without the Gaussian readout model and calibrated strip value no such precision is implied. The common twist has zero information wherever defined. In a model lacking the two observables r is undefined.
