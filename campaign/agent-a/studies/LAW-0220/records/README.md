# Separate clocks and moving distances from one order

[Plan](plan.md) · [Loss challenge](loss-plan.md) · [Refinement](revision.md) · [Lean](Interval.lean) · [Checks](check.py) · [Log](check.log) · [Replay](replay.sh)

**Result.** The [64-octave mixing order](../../LAW-0219/order.md) can serve as its own interval probe. Two counts recover a clock ratio and six different counts reconstruct a moving arm in 3+1 dimensions. The [previous uniform translations](../../LAW-0219/records/README.md), repeated shifts, mirrored receivers, known null pair, heights, path labels, independent copy and calibrated density are unnecessary for this reader. The evaluator still prepares labeled sites near prescribed trajectories, supplies a causal cone and uses its geometry for the proof and scoring. No derivation of these operations or of an absolute unit follows.

## Reader

**Analytical geometry with Lean reductions.** Name a finite set of actual sites. The only numerical records are strict interval sizes Nᵢⱼ, counting z with i≺z≺j. Count all such sites, including other labeled sites if they intervene. For fixed timelike tags in the chart write σᵢⱼ for squared proper time. A stationary process of intensity λ gives mean count λ V σᵢⱼ², V=π/24 by [IntervalCount.vol](Interval.lean) after the radial reduction. The argument for selected, potentially biased tags appears below. Use Sᵢⱼ=√Nᵢⱼ as a reading of σ in common unknown units.

The clock uses sites O, A, C and reports √(S_OC/S_OA). For the moving ruler take fresh O,F,B,C on another segment of the order. Let OF be the rest axis, with duration T unknown. The path O≺B≺C≺F needs no time or spatial coordinate labels in the reader. Define

    sᵢⱼ = Sᵢⱼ / S_OF,
    tᵢ = (1 + s_Oᵢ − s_ᵢF)/2,     rᵢ² = tᵢ² − s_Oᵢ       for i=B,C,
    m = (t_C−t_B)² − s_BC,
    arm/k = √[2 r_B² + 2 r_C² − m] / (t_B+t_C),
    speed = √max(0, m/(t_C−t_B)²).

At ideal values tᵢ and rᵢ are rest-frame time and spatial radius in units of T. This follows by subtracting the squared chords as in [read and norm](Interval.lean). The displacement squared in the same units is m. For spatial vectors x and y, 2|x|²+2|y|²−|x−y|²=|x+y|² by the componentwise [pair identity](Interval.lean). Thus the arm is the norm of the midpoint position of a linearly moving receiver divided by the mean arrival delay k. The speed is the secant speed, with zero projection used for a negative estimated square. Increasing or decreasing radial distance is distinguished by the sign of r_C²−r_B² when resolved. [arm and velocity](Interval.lean) prove the collinear algebra. Angular orientation remains free. Without the motion assumption, only the midpoint of the two sampled positions and the secant are reconstructed. No clock-panel data enter.

## Finite-volume bound for the actual correlated sites

**A/P.** Consider an unselected diamond of proper duration T in chart units. Use the parent height profile w on [1,H], H=2⁶⁶, with Z=19/4, λ=16 Catalan Z/(π³ζ(4)), κ=1/(65 ln 2). Set

    R = (∫ b² w(b)db)²/Z = [7/3+κ(1/2−1/H)]²/Z,
    c = C₀ R ζ(2)/ζ(3),     C₀=3/(2π Catalan),
    d(T) = ζ(3)[3+log(1+H²T²/2)].

Here c is the raw future-null coefficient including all primitive multiplicities. Optionally apply further independent retention h to all events. Then

    Var(N)/(E N)² ≤ f(T) = 1/(h λ V T⁴) + [4π c+8π R d(T)]/(λ V T²).

To see this use the [non-null sheets](../../LAW-0217/intensity.md) and the [divisor discrepancy bound](../../LAW-0219/scale/README.md). Let J(s) be the pair overlap of the unit diamond against δ((x−y)²−s), integrating both points. It vanishes outside [−1,1] and ∫J=V². At time difference t the spatial radius r=√max(0,t²−s) may be clipped at 1 because the overlap vanishes there. With radial Jacobian r/2 the remaining intersection volume at that displacement is at most V and increases weakly with s. Indeed each time slice is the overlap of two balls whose separation decreases. Slicing those balls parallel to the displacement gives intervals whose overlap decreases with separation. [IntervalCount.variation](Interval.lean) bounds the variation of the product by 2V on every partition. Integrating over directions and −1≤t≤1 gives sup J≤4πV, total variation ≤8πV.

At root and partner heights b,c′, the non-null contribution before the height factor is the sum over both signs of Pₘ J(±2m/(bc′T²)), m≥1. Partial sums of Pₘ have discrepancy ≤d(T) for all needed indices by the parent divisor estimate with m≤H²T²/2. Partial summation gives total error ≤8πV d(T) as the two signed half-axis variations add. The mean part is P̄ bc′ T² V²/2. Average with root law b³w(b)db/Z and partner factor c′²w(c′)dc′/b. The mean part gives λ T² V² and the error multiplier is R. The null contribution is c J(0), covering both time directions. Multiplying by h²λT⁶ and restoring the diagonal yields the bound. This uses finite two-point information. No independence between intervals, Gaussian fluctuations, finite third moment or independent redraws of the lattice are assumed.

## One finite realization

