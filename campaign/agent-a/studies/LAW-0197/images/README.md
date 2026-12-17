# How much does exact lattice recoil change the soft prediction?

**Certified second-order comparison, conditional on the reductions below.** At side 768 the two independent charged lines lose 18.7603607–18.7603614 millionths of energy at momentum two when their periodic mode sums are replaced by infinite-volume integrals. The previous signed soft estimate overstates the loss by just 0.0213992–0.0214002 millionths. A larger loss was needed for agreement. After the same static bulk replacement as in LAW-0196 the moving score still exceeds 1.02661, under this additional correction.

| L | Rest loss × 10⁶ | Moving loss × 10⁶ | Soft minus moving × 10⁶ | Score at least | Extra relief needed × 10⁶ |
|---:|---:|---:|---:|---:|---:|
|384|.0005762–.0005767|37.4779595–37.4779601|.0855611–.0855623|1.03192|33.1689|
|512|.0002430–.0002435|28.1245019–28.1245026|.0481383–.0481394|1.03018|30.5218|
|768|.0000718–.0000723|18.7603607–18.7603614|.0213992–.0214002|1.02661|25.1320|

The loss intervals concern the full Brillouin zone at order e². The score columns apply those changes to previously certified finite-box brackets, keeping the neutral transverse contribution fixed. Higher orders on the charged line and the neutral finite-size changes have no bound here. There is no inference that the infinite-volume gap actually fails.

[Plan](plan.md) · [Supplementary test](refinement.md) · [Mode sums](moments.txt) · [Scores](scores.txt) · [Lean](Tube.lean) · [Z3](guard.py) · [Independent interval computation](check.cpp) · [Replay](replay.sh)

## Where the coefficient comes from

Use the [LAW-0196 Maxwell conventions](../../LAW-0196/maxwell/README.md) with e²=1/8 and a=π/4. Time and length scales are supplied, and the field is three-dimensional while each charge moves on one axial wire. For dimensionless angle θ, set

    K(θ)=2 sin(θ/2),    d(θ)=2+cos θ,    C=3(cosh a+2),
    W(θ)=acosh(C/d(θ)−2),     O(θ)=acosh(9/d(θ)−2).

Write p=0 or 1 for physical momentum per line, P=ap, and D=Σ K(θᵢ)², Ω=√Σ O(θᵢ)². The axial component is x, Δ=W(P)−W(P−x) and J=Δ/K(x) with the derivative at x=0. At zero coupling the second-order vacuum-to-one-photon transition and its adjoint contribute an energy shift −F to two independent charges at equal partition, where

    F = e²/a × average [ (1−K(x)²/D) J² / (Ω(Ω−Δ)) ].

The mode weight has 1/(2Ω), canceled by the two charges. At finite L the average uses L⁻³ over the periodic grid with the spatial zero removed. In the infinite-volume coefficient it uses uniform measure on [−π,π]³ divided by (2π)³. The positive reported losses are F∞−F_L. These use the exact trigonometric dispersion and recoil denominator of the **bare** line. The frequency integral is already performed in this Hamiltonian. There is no independent choice of longitudinal coupling here.

**Certified finite partition check.** [Arb](partition.py) verifies the following support inequalities for every discrete axial momentum. Write c(k)=min(distance to 0 on the periodic zone,2), w(k)=W(ak)/a, v=w′(1). Then w(k)≥w(1)+v[c(k)−1], strictly unless |k|=1. At rest use slope zero with strict inequality away from zero. Each nonzero photon costs strictly more than v c(k) by the axial test and positivity of transverse energy. The uncapped bound fails at the zone edge k=4. The capped distance remains subadditive by the circular triangle inequality and the [SMT check](guard.log). Thus at total momentum two the unique free threshold uses two +1 lines, with no photons. The same argument at momentum one gives the unique free one-line state. At fixed finite L these vacua are isolated, so the coefficient follows by ordinary isolated-level perturbation theory for the linear field coupling. This argument supplies no uniform radius of convergence in L. The smallest off-contact charge support margin at 768 is only about .0000193. Persistence of the minimizing partition at finite coupling is an assumption of the correction.

## Removing the apparent photon singularity

**Analytic reduction and certified tube.** Fold all angles to the positive octant and average p and −p for the axial sign. Split by largest coordinate. Write the angles as πr times a permutation of (1,s,t), each integration variable in [0,1]. The Jacobian for normalized octant measure is r². In one sector x=πr, in two equivalent sectors x=πrs. Define H=K(πru)/(πr) and B=O(πru)/(πr) for u equal to 1, s or t. Replace K,O,Δ in the angular factor by H,B,H_axial J, respectively, and multiply by e²/(aπ²). This cancels the radial singularity, without dropping a neighborhood of zero.

[Complex domain verifier](domain.py) uses the following removable forms, with z=πru/2, d=d(P) and g=d(P−2z).

    sinc(z)=sin(z)/z,    A(z)=asinh(z)/z,
    H=u sinc(z),    c=√(3/d(2z)),    B=H c A(c sin z),
    b=2C sin(P−z)/[√d √g (√(C−d)√(C−3g)+√(C−3d)√(C−g))],
    J=b A(b sin z).

The formula for B uses cosh O−1=6 sin²z/d(2z). The secant formula uses cosh W(P)−cosh W(P−2z)=2C sin(P−z)sin z/(dg), the hyperbolic difference identity and the positive half-angle roots. All removable factors take their analytic values at the origin. The [node generator](grid.py) uses the original expressions instead.

