# Two count instruments on the entire superposition

[Forecast](plan.md) · [Lean](Superpose.lean) · [Proof log](Superpose.log) · [Arb and Z3](check.py) · [Results](check.log) · [Replay](replay.sh)

**Finding.** Use every event, without knowing any layer, lift or density. The clock and moving ruler of [LAW-0220](../../LAW-0220/records/README.md) work on the new order. A simultaneous bound extends the interval reader to tags selected after seeing the order. A secret monitor can test its loss assumption. Remove that monitor and a pair of visible orders can coincide exactly even when the true moving ruler misses the 5% gate. P denotes Lean proofs of named steps, C certified calculations and A analytical arguments outside Lean. No sites or detector trials were simulated.

## Count concentration across infinitely many layers

**A/P.** In the supplied 3+1 Minkowski chart let V=π/24. Superpose independent hard charts of scale ℓᵢ=i^(3/4), i≥1. Allow a common retained height range [1,H], 1<H≤2, using H=2 for the full experiment. In the notation of the [arithmetic intensity](../../LAW-0217/intensity.md), set

    Z=(H⁴−1)/4,   λ=16 Catalan Z/(π³ζ(4)),   ρ=λζ(3),
    R=[(H³−1)/3]²/Z,     c=C₀ R ζ(2)/ζ(3),     C₀=3/(2π Catalan),
    d(T)=ζ(3)[3+log(1+H²T²/2)],   K(T)=4π c+8πR d(T).

For a fixed geometric diamond of proper duration T, the strict count N has mean ρVT⁴. The [one-chart pair estimate](../../LAW-0220/records/README.md) at T/ℓᵢ bounds the variance in layer i by its mean plus λV K(T) T⁶/ℓᵢ⁶, since d is increasing. That estimate uses the raw null coefficient and both signs of the non-null sheets. It requires no third moment. Independent centered layers have zero cross integrals. [Superpose.step](Superpose.lean) adds the second moments. The whole count is almost surely finite by finite total mean, so centered partial sums converge almost surely. [Superpose.countable](Superpose.lean) bounds the limit second moment by Fatou. Summing ℓᵢ⁻⁴ and ℓᵢ⁻⁶ gives

    Var(N)/(E N)² ≤ f(T) = 1/(ρVT⁴) + K(T) ζ(9/2)/(ζ(3) ρ V T²).

This decreases with T by differentiation. For H=2, ρ≈1.96856082688. A common change in all ℓᵢ rescales the intensity inversely with the fourth power, preserving the order under common coordinate dilation.

## Two independent readings

**A/P/C.** The reader knows the identities and order of tagged sites. It counts all observed intervening sites. Write Sᵢⱼ=√Nᵢⱼ. The clock uses only O,A,C and reads √(S_OC/S_OA). For a separate ruler take O≺B≺C≺F, with all six counts distinct queries. Define

    sᵢⱼ=Sᵢⱼ/S_OF,   tᵢ=(1+s_Oᵢ−sᵢF)/2,   rᵢ²=tᵢ²−s_Oᵢ   for i=B,C,
    m=(t_C−t_B)²−s_BC,
    arm ratio = √(2r_B²+2r_C²−m)/(t_B+t_C),
    secant speed = √max(0, 1−4 S_OF S_BC/(S_OC−S_OB+S_BF−S_CF)²).

At exact geometric means the tᵢ are fractions of the OF rest duration by subtracting squared chords. The numerator of the arm is the norm of the sum of the spatial positions in those units. Thus the ratio measures the distance of the midpoint of those two positions divided by mean delay. Interpreting it as the position at midpoint time assumes uniform motion. The sign of r_C²−r_B² distinguishes increasing and decreasing radius when resolved. [Time, midpoint and velocity](Superpose.lean) verify the reductions along one axis. The vector extension uses the sum of that component identity as in the parent. No clock-panel reading enters the ruler.

Use a common lab diamond with axial tips at 0 and 1.25, scaling every coordinate by L. Before scaling, clock centers are (.01,0), (.51,0), (.385,.125). Ruler centers are (.02,0), (1.22,0), (.47,.35−.1v), (.67,.35+.1v) in O,F,B,C order, with v=0,.8,−.2,−.8. All lie inside the lab. Pick tags anywhere in their open axial diamonds of time half-width ε=10⁻⁷. Missing intended tags, invalid order or expressions, or failed count gates count against success. The probability guarantee assumes complete tag availability when the windows are populated. Bounded loss below concerns the subsequent interval readings, and cannot guarantee the survival of targeted labels.

Each actual interval lies between the fixed intervals formed by shifting the preparation centers' times inwards and outwards by ε at each end. Every bounding proper duration exceeds .119L. With δ=.0001 the joint failure probability, including a check on the whole lab count, is at most

    19 f(2εL)+[52 f(.119L)+f(1.25L)]/δ².

This is Chebyshev and a union bound on empty tag windows, the two bounding counts per query and the whole lab. At 10⁹ it exceeds one, so it gives no guarantee. At 10¹² it is below 2.02×10⁻⁶. [Arb](check.log) propagates the bounding counts with optional deletion up to .1% per query.

| Gate | No deletion | .1% deletion allowed |
|---|---:|---:|
| Clock .707107, relative error | ≤.0052% | ≤.031% |
| Arm 7/11 across all four velocities, relative error | ≤.024% | ≤.139% |
| Static speed, absolute error | ≤.01774 | ≤.04308 |
| Speed .8 either way, absolute error | ≤.000071 | ≤.000413 |
| Speed .2 approaching, absolute error | ≤.000757 | ≤.004511 |

