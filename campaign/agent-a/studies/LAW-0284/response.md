# One shared spin link changes the response

[Parent definition](../LAW-0283/strong.md) · [Power count](../LAW-0283/saturation/README.md) · [Direct](direct/README.md) · [Shared chord](chord/README.md) · [Signed contraction](block.cpp) · [Assembly](joint.py) · [Matrices](pairs.txt) · [Coefficients](joint.log)

## Action and limits

Use unit fermion mass, zero applied phase except in twist tests, normalized independent Spin(4) Haar on physical links and one four-component Grassmann spinor and bar per site. Each coned D₄ simplex contributes five rooted volumes det(f)/120 and thirty rooted curvature vertices εₐᵦᵢⱼ Fₐᵦ fᵢ fⱼ/30, where f on a ray is the difference of forward and reverse covariant Dirac bilinears and F is the [spin triangle trace](../LAW-0282/cell/README.md). Use exp(LV+KR) with L=t⁴, K=k t². Introduce X=t² f·f on a short ray. Take t→∞ at fixed periodic quotient first. Distinct winding edges are separate integration variables.

At leading order only centers can root interactions. For v volumes, r curvatures and b marks one has 4v+2r+2b=8n with both v and r even by Clifford and Haar symmetries. If bᵢ marks reach old class i, v+2bᵢ≤2n. Thus r≡−b modulo four and r≥4 max bᵢ−b. The one-mark expectation vanishes. The unmarked polynomial is Pₙ(k⁴) with Pₙ(0)=Gₙ/75ⁿ. The leading two-mark coefficient is

    ⟨Xₑ X𝒻⟩ = k² (Dₑ𝒻 + Cₑ𝒻) + O(k⁶).

There is no denominator correction at order k². Within a class the coefficient is zero. Across classes two curvatures and 2n−2 volumes are required. Every central interaction uses four radial Haar signs. Local evenness and center capacity leave the following exhaustive cases.

* **D** has n−1 doubled volume centers and one identical pair of curvatures. The long link integrates once. This contribution includes the factor 256/Gₙ. The independent [eight-site computation](direct/wide.py) uses the parent color-defect table.
* **C** has n−2 doubled volume centers and a volume and a curvature on each of two other centers. These must use the *same* physical long chord, with facets matched within each center. Their spin triangle factors therefore cannot be averaged separately. The common link leaves a coherent square in one chiral lift. The [four-corner rule](chord/README.md) gives signed weights −4, 2, −6, 3, −9 according to the pairing of the corners by residual paths. Both chiral choices are counted. A mark coincident with an actual chord spoke needs a cubic correction. Multiplying by 64/Gₙ after the virtual-edge rule includes both ordinary mark factors.

## Reconstructing the sums

For orientation x,y take the old classes of the two ordered marks. The twelve unoriented chords per old site each have six incident centers. Choose two centers C,D unordered and one of four facets at each containing the chord. Order the other two old classes by index. In each class use the chord endpoint or first spectator as reference. A four-bit code records whether the two marks and the two second spectators use the complementary old site. At n=4 there are no complements. At n=8 enumerate six background masks with column totals four after including the code. Sum two-color allocations at the old vertices, two of each color counting the coherent corner. The disjoint-set recursion contracts completed centers into paths and counts closed loops. Center positions of the marks have eight patterns, distinguishing C,D and one or two free centers. Within each keep four mark-color assignments for the cubic correction.

An available integer center has one mask and 16 facet choices. Remove blocked centers. Choose any eligible subset among the masks and assign the remaining multiset to distinct free half centers by a falling factorial divided by multiplicity factorials. The integer mask parity changes with the reference complements. At n=4 just choose two unblocked centers and 16² facets. Exploit coordinate permutations, translations and sign flips to recover the complete ordered matrix. The code checks reversed representatives, validates every orbit against the direct table and checks all within-class zeroes. The first row per matrix in pairs.txt gives n, the denominator and the numerator key starting at A. Rows use the [geometry iterator](joint.py). All contractions use integer arithmetic.

| Old sites | Gₙ | Ordered cross-class pairs | Range of total k² coefficient | Signs of C |
|---:|---:|---:|---:|---|
| 4 | 68319313920 | 6912 | 292.091 to 511.348 | all negative |
| 8 | 4126865529514466304 | 27648 | 461.520 to 938.679 | all negative |

An example on the smaller box is 41728/81−14720/3861=5922944/11583. A sign-blind count would miss the reduction. The positive off-diagonals coexist with zero diagonal and indefinite reflected forms.

## Sign of the unmarked partition

Using the [absolute majorant](positivity/README.md), for |k|≤1 and t≥1 the deviation of t^(−8n) Z from Pₙ(0) is at most T(|k|⁴+t⁻⁴), T=(258048)^(4n). The same bound holds with the last term dropped at t infinite. The [Arb enclosures](gates.log) certify positive scaled Z on |k|≤2^(−q), t≥2^q with q=79 and 150 for n=4 and 8 respectively. The enclosures lie inside (2159.22769,2159.22771) and (4122.21092,4122.21095). These are deliberately conservative nonzero intervals. **The sign at general order-one k remains open.** The signed two-mark computation cannot supply Pₙ's k⁴ term. A zero would make normalized expectations undefined.
