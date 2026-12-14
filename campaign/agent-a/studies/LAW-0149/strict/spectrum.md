# The moving family still has at least ten extra pairs

**Conditional spectrum in the same gauge window.** The four-parameter directed extension at the original geometry had a sharp ten-pair example. The bound continues to hold throughout the local [eight-shape, four-amplitude family](family149.md). This is an exploratory follow-up. The argument also applies to other local deformations retaining the subcomplex and polynomial columns below. We do not assume that all allowed deformations preserve them.

## A lower bound that survives motion

On the cover write the charged complex as an extension of the x quotient $A$ by the y subcomplex $B$. Their summands in the sheared basis are
$$
A=(0,2,3,4,5,10),\qquad B=(1,6,7,8,9,11,12).
$$
The Euler and adjusted rows preserve $B$. The four perturbations annihilate it. In particular $B$ is still the ordinary y monad with the mixed normal, while $A$ retains the x cubic row. The connecting morphism may change. Its value is immaterial for the bound.

Order characters as $0,1,2$ here. In the finite ambient line-cohomology resolution the following dimensions are independent of the moving coefficients. Only ranks of differentials can change. The [calculation](floor.py) enumerates the terms, computes central ranks and checks the central charged cups. See [output](floor.log).

| Block | Degree zero | Incoming rank at the origin | Outgoing rank at the origin or upper bound |
|---|---|---|---|
| $A$ | $(7,5,5)$ | $(1,0,0)$ | $(6,5,5)$ at the origin |
| $B$ | $(8,5,5)$ | $(1,0,0)$ | At most $(7,5,5)$ nearby |

The first line gives $H^0(A)=0$. This persists locally by openness of the nonzero minors and the complex identity. The incoming Euler map for $B$ keeps rank one in the invariant sector. Thus the image into degree one has dimension at most $(7,5,5)$.

The y cubic and mixed normal provide **closed polynomial sections** in degree one. With no exterior generators these have multiplicities $(8,6,6)$ and $(6,5,5)$. They are terminal columns for every shape. Both the internal differential and every longer correction to the transferred differential vanish on them. The possible boundaries have already been bounded, including relations by the varying defining equations. It follows that
$$
h^1(B)\ \ge\ (14,11,11)-(7,5,5)=(7,6,6).
$$
Since $H^0(A)=0$, the long exact sequence injects $H^1(B)$ into $H^1(E)$. The equivariant index stays fixed and $H^0(E)=H^3(E)=0$ locally. Subtract three net chiral families in each character. The vectorlike pair counts satisfy
$$
(l,q,r)\ \ge\ (4,3,3).
$$
The last two entries agree so exchanging character order does not affect this bound. [Lean](Floor.lean) verifies the inequalities and the saturation consequence. Z3 excludes fewer than ten under the bound and allows nine when one invariant column is lost. The latter is an adversarial arithmetic control. It supplies no actual bundle realizing nine.

## Sharpness

At the central balanced ray the leading charged differential has entries $(1,5),(1,10),(8,10),(10,12),(9,13)$ with signs $+,+,+,+,-$ in the stored basis. The three sector ranks are $(2,1,1)$. The corresponding leading terms of minors are nonzero, so these ranks give lower bounds on lifts for sufficiently small nonzero amplitude. Starting with $(6,4,4)$ pairs gives upper bounds matching all three lower bounds. Equality persists on a nonempty open set by the same minor argument. Exceptional loci may have more pairs.

This is a cohomology count at the charged origin. Additional interactions, a Higgs expectation value or deformations coupling $B$ back into $A$ can change the physical question. The rank-seven boundary candidates are outside this proof. If their first-order ranks survive, fewer than ten pairs would be possible.

For the convention $Q=(3,\bar3,1)$ of geometric character 2 and $Q^c=(\bar3,1,3)$ of character 1, order the factors as color, left, right. The assumed supersymmetric one-loop coefficients are $3(q+r,l+q,l+r)$, giving $(18,21,21)$ on the sharp locus. Swapping the last two entries changes the labels on unbalanced examples. Equal entries here cannot verify a convention or determine threshold corrections.
