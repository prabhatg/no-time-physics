# Relabeling, six conditions and the compass test

[Lean](Core.lean) · [Exact checks](gates.py) · [Parent character proof](../LAW-0282/characters/README.md) · [Nonlinear collective audit](compass/README.md)

## What moves?

On fixed oriented incidence data the link bilinear f, the action, Haar links and site Berezin measure have no vertex coordinate arguments. Arbitrarily reassigning coordinates without changing those data leaves the entire generating integral Z[J] for edge dot products unchanged for fixed edge-indexed J. Taking two source derivatives of log Z leaves the same connected matrix C. Where defined this gives ∂C/∂Xᵢ=0. It holds for **every** such matrix, including independent local contacts. For reconstructed sources W(X), the variation of W†CW instead differentiates the two external W factors. The [parent determinant cancellation](../LAW-0281/simplex/README.md) and the relabel and movingSource declarations isolate these steps. A change of triangulation is another operation.

This invariance acts trivially on the integration variables and the edge records. Linearized gauge symmetry would shift a physical field by p=qξᵀ+ξqᵀ and force a null direction of the ungauged inverse action. The trivial identity cannot force that Ward relation. The collective term cost additional directional tags, but no such dynamical coordinate invariance has been established even before adding it. Emergent gauge symmetry at a critical point is still possible.

## Why exactly six?

Assume a single symmetric field, analytic expansion and unbroken F₄, with the parent invariant basis. Write the uniform action as u tr(h²)+v(tr h)². The kinetic coordinates are A,B,C,D,E on

    q²tr(h²), q²(tr h)², qᵀh²q, (qᵀhq)tr h, H₆(q,q,h,h).

Here H₆ uses the [long-root harmonic](../LAW-0282/characters/README.md). The two orders must separately annihilate pure gauge shifts. Mixed bilinear tests force u=v=0. With x,y,z three coordinate unit vectors the remaining necessary combinations are

| Momentum and insertion | Must vanish |
|---|---|
| x, pure xy shear | 2A+C+4E |
| x, pure xx | A+B+C+D−3E |
| x, xx mixed with yy | 2B+D+2E |
| x+y, shear between x+y and z, divided by four | 2A+C−4E |

The [integer evaluator](gates.py) contracts these exact rows. Their kernel is (A,−A,−2A,2A,0). Conversely substitution cancels every gauge shift. For q≠0 this combination equals A q² times tr(hₜ²)−(tr hₜ)² with hₜ projected perpendicular to q on both indices. Lean constructs the linear transformation

    (u,v,A,B,C,D,E) ↔ (A ; u,v,B+A,C+2A,D−2A,E)

and proves both inverses and the zero-defect equivalence. This exhibits six independent real coordinates transverse to the Einstein line. A healthy sign is an extra inequality. The count concerns a local analytic inverse for a single field, not the number of knobs in every microscopic theory. One-parameter paths generically miss the line. A correlated family can cross it, and Z3 checks such a witness at parameter 2. Counting does not logically require six adjustable couplings or predict a plane of zero modes.

## Was the collective extension protected?

The full collective auxiliary functional from #604 fails the proposed reflection of a single plane already through a mixed covariance of 128. Reflecting just the common soft amplitude with its orthogonal complement fixed fails at a mixed third cumulant of 8704. For a common plus perturbation the tuned effective potential starts with +991232 t⁴. For a uniaxial traceless perturbation diag(3,−1,−1,−1) it begins with −262144 t³. Thus the symmetric saddle is already unstable at its quadratic threshold. At fixed uniform norm the cubic favors one of twelve short axes. [The derivation](compass/README.md) checks these candidate symmetries and the leading anisotropy. This result needs no fluctuation-induced lifting assumption. It gives no global phase diagram of the original theory.