Nonstatic radial signs pass. The repeated OF factor is canceled before bounding speed. Directly boxing m/(t_C−t_B)² yields an inconclusive .05585 static upper speed with loss.

## Arbitrary tags and an audit of selective loss

**A/P/C.** Gate on observed interval counts at least 10¹⁸ and at least 1/20000 of the visible lab total, with the same absolute minimum on the lab total. The benchmark queries clear both cuts under the preceding count event at L=10¹² and 10⁶⁰. No target ratio, velocity or reference count from another panel enters these cuts.

For L=10⁶⁰ one can certify the geometry of **all** such queries simultaneously. Let N₀=ρVL⁴. In normalized lab coordinates round each endpoint to the nearest grid of mesh h=10⁻⁸ and move the rounded times by ±2h for inner and outer brackets. The sum of time and spatial rounding errors is at most (1+√3)h/2<2h. Transitivity gives nested intervals. At most (5/h)⁸ grid pairs in [−2,2]⁴ are needed. Restrict to the relevant timelike grid pairs of duration ≤2L. All their counts differ from their expectations by at most 10⁻¹⁰ N₀ except on an event of probability at most

    (5/h)⁸ 2⁸ f(2L)/10⁻²⁰ < 1.06×10⁻²⁴.

Here the absolute variance bound increases with duration. The lab tips also lie on the grid. For normalized squared chord σ, [Superpose.offset](Superpose.lean) bounds the change in σ by 18h, from timing perturbation ≤5h and radial change ≤2h. Under ≤.1% deletion the lab shows at least 2.43 N₀. Thus any accepted comparable pair must have σ>.01 by its outer bracket. This implies a time-minus-radius margin above 7h, so its inner bracket is future timelike. [Z3](check.py) verifies that (σ±18h)² with additional error ±10⁻¹⁰ gives relative count error at most δ. This statement is simultaneous even for tags chosen maliciously from the archive. For an arbitrary accepted panel a reader can therefore box each true squared chord in common unknown units between S/√(1+δ) and S/√[.999(1−δ)], then propagate these boxes and abstain for ill-conditioned ratios. The fixed numerical errors above are for the benchmark configurations alone. Neither the large lab nor its completeness is generated by the counting formulas.

For a simple audit, secretly and independently mark every **latent** site with probability p=10⁻¹⁰ before reporting. Preserve its identity and a trusted comparison with the visible archive. Any monitored omission vetoes the run. Erasures must be fixed without the audit marks. On the good lab-count event at either scale 10¹² or 10⁶⁰ there are fewer than 10²⁴¹ sites. The chance of avoiding detection for a fixed bad interval containing ≥10¹⁸ visible and more than .1% missing is ≤exp(−10⁵) by [Superpose.witness](Superpose.lean). Even union bounding over the whole lab and all endpoint pairs gives log probability below −98000. This controls false acceptance. Benign loss can trigger the veto too. A downstream monitor cannot see upstream loss, and maliciously suppressing the tag windows can force abstention. No complete detector, cheap implementation or practical scale is inferred.

## Same visible order despite a different clock and ruler

**A/P/C.** Remove the monitor and let the detector access lift heights privately. Use normalized coordinates with the lab lower tip at zero. For a>0 put

    D=1+2at+a²(t²−|x|²),   M=(1+1.25a)²,   H=2/M,
    t′=[t+a(t²−|x|²)]/D,   x′=x/D.

On this lab, D=(1+a(t−|x|))(1+a(t+|x|)) lies in [1,M]. Apply the [parent ambient isometry](../../LAW-0220/records/README.md) to each layer with shear parameter aℓᵢ/L in that layer's chart coordinates. It acts on the underlying lattices before the height cut. [Superpose.shear](Superpose.lean) verifies the preserved form. Haar invariance keeps the original joint law. Heights transform as b′=bD, squared chords divide by D at both endpoints and causal orientation is preserved. The lab becomes a diamond of duration 1.25L/(1+1.25a).

In the first world retain exactly 1≤b≤H. In the second world retain only transformed lab sites with inverse height b′/D in [1,H]. All are available because 1≤bD≤2 by [Superpose.support](Superpose.lean). Hence the full visible orders coincide, including absent tags when windows and choices are carried along. The source fraction of expected counts retained is P=(H⁴−1)/15. The corresponding image fraction is P M² from the volume ratio. The image's local retention varies as P D⁴. No reader access to latent totals, physical window shapes or hidden heights is allowed.

| a | Retained source / image | Image clock | Image static-preparation arm | Image secant speed |
|---:|---:|---:|---:|---:|
| .10 | 34.91% / 55.91% | .71567 | .61744 | .066 |
| .20 | 11.23% / 27.41% | .72372 | .59987 | .125 |
| .25 | 5.45% / 16.16% | .72756 | .59156 | .152 |

These are rounded intervals from [the log](check.log). Each source suborder still gives the nominal benchmark count readings with failure bound <4.27×10⁻⁶ at L=10¹² using H in the same variance calculation for the tag windows and interval pairs. The image clock shifts by less than 5% in every case. The arm shifts by more than 5% in the latter two. This changes the physical interpretation of sampled endpoints and does not assume the transformed trajectory is inertial. Even with perfect visibility, common dilation of all sites and all preparations preserves the order exactly and changes absolute durations and lengths.

**Scope.** Duration and midpoint distance ratios are count based. The chart, geometric preparation, motion interpretation and monitor standard remain external. A fundamental metric is compatible. Nine Lean theorems use Mathlib v4.19.0. The first build needed explicit pointwise integrability types and a polynomial normalization. The geometric count law, selection procedure and conformal coupling are analytical outside Lean. The benchmark interval propagation in check.py adapts LAW-0220's reader. Run bash replay.sh in the parent environment.
