# A soft plane without a plane symmetry

[Forecast](design.md) · [Code](soft.py) · [Exact results](soft.log) · [Lean](Plane.lean) · [Dependencies](Plane.log)

**Independent challenge.** At the [parent collective saddle](../../LAW-0282/collective.md) the critical Gaussian has planes of zeros. Neither an independent plus reflection on one plane nor a translation of its common amplitude protects these modes. The first instability of the local critical potential is already visible at leading large copy number. This concerns the extra directional coupling of the parent. It cannot establish the phase of the original coned action.

## What symmetry fails?

Use unit mass, L=K=0, N independent copies and the endpoint convention of the parent. A Hubbard–Stratonovich source H has effective action per copy

    Γ(H) = Σsites tr H²/(2g) − log ⟨exp Σedges wₑ Qₑ⟩₀,
    wₑ = rᵀ(Hᵢ+Hⱼ)r/2,   Qₑ = fₑ·fₑ.

Work on even periodic boxes of side ≥6, so that clusters through fourth order lift without winding. P=diag(1,−1,0,0) is plus. T=diag(1,1,−2,0) is orthogonal to it. Both have zero projection onto all half rays. The affected graph is the ordinary integer grid of alternating old and axial center sites. Three different tests are important.

1. **Reflect plus locally on a plane.** Take the plane x₃=0, x₄=1, put P at x=e₄ and put T at y=x+e₁+e₃ outside the plane. The marks have no common edge. Their unsigned incidence sums overlap with nonzero product only at x+e₁, with values 1/2 and −1. The [edge covariance](../../LAW-0282/lattice.md) gives −256·(1/2)·(−1)=128. Flipping plus on that plane negates this covariance. The same objection applies to exchanging axes 1,2 geometrically only on this plane about x. A global exchange also moves y and preserves the answer.
2. **Reflect only the common soft amplitude** while fixing the orthogonal complement. At quadratic order that reflection works. Keep P constant on the plane, with two independent localized T sources at x and x+e₁. Both are orthogonal to the soft mode. The mixed third cumulant is 8704. It reverses sign if the second source is moved to x+e₂. The common-amplitude reflection alone therefore fails at cubic order.
3. **Translate the common amplitude.** Within pure P sources the integer planes really do decouple. Only rays 1,2 contribute. Swapping those axes in one isolated plane makes its potential even. However the critical potential along that plane is +991232 t⁴+O(t⁶) per old vertex in the plane for H=tP. A continuous shift is already broken at fourth order.

Consequently extrapolating the symmetry of the projected sector to the full functional is invalid. These tests do not classify arbitrary transformations that also change the other fields.

## Leading anisotropy

For a uniform diagonal traceless h take H=t h at old sites and the corresponding projection at each center. Per old vertex the total squared norm is 2 tr h². The quadratic cumulant is 1280 tr h², so that g=1/640 cancels the quadratic potential. For h=diag(3,−1,−1,−1) one gets

    Γ(t h) / (number of old sites) = −262144 t³ + 32980992 t⁴ + O(t⁵).

The negative cubic makes the symmetric saddle unstable at threshold. At fixed finite volume the single-copy expectation is a polynomial equal to one at zero, so its real logarithm is analytic near zero. The sign for small positive t is independent of omitted higher orders. This also excludes global minimization at zero for some couplings just below the quadratic threshold by continuity. It does not locate a thermodynamic transition.

For a general uniform traceless tensor h, each of the three orthogonal four-axis frames b supplies four diagonal entries aᵦᵢ=rᵦᵢᵀ h rᵦᵢ. Their sum within each frame is zero. The three diagonal traceless subspaces are mutually orthogonal by the squared inter-frame overlaps 1/4 and span all nine dimensions. Thus Σ aᵦᵢ²=tr h². The cubic cumulant per old site is

    κ₃ = 65536 Σ aᵦᵢ³.

Indeed, write S=Σedges wₑ³. The four connected ordered triple shapes are one edge thrice, a repeated edge with a neighbor, a three-edge star, and a path. Their cumulants are −8192, −2048, 4096, 2048. Each incident weight sum vanishes, so the corresponding ordered weight sums are S, −6S, 4S and 6S. The star follows by expanding the zero incident sum cubed. For a path each end of the middle edge contributes minus its own weight, and there is no triangle. The result is 32768 S. Each axis has two rays per old vertex. The same local formula applies to arbitrary matched soft fields before dividing by volume.

For four entries with zero sum write them as (x+y+z,x−y−z,−x+y−z,−x−y+z)/2. Their squared sum is x²+y²+z² and cubic sum is 3xyz. The largest cubic at fixed squared norm s is s^(3/2)/√3 by the arithmetic-geometric mean inequality. Summing this bound over the three frames gives a strict loss whenever two frames carry nonzero norm. The strongest uniform descending direction therefore favors **one elongated short axis**, with eigenvalues proportional to (3,−1,−1,−1). There are twelve equivalent unoriented axes. This is a local directional preference. No global ordered state or fluctuation-selected vacuum is claimed. No symmetry-protected flat direction requires a loop correction to expose this failure.

## Verification

For each edge multiset take the chiral source coefficient from the [parent graph rule](../../LAW-0282/gas/README.md), multiplied by ∏ₑ 4^k k!(k+1)! for multiplicity k on each edge. The code independently compares every raw moment to four distinguishable matching colors. Through degree four the only correction to the matching count is +2 for a simple square, one per chiral layer. Connected moments follow by subtracting all proper partitions rooted at the first edge. Fix the first edge in its positive direction at the origin and enumerate all connected multiset extensions, restoring ordered multiplicities of the remaining slots. There are two integer sites per old vertex. A restricted two-dimensional run checks the pure P sector. Mixed cubic tags use a separate finite support enumeration.

Lean verifies seven algebraic steps, including the quadratic cancellation, the fourth-order lifting, cubic sign with a bounded remainder and the uniaxial inequality. Z3 checks the reflected mixed term and the restricted null. The diagram enumeration, analytic remainder argument and interpretation are outside Lean. Run bash replay.sh with the parent dependencies, optionally --skip-lean.
