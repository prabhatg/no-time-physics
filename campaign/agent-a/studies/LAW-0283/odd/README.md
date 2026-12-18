# A unit phase harmonic from the full mixed action

[Design](design.md) · [Exact checks](odd.py) · [Log](odd.log) · [Lean](Odd.lean) · [Dependencies](Odd.log)

The [forward result](../../LAW-0282/transfer.md) has a linkwise π redundancy. A shared neutral spin chord in the full coned D₄ action breaks it. At unit monomer mass take **formal Taylor coefficients at zero couplings** on a sufficiently large torus, for example even period ≥8. Use independent compact phases in the two terms of each f with opposite signs, and keep the Spin(4) curvature triangles neutral. Let x,y be neighboring old sites and c,d distinct common centers with short edges to both. Let Φ be the oriented sum of phases around c,x,d,y,c. Extract the pure cos Φ term in log Z, with zero Fourier frequency on every other link.

| Distance of c,d | Pairs per long edge xy | Coefficient multiplying L²K² cos Φ |
|---|---:|---:|
| 1 | 12 | −3992/5625 |
| √2 | 3 | −512/625 |

These are the two orientations combined. They sum **all** placements for that harmonic and coupling monomial. There may also be K⁴ terms, and this coefficient by itself cannot set a measured gauge stiffness. It is distinct from the leading strong-limit partition at fixed K/t². The numerical distances above label the external embedding alone.

## Filtering the placements

A Haar center flip on a short spin link demands even total usage by f and the triangle holonomies. Its phase frequency modulo two counts only the f usage. Thus the two triangles must together cover the four odd short links, with no repetition. Each has at most two short sides. They must be cxy and dxy, sharing the long link xy. If an old site roots such a curvature term, its two f edges are long. To provide the required odd pair at that center then needs at least two V factors, since a single V has one or four short edges. Even a center-rooted R needs at least one V there because its two f spokes avoid x,y. There are only two V factors. Hence each center must root both one V and one R. Their spoke parity requires identical facets at each center. The V and R permutations carry the same orientation sign, which therefore squares out. All four interactions are distinct. The exponential's factorials cancel the label permutations.

No disconnected subtraction changes this coefficient. A factor carrying any odd link must contain a triangle. An isolated R term in a Haar monomial is excluded by long and short sign parity together, since V has four odd links and R has five. A lone V has zero mean. A VV factor without curvature carries only even frequencies, and an RR factor cannot support this square by the same short-edge argument. This also rules out a lower-degree source for this harmonic. The test uses the full action, including old roots. No independent averaging of shared triangles was imposed.

## The local Clifford contraction

At center c choose facet x,y,z,w. The factor is the determinant divided by 120 times Hᵢⱼ fᵢ_cz fⱼ_cw /30 with Hᵢⱼ=ε_abij F_ab. As in the [marked source method](../../LAW-0282/metric/README.md) use a linear vector source per f. After averaging the independent spin links on z,w the generator is radial in each spectator source. Two derivatives give 2δᵢⱼ times extraction of one squared radius. There are four such links across the two centers, including when z or w is a shared vertex. The ε tensor remaining at c contracts H to

    T_ab = ε_abij Hᵢⱼ = −2 tr(γₐ γᵦ P) for a≠b,   T_aa=0.

Gauge-fix the tree cx,dx,xy to identity. With U the cy spin matrix the triangle product P is U†. Averaging T_ab U gives −γₐ γᵦ for a≠b by the SU(2) second moment separately on each chirality. Thus Σ_b γᵦ E[T_ab U] = 3γₐ. The reverse path gives its adjoint. The independent Clifford check evaluates these averages on 64 pairs of signed quaternion axes.

Eliminating old sites by the Schur complement of the unit mass matrix gives a two-center determinant. The chosen oriented paths via x and y insert matrices γₐ γₑ and its adjoint in opposite off-diagonal blocks, with the y path weighted by 3². Each of the 16 choices a,e gives the same integral since γₐ γₑ is in Spin(4) and spectator transport is Haar. Absorb it into that transport. The two path variables now add scalar matrices sI,uI to those blocks. We need their mixed coefficient. The sign from a fermion loop is retained by this determinant.

## Shared spectators and a necessary phase projection

Let a,b be the two spectator squared radii at c, and f,g the two at d. Put X=(1+a+b)(1+f+g). Relabel the spectators so p=af for one shared leaf, q=bg for the second, with absent terms set to zero. Each chiral off-diagonal spectator block has the law

    Y = √p U + exp(iθ) √q W

up to a common phase, with U,W independent Haar SU(2) matrices. Opposite chiral blocks are independent **at fixed phases**. θ is the phase difference of the two spectator paths. The omitted common phase cancels in the moments used below. Write R=p+q and B=p²+q²+(1+2cos 2θ)pq. Each block determinant is det[X I−(Y+sI)(Y†+uI)]. Its averaged constant is X²−2XR+B, its two linear coefficients vanish by the central sign, and the su coefficient is −2X+R. Indeed E|tr Y|²=R and E|det Y|²=B by independence and the second moment of tr(U†W). The two chiralities then give

    2(−2X+R)(X²−2XR+B).

Project the other link frequencies to zero by averaging cos 2θ to zero. The neutral spectator value would give the wrong pure-square coefficient at two shared leaves. Extracting abfg yields −144, −104, −76 for zero, one, two shared leaves. Multiply by 2·16·9·2⁴/(120·30)² for orientations, Clifford pairs, contraction, radial derivatives and normalization. Direct enumeration of pairs of facets gives multiplicities (9,6,1) at unit spacing and (16,0,0) at √2. This gives the table. At zero shared leaves the result also follows by separately eliminating both private spectators at each center, yielding an effective path strength 24·12/(120·30)=2/25. Two orientations give −2 tr[(2I/25)²]=−32/625.

The follow-up homogeneous sum and shared-leaf projection extend the initial tagged forecast. The physical selection and determinant reduction are analytical. Lean checks the placement count implication and polynomial algebra. Z3 checks two exclusions and one witness, conditional on the parity reduction. The checks use small Gaussian integers, dyadic Haar averages, symbolic polynomials and exact fractions. Run `bash replay.sh` in the parent environment. With `--skip-lean` only Lean recompilation is omitted.
