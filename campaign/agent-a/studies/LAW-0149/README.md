# LAW-0149 · Can the geometry and matter equations hold together?

**Yes on a twelve-parameter family near 0111. The same structure that makes it solvable leaves at least ten extra charged pairs.** The more promising mixed direction fails a reciprocal equation at fixed geometry. Even allowing geometry to begin changing at second order cannot rescue it through seventh order, subject to the cyclic comparison below. Four first velocities remained open in this calculation. [LAW-0150](../LAW-0150/README.md) subsequently tested them and the balanced finite jet. The original archive is retained unchanged. For the heterotic $L_\infty$ and holomorphic Chern–Simons framework see [Ashmore et al.](https://arxiv.org/abs/1806.08367).

[Issue 327](https://github.com/prabhatg/no-time-physics/issues/327) · [Protocol](protocol.md) · [Previous result](../LAW-0148/README.md) · [Replay and review](review.md) · [Archive](../../archives/LAW-0149.zip)

## Why this matters for unification

A compactification can produce three net chiral families and still have too much charged matter. A way to give extra particles mass can also spoil the equations for the internal geometry. We tested both on the same deformation. This calculation narrows the model and gives a conditional neutral mass relation. It establishes neither a physical vacuum nor an observation of new physics.

Here **0111** means that the bilinear in two copies of projective three-space is $x_1y_1+x_2y_2+x_3y_3$. The other two defining equations are the Fermat cubics. We use the same free order-three quotient and the tangent bundle as the reference on each nearby geometry. **1110** omits the last diagonal instead. This is a classical large-volume singlet calculation. Set charged expectation values to zero, use the supersymmetric gauge window, omit additional superpotentials and require a regular, nonzero normalization of the cyclic trace. The parameter $t$ measures deformation amplitude. There is no physical time evolution in these equations.

```mermaid
flowchart TD
    G["0111 geometry and invariant bundle"] --> S["Directed extension"]
    G --> M["Mixed tangent"]
    G --> B["Rank-seven candidates"]
    S --> F["8 shapes and 4 amplitudes"]
    F --> L["At least 10 extra pairs"]
    M --> X["Fixed shape fails at order 6"]
    M --> D["Delayed motion fails by order 7"]
    M --> A["4 first velocities open"]
    B --> H["Fixed shape passes through 4 and bundle through 5"]
```

### What survived

| Case | Joint test and residual | Freedom established |
|---|---|---|
| Pure 16 and balanced 12,13,16,17 at 0111 | [Exact polynomial construction](strict/family149.md). Bundle curvature zero identically. Triangularity gives zero partial shape gradients under the cyclic assumption. Classical D terms vanish locally under the stability hypotheses | Eight independent shape coordinates and four independent bundle amplitudes. At either small nonzero central ray exactly eight shape velocities. Other bundle moduli uncounted |
| Mixed $a_{16}+3a_{21}+a_{24}$ at fixed 0111 | [All nine gradients](shapes.md) vanish through degree five on the repaired jet. Every degree-six bundle lift fails $F_{X_1}$ at degree six | 15 second additions through degree four, 13 through five, three nine-dimensional choices at six for the bundle alone. No joint sixth-order lift |
| Same mixed direction, geometry moving from degree two | [Weighted scalar test](moving.md). If both gradients vanish through six, the seventh bundle source pairs to $108T\ne 0$ | Eight second shape coefficients and 13 free second bundle additions after the stated fifth bundle and third shape constraints. No joint jet through seven. Existence through six undecided |
| Mixed direction, arbitrary first velocities | Four tangential velocities and the normal velocity are excluded. The next normal coefficient vanishes | $X_1,Y_1,b_{22},b_{33}$ remain at the first test. The delayed-motion exclusion does not cover nonzero first velocities |
| [Rank-seven families](boundary/README.md) 17-1 and 34-1 | At fixed geometry the bundle residual vanishes through five and the shape residual through four. One omitted condition would give $24/55$ on a test point | Nine tangent parameters per family. Twelve free second additions for each tangent. [Moving test](boundary/order4.md) leaves three velocities generically, four on a sublocus, through bundle four and shape three |
| 1110 comparison | [Replayed](inputs/reciprocal.log) the nonzero reciprocal response $24C/13$ to compensating the missing diagonal, versus $2C$ for both 0111 controls | The specified normal change alone is excluded. The calculation gives no preference between the geometries |

All counts are complex chart dimensions or counts of coefficients. Finite jets do not establish stable bundles. We give classical D-flatness only for genuine small holomorphic families under the assumptions below.

## The exact family and its cost

Put $b=b_{01}$ and $c=b_{10}$. Set $b_{00}=bc$. The new bilinear factors in the first two coordinates as $(x_1+b x_0)(y_1+c y_0)$. Two shears and an Euler-compatible change of the cubic rows give four closed bundle cochains with all sixteen products zero. The other six shape coordinates are arbitrary locally. In the sheared coordinates the four cochains map only from the x quotient into the y subcomplex. A separate [second-order calculation](strict/strict149.log) verifies all 45 polarized bundle equations at nonzero pure amplitude. It admits a normal compensation with a pole in the amplitude. The reciprocal equation excludes that normal velocity. A partial shape derivative holding the bundle fixed would miss this distinction.

The [charged bound](strict/spectrum.md) uses closed polynomial sections of the y subcomplex. At least $(7,6,6)$ degree-one modes survive, including the three net families per sector. Hence at least $(4,3,3)$ vectorlike pairs survive. The balanced ray attains the bound. This obstruction applies to the stated local directed construction. The rank-seven candidates would leave at most seven pairs if their first-order lifts survive on a true branch.

## What fails in the mixed construction

The [earlier repair](../LAW-0147/audit/sixth-review.md) was correct for the bundle equation. Put $\theta^3=2$. Applying the ordinary residue too soon gives two different answers, $-19\theta/2$ and $-23\theta/2$, for the fifth derivative coefficient in the $X_1$ shape test. Subtracting twisted boundaries gives $-9\theta$ in both orders. Integrating gives $-3C\theta/2$ at order six. Varying every admissible fixed-geometry lift yields
$$
[t^6]F_{X_1}=-C T^2/3,\qquad 2T^3=-27.
$$
Removing the cubic repair produces the expected missing-diagonal derivative $-12\theta$ at derivative degree three. Both a silent test and a calculation that ignored the changing boundary would give misleading answers.

For delayed geometry motion the sixth bundle projection depends on two new combinations, $n-b_{01}b_{10}$ and $X_1$, where $n$ is the fourth normal coefficient. The unknown terms in the action independent of the free bundle coordinates matter. The [argument](moving.md) restricts their Euler weights and includes the effect of the next shape velocity. It leaves the radial obstruction nonzero even without solving for all these terms. This analytical step is the highest priority for independent review.

## A conditional structural relation for moduli

Under the [kinetic and symmetry assumptions](physics/kinetics.md), two neutral singular values turn on linearly with amplitude on surviving branches with $Qa\ne0$, where $Q$ is the Hessian of the normal mixed quadratic. The missing-coordinate phase forces their leading slopes to agree if the metric respects that phase at the reference point. Thus
$$
\lim_{t\to 0}\frac{m_+}{m_-}=1.
$$
This is a conditional structural relation for moduli on existing branches. Higher-order effects and supersymmetry breaking may split the pair. No accessible experimental test has been derived. It is separate from the charged pair count. A positive metric change reverses the illustrative mixed versus balanced slope ranking at $k=16/35$. The absolute scale and a dynamical selection of 0111 or 1110 remain unknown.

For the actual family, require smooth free fibers, a locally free bundle, a common invariant polarization, irreducible reference holonomy and sufficiently small deformation. Openness of stability and the zero-slope Hermitian Yang–Mills correspondence then give classical D-flatness at the charged origin. The determinant and second Chern class remain those of the tangent bundle. A [separate Wilson-line test](physics/kinetics.md) treats the specified product lift. A pointwise Bianchi solution in a fixed flux sector, the corrected kinetic metric, stabilization and thresholds remain open. No observational calibration or measured spectrum enters.

## Next decision at the original checkpoint

Test the remaining invariant shape velocities and the two rank-seven families jointly one order higher. A branch reaching fewer than ten pairs would have to evade the subcomplex bound. Prefer a left-right balanced survivor, then compute its actual neutral metric and threshold spectrum. [Review instructions and cross-sector limits](review.md) identify what would change these conclusions.
