# A finite boost can exclude every refit

**Proved reduction, certified instances.** The original test transported one solution by a prescribed congruence. An independent physical reviewer proposed the stronger test below. It allows every new solution of the affine constraints on the same predecessors, keeping the standard component norm, identity diagonal and h fixed.

Write u=t−x. Boost by b=exp(η) along x so that u′=u/b. Take a unit spinor v of σₓ eigenvalue −1. For any selected active rows J let A be the union of their pasts. Feed in (uᵢ−c)v on A and zero elsewhere. On every row in J the constant and first moments force output (2hb+c−uⱼ)v, since the input on that row's past agrees with the affine function (bu′−c)v. Thus

$$
 \|L\|^2\ \ge\ \frac{\sum_{j\in J}(2hb+c-u_j)^2}{\sum_{i\in A}(u_i-c)^2}.
$$

For just one row choose c=uⱼ. The denominator is finite and does not grow with b. [Lean](Null.lean) proves the cleared boost inequality and the original near-null estimate. **No nonempty finite active set works in all boost frames with these conventions**, even if every frame gets to refit. A boost-dependent inner product, a changing active set or a changing step lies outside the proof. The statement concerns a fixed finite sample, with no conclusion about the order of continuum and boost limits.

For sharper numbers choose the first ℓ active events sorted by (u,j). The [generator](joint.py) and [independent verifier](jointcheck.py) compare exact integers. The last seven lines in [joint.log](joint.log) give n, K, ℓ, 100c, size of A and the squared lower bounds at b=2.718 and b=7/2. Every numerator summand before squaring is positive at the smaller b, so the lower bounds persist for increasing b. The seven cases fail at 7/2. Six fail already at rapidity one by exp(1)>2.718. The 1024,128 case remains undecided there. The 1024,85 exclusion extends to every smaller cutoff by row restriction. This includes the 68 solution. These are exploratory witnesses chosen on the scored histories.

## Nonzero field

Use the common saturated-path prescription on the rounded points. Divide the sum of phase products by the zero-field number of paths. Endpoint phases telescope even on interfering paths. The [numerical probes](probe.py) retain single-path comparisons and now also use the full sum on the original seven certificates. The [additional 68-row-cutoff solution](case1024_68.json.gz) fails positivity after dressing.

A singular-vector search [provides](direction.py) an integer [input](direction.txt). [The checker](transport.py) does no singular-value calculation. It enumerates covers independently, accumulates path amplitudes in reverse order with integer counts, and applies the exact rational stencil with 112-bit rigorous complex ball enclosures for the exponentials. It requires the ratio of output to input squared norms strictly between 1005/1000 and 1007/1000. This is a certified violation for this prescription on one stencil. Neither charge covariance nor free contraction guarantees contraction of that stencil in a nonzero field. Existence of a different simultaneously contractive stencil is open.

The [integer verifier](rays.py) checks the same witness independently. It applies the Taylor polynomial of degree 32 per cover at the exact rational angle, with absolute error per component at most 3³³/33! < 10⁻¹³. Integer endpoints enclose every sum, product and division outward. Its [two bounds and denominator](rays.log) certify the strict ratio without a floating-point eigensolve or a transcendental library in the acceptance test.
