# Identical curvature pair with every allowed mark placement

[Design](design.md) · [Extension](extension.md) · [Lean](DirectBasis.lean) · [Checks](direct.log) · [Eight-site results](wide.log) · [Pair table](wide-pairs.txt)

This is the direct part of the coefficient of k² in ⟨XₑX𝒻⟩ for two ordered short marks, X=t²f·f. Take L=t⁴ and K=k t² at fixed quotient, t→∞ first, unit mass and zero phase. Use the [saturation and chiral graph rules](../../LAW-0283/strong.md). The two centers each holding a volume and a curvature give a separate crossed term. Physical interpretation requires the sum.

## Where the marks fit

Take n−1 doubled volume stars at distinct centers and two curvature insertions at one other center r. The odd radial link supports must cancel, so the curvature pair uses the same four rays. Each long edge must also occur evenly. This forces the same chord, including its winding. The common chord is unmarked, and its Haar integration first gives the two-spoke Gram determinant divided by 900 with the factorial included. This step erases dependence on the other triangle links even when a mark sits on one of them.

Every active volume center is full. The old-site budget leaves one slot in each of four classes. The two paired f spokes at r consume classes a,b, and the two marks at centers s,t must consume the other two classes i,j. All four inserted squared sources are distinct. In particular a mark reaching r can overlap a triangle edge but cannot repeat an f spoke. Its ray can be either sign when the endpoint has two winding representatives. With N(r,a) the number of rays reaching the selected old site in class a, there are 4 N(r,a) N(r,b) choices of curvature facet and chord. The two remaining ray signs are both free, including when their classes are marked at r.

By the [radial source calculation](../../LAW-0282/metric/README.md) the curvature factor is (3/4)·8²/900 = 4/75. Each mark contributes 8. Each doubled volume is worth 1/75 before the graph weight. Dividing by the saturated denominator Gₙ/75ⁿ gives **256/Gₙ** times the completed graph weight, summed over placements.

## Chiral completion

Split squared source edges into two colors with degree at most two per color per vertex. Each active star gives two of each. At the old sites exactly two slots are missing in each color, one per deficient old site. In each color the two deficient sites are therefore the two ends of a single path. The new color on each inserted squared source is forced. Joining the two ends to one free center closes the path, replacing weight 2 by 3. Splitting the ends extends the path with weight 2. Colors use independent lifts at each center.

Let W be the weight before completion and P the part with i and j missing the same color, equivalently a and b missing the same color. Sum over colors before using the following weights.

| Center coincidences | Completed weight |
|---|---:|
| r=s=t | 9W/4 |
| s=t distinct from r | W+5P/4 |
| Only one of s,t equals r | 3W/2 |
| All distinct | W+P/2 |

For instance when r=s and r differs from t, one color closes because three insertions reach r. For s=t different from r, either both close or neither closes. The complement W−P is handled by keeping the original W contribution for every split path.

## Four old sites

[Direct enumeration](direct.py) reconstructs all components for 7,200 assignments including rejected color completions. The six missing-color sets weigh 156 each, W=936 and P=312. For each choice of three active centers the facet multiplicity including the curvature is 16⁴. G₄=495·16⁴·2106. For fixed marks in different old classes the ordered bond coefficient is

* 256·165·(2106+8·1326)/(495·2106) = **41728/81** when the centers coincide,
* 256·120·(2·1404+7·1092)/(495·2106) = **274432/891** otherwise.

Here 165 and 120 choose the three stars avoiding the one or two marked centers. Suppressing path closures while holding the denominator fixed would give 1024/3 and 8192/33, respectively. The coefficient vanishes within a single old class, even for the same edge.

## Eight old sites

[wide.py](wide.py) uses the hashed copy [old.log](old.log) of the parent [old-first contraction](../../LAW-0283/block.log). Its last three seven-row entries give the weights for the three partitions of deficient classes into color pairs, indexed by the class paired with class zero. Independent flips and permutations of the four columns restore all 9,232 deficit multisets. Given old IDs i and j, the pairing index for P is their bitwise XOR modulo four. All equivalent reconstructions agree. The 1,450 saturated multisets similarly give G₈=4126865529514466304.

For each multiset choose any subset of distinct eligible integer masks, excluding r,s,t. Each selected integer center supplies 16 choices. If f distinct half centers are blocked by r,s,t, assign the remaining h masks to the 16−f available half centers with multiplicity (16−f)!/(16−f−h)! divided by the product of residual mask multiplicity factorials. A common factor 7! delays the division to keep all operations integral. Sum over compatible deficits and r. This treats coincident centers once. All 192² ordered winding-edge pairs have zero coefficient precisely within a class, with nine distinct positive values elsewhere.

The [table](wide-pairs.txt) keys are lexicographic (center,old) incidences. Old 0 through 3 are the unit vectors, 4 through 7 their complements. Integer centers are indexed 0 through 7 by sorted even-parity masks. Half center 8+c is the all-½ vector plus mask c. The first coordinate is the lowest bit. Use A for the first legend value and so on, multiplying by the scale on line one. Each actual winding edge receives that entry independently. Identical entries for parallel edges allow the compact representation.

## Endpoint check and scope

Use (bᵀhb) times the mean of the two endpoint phases per unit short ray b and divide the pair sum by n tr(h²). Projected momenta are π times the indicated directions in the [parent conventions](../../LAW-0283/boxes.md). At n=4 the uniform result is U+V(tr h)²/tr(h²) with U=−738304/891 and V=31484416/891. Diagonal first cross and plus are −738304/891 and 92288/891. A raw matrix comparison under momentum reflection initially failed. Reflection also acts on the strain, and the full transformed matrix and both corresponding projections agree exactly. At n=8 axis cross changes from −1531.2452 to −382.8113 and axis plus from −1660.5985 to −1400.4580, rounded from exact fractions. Neither calculation isolates a pole, a clock, or a positive physical length observable.

Lean proves the slot implication, split algebra, normalization and four-site arithmetic given the graph inputs. Z3 checks the class and parity constraints and one allowed contact pattern (3 unsat, 1 sat). The graph and projection sums use exact integer and rational enumeration under those physical reductions. Run `bash replay.sh` with the parent environment or add `--skip-lean`.
