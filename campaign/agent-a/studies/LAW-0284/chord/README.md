# Two mixed centers sharing a chord

[Forecast](design.md) · [Exact checks](square.py) · [Results](square.log) · [Lean](Chord.lean) · [Dependencies](Chord.log)

This is the shared-chord part of the leading coefficient of k² in the **two-mark numerator**, at zero external phases. It uses the [saturated action](../../LAW-0283/saturation/README.md) and the [chiral graph expansion](../../LAW-0282/gas/README.md). Take the strong limit at fixed finite volume first. A sign remains even after all spin links of the chord are integrated. Its value depends on how ordinary paths reach the four corners.

## Placement

Use n old sites and two short marks X=t² f·f. Old saturation leaves 2n−2 volume vertices with the two curvatures. In this branch a volume and a curvature sit at each of two distinct centers C,D. Haar parity demands the same physical long chord xy for both triangles and equal facets within each center. Each remaining occupied center carries a doubled volume star. Each volume consumes one generator in each of four old classes, each curvature one in each of the two classes complementary to x,y. Thus one mark must end in the class of x and the other in that of y. Neither must hit the precise chord endpoint. A doubled volume center has no mark capacity and a mixed center has room for one. Parallel physical links stay distinct.

## The local weight

At either mixed center use the [Clifford convention](../../LAW-0283/odd/README.md) with triangle P=Uₓ Vₓᵧ Uᵧ†. The two doubled spectator spokes give 2δ apiece times extraction of the corresponding squared radius. Facet orientation squares out. The residual contraction is

    T_ab = −2 tr[(γₐ γᵦ − δ_ab I) P].

Let s,r be the two chord-spoke source directions on the unit three-sphere. For homogeneous linear p the derivative ∂ₐp at zero is 4 E[sₐ p(s)]. For cubic p the derivative Δ∂ₐp is 48 E[sₐ p(s)] by the fourth spherical moment. A mark coinciding with a physical chord spoke therefore gives 12 in addition to the linear normalization. The derivative acts on the entire polynomial, even when the extra pair of hoppings goes to the other chirality. On an ordinary radial source the Laplacian of its squared norm gives 8.

Absorb γ(s), γ(r) into the hopping matrices Aₓ=γ(s)Uₓ, Aᵧ=γ(r)Uᵧ. The two off-diagonal chiral blocks of each A are independent Haar SU(2) conditional on the source direction, with laws independent of that direction. In the trace the remaining Clifford factor is

    γ(r) (γ(s) γ(r) − (s·r) I) γ(s) = (s·r) γ(r) γ(s) − I.

The spherical average is −3I/4. This leaves (3/2) tr(Aₓ Vₓᵧ Aᵧ†), a sum over the two chiral blocks. The shared Vₓᵧ can be removed at one old endpoint, since all other incident independent Haar blocks retain their laws. Do this once for both triangles.

In the selected chiral block the two spoke occupancies are odd. For independent Haar SU(2) matrices U,V and a single Haar W,

    E[2 tr(U V†) U ⊗ V] = E[W ⊗ W].

Indeed the trace is twice the scalar product of the two unit quaternions. Their second moments are I/4. The identity also holds with conjugated or transposed entries. A cubic occupancy in one lift splits into a double and a single across the two determinant replicas below. The double selects det U=1, leaving the same linear average. A pair in the other lift integrates independently. Thus the trace gives a factor 1/2 and identifies the two odd transports. Remove their common W by a row rotation at that center. Old-site parity forces the **same** selected lift at C and D. Sum over its two possible choices.

The resulting factor per mixed center is

    2² · 4² · (3/2) · (1/2) / (120 · 30) = 1/75.

There are n−2 doubled volume stars, each with factor 1/75. The common 75^(−n) cancels against the unmarked volume denominator. The center labels distinguish interactions so each unordered placement enters once.

## Four-corner rule

In the selected lift put identity blocks on the coherent square Cx,Cy,Dx,Dy, each to power one in its source. Each corner consumes one degree. Assign every remaining radial pair to a lift. Demand total degree two per old vertex and at most two per center in each lift. Count marks as ordinary edges at this step, with the correction below. Remove the coherent square to read the ordinary graph.

* Cycles give 3, including cycles of two distinct parallel edges. A path touching no coherent corner gives 2. A path with one corner endpoint gives 1. Apply these rules in both lifts, with corners present only in the selected lift.
* Include the following factor **once** for the entire square together with all paths whose two ends are corners. Same side means C–D or x–y. Opposite sides means a center and an old site.

| Paths between corners | Factor |
|---|---:|
| None | −4 |
| One, same side | +2 |
| One, opposite sides | −6 |
| Two, both same side | +3 |
| Two, both opposite sides | −9 |

To see the reduction, expand det(I+AA†) as the sum of absolute squares of minors. Each replica matches the same sets of selected row and column indices. A Haar-averaged ordinary edge either uses one entry per replica with identical row and column colors and weight 1/2, or uses a determinant double in one replica and nothing in the other, with weight 1. At an interior vertex singles propagate and doubles alternate replicas. A free endpoint requires singles. Along a path of L singles with e corner endpoints, fix the color used by the path at each corner. There are two assignments per ordinary vertex, hence weight 2^(L+1−e)/2^L. Each corner still has one free color summed by the residual calculation. An ordinary cycle has one singles contribution and two alternating assignments.

Matched singles can be removed first by the same row and column permutations in both replicas, so their signs cancel. Doubles reorder in blocks of two with even permutation. Only the residual coherent permutation signs remain. For a path of doubles the two ends use the same replica for odd length and opposite replicas for even length. Thus the shortest representative of each parity suffices. The exact enumeration in [square.py](square.py) appends selected row and column masks, charging an inversion for each already selected index larger than the new one in its replica. It rejects overlaps and requires both masks to agree at completed vertices. The table follows by summing these signed coefficients, also checked for representatives up to length six.

## Coinciding marks

Multiply by 8 per ordinary mark. For a mark on a physical chord spoke in the **other** lift give its pair weight 12 instead, since the source was cubic before splitting. In the selected lift a coinciding mark can be represented by a virtual additional parallel edge with weight 8. This last rule incorporates the 12 by an exact change of polynomial coefficient.

| Selected-lift cubes | Additional corner path | Actual coefficient | Virtual coefficient |
|---|---|---:|---:|
| One | None | −4 | −6 |
| One | Between remaining corners | −6 | −9 |
| Two, disjoint | None | −4 | −9 |

The actual column times 12 per cube equals the virtual column times 8 per cube. The same elimination of ordinary paths applies. Distinct parallel physical spokes always use the ordinary weight.

## Controls and scope

The [log](square.log) recovers the earlier two-center calculation before imposing old saturation. For 0,1,2 shared spectator sites, both orientations combined and with the factor 1/5625 removed, the full zero-phase weights are −288, −176, −136. Keeping only circulating square arrows gives −288, −208, −168. Also projecting spectator frequencies to zero gives −288, −208, −152, the [prior pure harmonic](../../LAW-0283/odd/README.md). These operations cannot generally be interchanged with evaluation at zero phases.

The derivation is analytical. The residual determinant sums use integers and fractions. The cubature tests use exactly representable small dyadic numbers and check the spherical moments, both Clifford orderings and the Haar transport tensor. Z3 gives two exclusions and two local witnesses, conditional on the degree and sign inputs. Lean checks the degree implications, scalar prefactor, path recurrences and cubic rescalings. Neither solver formalizes the Haar integral or the whole-lattice sum. Run `bash replay.sh` in the parent environment or use `--skip-lean` to omit Lean.