**A/C.** Multiply all evaluator coordinates by L. Clock centers are O=(0,0), A=(.5,0), C=(.375,.125). Ruler centers have additional time offset 4, O=(0,0), F=(1.2,0), B=(.45,.35−.1v), C=(.65,.35+.1v), with unused axes zero. Take v=0,.8,−.2 and reversed control −.8. All required pairs remain timelike. The targets refer to the nominal preparations. Choose each label anywhere in the open diamond of time half-width ε=10⁻⁷ around its center, including adversarial site selections. All tags in a shared window may use the same site. Require no decision for missing tags, invalid causal order, zero counts, unordered inferred arrival times, undefined arm or an incomplete ledger. These count as failures. No selection on the successful count is allowed.

Each actual interval contains the fixed interval between the later pole of the lower tag window and the earlier pole of the upper one. It is contained in the opposite fixed interval by transitivity. These bounds hold simultaneously for every tag choice, even if choices use the rest of the sample. The bounding endpoints are external solely in this proof. Their normalized time differences vary by ±2ε, and all bounding durations exceed .119L. With d=.0001, a union bound using [IntervalCount.tail](Interval.lean) gives a failure probability at most

    19 f(2εL) + 52 f(.119L)/d².

The first term counts possible empty windows and the second counts all lower and upper interval excursions. Repeated windows and repeated pairs are counted conservatively. The function f decreases in T by differentiation. At L=10⁹ the bound exceeds one. At L=10¹² the total falls below **7.26×10⁻⁶** for the primary profile with h=1. Such enormous windows contain order L⁴ sites. These are analytic guarantees, not a proposed practical apparatus. The arbitrarily chosen coordinate scale in the proof is absent from the formulas used by the reader.

[Arb](check.log) propagates the count boxes and optional adversarial deletion of up to .1% **per counted interval** after tag choice. Independent worst-case boxes even permit inconsistent deletions between queries. No new sites may be fabricated. The speed calculation cancels the repeated OF factor first, using the exact identity

    speed² before projection = 1 − 4 S_OF S_BC / (S_OC−S_OB+S_BF−S_CF)².

| Quantity | Target | Error cap without deletion | Error cap with .1% deletion |
|---|---:|---:|---:|
| Clock ratio, relative | .707107 | .0052% | .031% |
| Arm ratio, relative, all motions | .636364 | .024% | .139% |
| Speed, absolute, static | 0 | .01774 | .04308 |
| Speed, absolute, either fast direction | .8 | .000071 | .000413 |
| Speed, absolute, slow approach | .2 | .000757 | .004511 |

The nonstatic radial signs pass, with no sign claimed for zero speed. The initial independent static speed box with loss reached .05585, failing to certify the .05 goal. Cancellation above tightened the bound without changing the estimator. The control with opposite static positions is incompatible with the observed causal chain by Z3. The [refinement](revision.md) also enlarged the union count for the reversed case.

## An exact same-record adversary

**Analytical coupling with Lean and Z3 checks.** The preceding loss cap matters. Give a stronger adversary hidden height access and arbitrary position-dependent visibility. Restrict the archive to the diamond with axial tips at times −.01 and 5.21. Include only visible sites and the label identities, excluding a trusted counter of latent sites. Take times t relative to the lower pole and coordinates in L units. Apply the time-like special conformal map

    D=1+2at+a²(t²−|x|²),     t′=[t+a(t²−|x|²)]/D,     x′=x/D,     a=2.

The original and transformed preparations each have the same underlying lattice law. Indeed in the chart centered at the lower pole, use parameter s=a/L and transform ambient coordinates (B,y⁰,y_space,C) to (B+2s y⁰−2s²C,y⁰−2sC,y_space,C). This connected isometry preserves the lattice probability by Haar invariance, and [special](Interval.lean) verifies its quadratic form. It maps each lift height b to bD. Every squared chord is divided by the two endpoint D factors by the ambient pairing. The map preserves time orientation since t±|x| transform by z↦z/(1+az), increasing by [axial](Interval.lean) and Z3. The image of the experiment is its new diamond, with all labeled windows carried along.

In the original archive keep each low-height site independently with probability p=10⁻¹⁴ and report no high sites. In the transformed archive first apply its own original retention w(bD). Report only sites whose inverse height b lies in [1,2], with conditional probability p/w(bD). Since 1≤D≤(1+2·5.22)², eligible transformed heights are at most 261.7472. Their retention exceeds 4.72×10⁻¹². The initial time-origin convention would have allowed D<1. Using the lower pole guarantees support. By [common](Interval.lean), identical independent uniform marks can couple these decisions per primitive site so that every visible site coincides under the map. Both worlds then have the **same complete visible order** and the same label choices when the selection rule is carried along. This includes the distribution of missing tags, order-derived diagnostics and silent offers. It excludes any access to absolute window settings, unobserved erasures or underlying heights by the reader.

For that low-only archive in the first world the same sandwich calculation uses Z=15/4, H=2, R=196/135 and h=p. At L=10¹² it gives failure bound below 8.31×10⁻⁶. Yet the transformed physical clock ratio lies near **.81515** and the transformed static-case midpoint arm near **.596**, with secant speed near **.14**, by Arb over all anchor windows. The comparison is the arm of the linear interpolation of the two transformed receiver events in the transformed OF frame. No assertion is made that the complete transformed path is inertial. Observed order data alone cannot reject this adversary. This construction assumes severe, patterned and unaudited loss. A calibrated density standard or a trusted bound on latent erasures can exclude it.

**Scope.** Eleven Lean theorems use Mathlib 4.19.0. A function-reduction step and a redundant tactic were corrected during compilation. Geometric disintegration, count covariance, preparation interpretation and the Haar coupling remain analytical outside Lean. The interval and solver tests certify conditional formulas. No physical trials or lattice samples were taken. Temporal and spatial ratios here use order cardinalities after label assignment. Both the chart and the experimental targeting supply geometry. A fundamental metric with the same records remains fully viable.