In one coordinate at a time, cover real parts [−1/16,17/16] and imaginary parts [0,1/16] by recursive dyadic boxes, extending to negative imaginary parts by conjugation. Other coordinates remain real in [0,1]. Check the pair (r,s) with either member complex. The pair (r,t) has the identical bounds by renaming. For largest-coordinate H² the real part exceeds .3, and each other H² has real part above −.05. Each modulus is below 9. For B² the corresponding lower bounds are .25 and −.05. Thus Re ΣH²>.2 and Re √ΣB²>.38. The denominator after subtracting H_axial J has real part above .04. To check this, use Re √z≥√(Re z) for positive real part and bound each unseen subordinate by −.05. The axial factor satisfies |J|<4. These strict inequalities and the branch checks give analyticity throughout the required neighborhoods. The absolute bound on the three sectors combined is 3·18·16/(.2·.38·.04)<300000 before the overall normalization.

For sinc at |z|<.6 take the quartic series and bound the tail by |z|⁶/4500. For A at |z|<.45 take the quartic series and bound the tail by |z|⁶/15. The first omitted coefficients are 1/5040 and 5/112 in magnitude, with geometric tail checks in [guard.py](guard.py). Else require |Im z|<1 for A. At real center b₀ let I be the segment average of (1+t²)⁻¹ᐟ² from b₀ to z. Use A(z)=A(b₀)+(z−b₀)[I−A(b₀)]/z. An interval rectangle enclosing the segment bounds its average. When the real box crosses zero, use A(z)=∫₀¹(1+t²z²)⁻¹ᐟ²dt directly.

## Directed integration and independent checks

**Certified arithmetic.** The Bernstein ellipse mapped to [0,1] of parameter ρ=1.13 lies strictly inside the checked rectangle. For one coordinate, analytic continuation to the ellipse with bound M gives Chebyshev coefficients bounded by 2Mρ⁻ᵏ, by the Laurent circle formula. Truncation after degree 687 has error at most 2Mρ⁻⁶⁸⁷/(ρ−1). The 344-point Gauss–Legendre rule on [0,1] integrates this polynomial exactly and has positive weights summing to one. Comparing integral and quadrature doubles the tail. Three telescoping replacements cost at most 12Mρ⁻⁶⁸⁷/(ρ−1)<10⁻¹³. This argument needs analyticity in one variable at a time. The ellipse theorem, Gaussian exactness, perturbation theory and coordinate changes are analytic inputs. Lean proves the telescope and directed correction implications. Arb and rational comparisons certify the boxes and numerical constants.

The mesh generator encloses every table value by one 10⁻¹⁴ tick in either direction using Arb. C++ sums separately with round-to-nearest binary64 and nextafter on every endpoint operation, square root included. Known nonnegativity is used only for squares, weights and positive sums. No fast math or contraction. Reflections include single copies at the zone edges. The omitted transverse-zero axial cells have vanishing projection, with the spatial zero itself excluded. The independent opposite-sign line average is also valid at the zone edge by periodicity. The initial proposal encoded the finite normalization after division by L³ and lost precision. The final checker moves this exact integer division after encoding.

[moments.txt](moments.txt) contains L then lower and upper positive F at rest and in motion, in 10⁻¹³ ticks. L=0 is the integral quadrature before one tick of widening. [scores.txt](scores.txt) gives L, paired rest and moving losses, paired soft-minus-moving differences in 10⁻¹³ ticks, paired rest × ℓ³ and difference × ℓ² in billionths, the score floor in billionths and minimum additional relief in 10⁻¹³ ticks. [Prior data](prior.txt) transcribe the first nine [energy rows](../../LAW-0196/maxwell/verified.txt), three [origin shifts](../../LAW-0196/green/shifts.txt) and [signed coefficient](../../LAW-0196/maxwell/ewald.log). [Scoring](score.py) reconstructs the full static correction under the earlier controls. Rest recalibration adds the same change to both threshold and neutral level and cancels from each binding gap. Lower the rest gap by its two-line loss and likewise the moving gap. The calibrated rest threshold stays at most two in this prescription. Using its upper endpoint and the largest rest deficit maximizes the kinematic target. The smallest remaining moving deficit divided by this target gives the displayed score floors.

## A finite subleading discriminator

**Certified exploratory arithmetic.** In physical momentum magnitude q, set u equal to the axial directional cosine, v=w′(p), h=w″(p)/2. The Doppler denominator uses Δ/a=vqu−hq²u²+O(q³), and J=v−hqu+O(q²). After reflecting u, the angular response multiplying 1/q² starts with the previous soft factor. Its linear coefficient is

    −h v²u²(3−v²u²)(1−u²)/(1−v²u²)² .

The centered photon stencil first changes at quadratic order in the normalized angular factor. At rest the leading angular numerator is h²q²u²(1−u²). Z3 checks the cleared expansion algebra. The measurements suggest a higher-power correction at rest. On these three cubes the rest loss times ℓ³ lies in (.0157,.0160). The moving soft overestimate times ℓ² lies in (.00778,.00779), but the three enclosures are strictly ordered and disjoint. Even here exact equality to a single inverse-square term fails. No scaling law is inferred.

A model that changes the off-shell transverse vertex or dresses the neutral branch can evade this charged-line test. Both must be controlled before interpreting the finite excess as intrinsic. A fundamental metric giving identical records remains possible.
