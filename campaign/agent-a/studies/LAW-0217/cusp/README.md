# Counts in a conformal lattice and noise on the null rays

[Plan](plan.md) · [Soft extension](soft.md) · [Lean](Moments.lean) · [Checks](powers.py) · [Scores](powers.log) · [Replay](replay.sh)

**Independent mathematical audit.** In the hard band 1≤b≤2 a bounded open window has count tail of order M⁻³. Thus the variance is finite, but even the third moment fails. The raw null-neighbor count has infinite second moment at a typical site. The proposed saturated-plane selection gives a uniformly bounded degree on each compact window. For arbitrary independent soft thinning with finite ∫b³w db, the ordinary count variance still exists. The proofs use analytical geometry and measure arguments with Lean and solver steps identified below.

## Coordinates and inputs

Write the ambient quadratic form as 2BC+y² with (+−−−) on the four y coordinates. A primitive null lattice point v=(B,y,C) with B=b>0 maps to x=y/b. Distinct positive-chart primitive vectors cannot have the same image, since they would be positive multiples. Use gℤ⁶, g from the invariant probability on G/Γ for the connected real special orthogonal group and its integer stabilizer. All windows, scales and chart coordinates in this audit are supplied. This does not resolve the metric rival.

Let e₁ be the B-axis, e₂ the y-vector (1,1,0,0), f₁ the C-axis and f₂ the y-vector (1,−1,0,0)/2. In this rational Witt basis order the blocks as e₁,e₂, the two transverse y axes, f₂,f₁. The standard lattice meets the first plane in precisely ℤe₁+ℤe₂. Its vectors there are primitive exactly for coprime coefficients.

## Upper bound over the entire ensemble

