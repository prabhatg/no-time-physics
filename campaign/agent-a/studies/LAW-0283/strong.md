# Strong volume coupling on the original four-dimensional complex

[Initial design](plan.md) · [Defects](holes/README.md) · [Mixed leading power](saturation/README.md) · [Fourth test](fourth.md) · [Two-mark sums](ensemble.log)

## Same action, different expansion

Use the normalized [LAW-0282 action](../LAW-0282/README.md) with one four-component Dirac field and its independent bar at each site, normalized Spin(4) Haar on each undirected link and m=1. The two signs of a link amplitude use conjugate external phases when probing charge. A short edge joins an old vertex to one of the new centers. Let Qₑ=fₑ·fₑ. Every oriented 4-simplex contributes its five rooted volumes (four f factors divided by 120 with determinant contraction) and 30 rooted curvature terms (a spin triangle with two f spokes, divided by 30). No collective source in the weight. Set L=t⁴ in exp(LV+KR), t real positive. Normalize the Berezin measure so independent mass monomers give one. Take t→∞ **first on a fixed box**.

For n old vertices and 3n centers there are 8n available old generators. A volume uses at least four of these, exactly four from a center root or seven from an old root. At fixed finite K, curvature consumes at least four. Reflection in the internal Clifford algebra reverses both vertices, preserving Q, while flipping every Spin link forbids odd powers of K. Thus V occurs an even number of times. If there are 2n−2j volume factors, a old-rooted ones, b radial marks, m₀ old mass monomers and r curvature vertices with respective old costs dᵢ, then

    8j = 3a + 2b + 2m₀ + Σ dᵢ,     dᵢ ≥ 4,    r even.

At j=0 only center volumes survive. Each center has four opposite pairs of rays, one chosen from each. Each spoke is odd in its own Haar sign. Only two identical facets at the same center survive, or no vertex there, by center capacity eight. Call a doubled star active. Integrating the [radial source determinant](../LAW-0282/metric/README.md) gives 1/75 per star outside the chiral graph coefficient. Every old site now needs degree four. The leading partition is

    Z = t^(8n) [ Gₙ/75ⁿ + O(t⁻⁸) ],
    Gₙ = Σ valid selections Σ red/blue allocations 3^(number of loops).

At every vertex each color has degree two. The three loop states are zero current and either orientation of doubled current. At least one coloring exists by an Euler circuit in each four-regular component. See the [strip audit](loops/README.md) for nontrivial all-volume bounds. Center assignments matter. Confined selection of a single center coset has probability at most 9^(−n/8) for standard even boxes of side at least four.

At b=1,2,3 the first possible term has j=1 and r=0. At b=2, a=0 and m₀=2. At b=1 the apparent a=2 term also vanishes here. The two old-rooted stars must share all three long links by parity and thus their root, saturating it. Short parity forces the same center. The remaining n−2 doubled center stars cannot meet the root. In the four old classes below they occupy n−2 slots per class, leaving only two in the root class, insufficient for the root's four. Hence the leading mean and covariance at fixed K come from one missing star. The product of means first contributes at t⁻¹⁶. For this fixed-K limit these coefficients are unchanged even for nonzero curvature. This statement does not extend to fixed K/t².

## An all-size obstruction to classical lengths

Color the odd integer old sites by their residues mod 2 identifying a residue with its bitwise complement. There are four classes. Integer centers reach one of each by their four lines. At a half center opposite sign choices of one line differ by a vector odd in all coordinates. Choices on different lines differ in exactly two coordinates. Hence every facet covers each class once. This coloring descends on all even cubic periods and on both boxes below. Each class has n/4 sites. [Enumeration](gates.py) verifies the 192 and 384 facets in our two quotients.

Set Xₑ=t²Qₑ. Four short marks at leading order require j=1 with a=r=m₀=0. There are n−1 active stars and exactly **one free slot in each old class**. Four copies of a single link cannot fit. For four different spokes of one given facet F, however, the marked center must be idle before insertion. Completing that star puts the graph in bijection with saturated configurations containing F. The radial Laplacian on each distinct source contributes 8, while the removed interaction carried 1/75. Thus for any fixed K,

    lim ⟨Xₑ⁴⟩ = 0,
    lim ⟨∏_{e in F} Xₑ⟩ = 75·8⁴ Pr(F active),
    mean of this last limit over all 48n facets = 75·8⁴ n/(48n) = 6400.

Ordinary real records obey 4abcd ≤ a⁴+b⁴+c⁴+d⁴ pointwise. [Lean](Core.lean) verifies this inequality, the normalization and the contradiction with finite margins. Even a sequence of positive simultaneous record models approaching those moments is impossible. The violation persists at sufficiently large t on each fixed box by convergence. Nothing here interchanges limits or assumes a uniform threshold. The constant depends on normalization. The obstruction survives common rescaling.

This is a statement about the **raw Euclidean composites**. No positive joint measure with those moments exists, so interpreting Q directly as a squared classical ruler fails. The graph expansion of the partition function itself is positive. There is no contradiction since a mark changes the graph sector. This is neither a proof against all gravitational phases nor a violation of the Born rule. Physical separated correlators, grouped variables and a fundamental metric with a different readout remain open.

## What happens when curvature competes?

Set K=k t². The [separate power proof and packing](saturation/README.md) give t^(−8n)Z=Pₙ(k⁴)+O(t⁻⁴) with degree at most n and Pₙ(0)>0. The truncation bound there is deliberately conservative. An explicit 128-old-site packing at order k⁵¹² gives a strictly negative tagged contribution. In particular the old positive gas cannot be reused by treating every triangle pair independently. No conclusion on the net sign or the resolved metric in the comparable-curvature limit is justified. This is the main outstanding strong-coupling calculation.