**Analytical reduction.** Use the rational minimal parabolic stabilizing the first null flag. The external reduction input is the finite Siegel-set cover theorem of Borel and Harish-Chandra, in the rational form stated in [Dospinescu, Lecture 11, “Siegel sets and reduction theory”](https://dospinescu.perso.math.cnrs.fr/Lec11.pdf#page=46) and discussed by [Daw and Orr, §2](https://academic.oup.com/imrn/article/2022/20/16138/6322312). The form has rational Witt index two, equal to its real rank. The central anisotropic orthogonal factor is compact. Passing to the identity component or a finite-index arithmetic subgroup only requires finitely many pieces.

Invert the cover for Γ backslash G. Representatives have the form

    g=k a n c,    a=diag(exp(−t),exp(−u),1,1,exp(u),exp(t)),
    t−u≥−D,    u≥−D,

with fixed D, k compact orthogonal in the Witt coordinates, n bounded upper unipotent, and c one of finitely many rational matrices. Compact centralizer factors can be absorbed into k and the bounded unipotent set. Inversion preserves Haar measure. In the original upper triangular decomposition the diagonal expands the positive root spaces by weights t−u, t+u, t,t,u,u. These are the positive weights of the exterior square of the defining representation, identified with the Lie algebra using the form. Dividing by the resulting conjugation Jacobian gives the Haar density const·exp(−4t−2u) dk dt du dn in the displayed inverse coordinates.

For any compact chart window with 1≤b≤2, the ambient target is bounded. The possible inputs cℤ⁶ lie in a single denominator grid. Count compatible coordinates from last to first, with lower coordinates already fixed, so upper-triangular shear merely translates each permitted interval. Last four coordinates have O(1) options each. The first two give O(exp(t+u)) altogether. This counts even nonprimitive, nonnull inputs.

After shifting the lower limits by constants let i=t−u+D and j=u+D. Then N≤C exp(i+2j) with density bounded by C' exp(−4i−6j). For q<3 the q-moment integral converges by geometric summation over unit boxes ([Moment.exponent and upper](Moments.lean), q>0). For the tail put v=i+2j. Integrating exp(−3v−i)/2 over 0≤i≤v and v≥log(M/C) gives O(M⁻³).

## The lower bound uses a whole rational plane

Take blocks with L≤u≤L+η, 0<t−u<η, k,n in small fixed neighborhoods of identity, c=1. Their Haar volume is comparable to exp(−6L) for fixed small η>0. A uniform multiplicity bound within each block suffices. If g and g′ lie in the same block and gγ=g′ for γ integral, then gγeᵢ is O(exp(−L)), i=1,2. Counting from the last coordinate, discreteness forces the last four coordinates of γeᵢ to vanish for sufficiently large L. Thus γ preserves the first plane. So does k⁻¹k′, since a,n preserve it. This compact orthogonal map preserves the dual plane as well, because it commutes with the matrix of the form, an involution in the Witt basis. Therefore it is block diagonal for the three two-dimensional blocks. The matrix a⁻¹k⁻¹k′a′ is bounded uniformly in L as the expansion factors on corresponding blocks cancel. The bounded n factors leave γ in a fixed compact set. There are only finitely many such integer matrices. No independence between successive blocks is required.

Work first in a neighborhood of x=0, allowed by translation invariance. In the balanced plane at R=exp L, take coprime integers n₁,n₂ with n₁/R in [5/4,3/2) and n₂/R in [β,2β), β>0 small. At k=n=I, t=u=L the chart point has b=n₁/R and x=(n₂/n₁)(1,1,0,0). Choosing β small enough puts the rectangle strictly in the test window. The same holds on the block after shrinking the fixed neighborhoods and η, by continuity in the scaled coordinates. All these points lie on one null line, since their ambient representatives are mutually orthogonal. The coprime count is area times R²/ζ(2)+O(R log R), by summing the Möbius inclusion-exclusion count over common divisors d≤2R, with rectangular rounding error O(R/d+1) per d.

Hence on a set of probability at least c R⁻⁶ the window contains a null chain of at least c'R² events. Choosing R proportional to √M proves the matching lower tail. Integrating the tail implies logarithmic growth of E[min(N,M)³] and divergence of all moments of order at least three. [Moment.lower](Moments.lean) verifies the critical series implication for disjoint box integrals, while the tail argument needs only the single-block bound. In contrast a bounded u and growing t give the weaker fourth-power threshold in the all-input upper estimate.

**Finite check.** [powers.py](powers.py) computes roots from all pairs of defining weights, verifies chamber and separation bounds in Z3 and counts the balanced rectangle at β=1/8. At R=2048 there are 79,819 primitive points. The normalized count .0190303 compares to the Arb limiting coefficient .0189977. The unbalanced control counts only the contracted axis in the same b interval, with no primitive survivors there. The code also retains a closed-band endpoint witness for the lift multiplicity. These examples do not approximate Haar probabilities.

## What a receiver sees

For a chain of N sites the sum over sites of squared preceding counts is at least N³/8 for N≥2 by [Moment.row and rowCost](Moments.lean). The maximal chain length in the window has the same tail order just proved. Consequently the mean sum of raw squared past-null degrees in that window is infinite. The stationary Palm identity bounds this sum's expectation above by intensity times window volume times the typical site's mean squared degree in the difference window. This proves divergence even on a small bounded offset window containing the origin. Arbitrary signed weights or deliberate selection can change the result.

**Saturation saves the compact degree.** At a primitive top v, consider null neighbors w with v·w=0. Require [w] primitive in the lattice quotient of the orthogonal complement by ℤv. This quotient has Lorentz signature. Proportional primitive classes differ by sign. Lifts of one such projective class have form ±w+jv, with at most two integers j per sign compatible with 1≤b≤2. Distinct projective classes give nonzero integral pairing, since independent real null vectors in the quotient cannot be orthogonal. Thus |(w−w′)²|≥2 and Euclidean ambient separation is at least √2 ([Moment.separated](Moments.lean)). Packing one representative per class proves a uniform compact degree bound. The corresponding chart chord has absolute square ≥1/2. This result assumes the saturation tag is available. It does not reconstruct it from ordinary counts.

## Removing both cutoffs

**Exploratory analytical extension.** Independently keep a primitive point with probability w(b) between zero and one. Assume 0<∫b³w(b)db<∞. The mean measure is a constant times b³ db dx, by transitivity on nonzero null vectors and the ambient delta-measure Jacobian. Its constant is finite and nonzero by the hard-window bounds. Local finiteness follows from finite expected retained count.

For R≥1, the ambient transformation (B,y,C)↦(B/R,y,RC) sends the unthinned shell R≤b≤2R in W to the hard band in RW. This is a group element, so their counts have identical laws. Tiling RW by O(R⁴) translates of a fixed box and using the L² triangle inequality yields a second moment ≤ C R⁸.

For distinct positive-chart points, the ambient vectors are linearly independent with integer inner product k. For each k, the invariant ordered pair measure on that stratum is a constant cₖ≥0 times

    b³ b′³ δ(−bb′(x−x′)²/2−k) db db′ dx dx′.

Indeed Witt extension gives transitivity under the full real orthogonal group on each independent-pair stratum, including the totally isotropic plane at zero. For the connected group one may have finitely many orbits. For this scalar pair bound we can use the full group: the full integer stabilizer meets every component by time-axis reflection, transverse reflection and their products. Thus the connected Haar lattice law also has the full invariance. The reference measure is invariant by its three ambient Gram constraints, whose gradients are independent on independent pairs. Local finiteness of each coefficient follows from the hard-band bound on sufficiently large windows at fixed k. The diagonal is handled separately by the first moment.

Write J_W(s)=∫_{W²}δ((x−x′)²−s) dx dx′. It is bounded with compact support for bounded W, by enclosing the difference set in a box and integrating out spatial radius with Jacobian 2π√(time²−s) on the allowed domain. Choose a sufficiently large fixed box W so J_W has a positive lower bound on [−2,2], by restricting differences to a time strip away from zero with positive box overlap. Then every |k|≤R² contributes ≥c cₖ R⁶ in the shell R≤b,b′≤2R. Comparison with the tiling bound yields

    Σ_{|k|≤H} cₖ ≤ C(1+H).

[Moment.average and factor](Moments.lean) check the scaling algebra. For arbitrary bounded W only |k|≤C_W bb′ can occur. The b,b′ density integrated over W² is therefore bounded by C'_W(b² b′²+b³ b′³). Multiplying by w(b)w(b′) proves the second-moment claim, since ∫b²w is also finite. The constant for null pairs is positive by the balanced patch. This argument requires no radial smoothness of w.

The third moment still diverges. Select a bounded interval [l,h] away from zero with positive ∫w(b)db/b. Apply a further left dilation B↦dB, x↦x/d to the balanced block, averaging d with logarithmic density on [l/2,h]. Take β and the block neighborhoods small enough so all the displayed points stay in the window for this whole range. Every candidate then survives with at least a common positive probability after this averaging. Since there are order R² candidates, a fixed positive fraction of trials keep order R² of them by the bounded-fraction mean inequality. For each fixed d, left translation preserves Haar and the within-block multiplicity bound. The same M⁻³ lower tail follows.

For w(b)≤C b^(−p) at b≥1 with p>4, all q in [1,3) are finite. In a large dyadic shell the unthinned L^q norm is O(R⁴) by tiling. Conditional on the sites the retained shell count has third moment ≤μ+3μ²+μ³ with μ≤C R^(−p) N. Here N is the unthinned shell count. Its conditional q-moment is consequently O(μ^(q/3)+μ^q), giving summable dyadic L^q norms. At R<1 partition a fixed box into scaled boxes and use stationarity and superadditivity of the q power to bound each shell q-moment by O(R⁴). No compact-degree bound for arbitrary soft marks is inferred.

Run bash replay.sh with the parent environment. Eight Lean theorems in Moments.lean rely on Mathlib v4.19.0. Reduction theory, the Haar geometry, orbit laws and point-process moment arguments are analytical inputs or derivations outside Lean.
