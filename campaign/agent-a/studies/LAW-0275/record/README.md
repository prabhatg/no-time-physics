# Same cone records, different duration or length

**Independent kinematic challenge.** Keep the density fixed and grant all three cones' joint overlap counts and sign statistics. One rival changes the clock by about .4% while fixing the ruler. Another changes the ruler by 2.49% at fixed duration. The argument even works when the entire distribution is supplied without sampling error.

[Protocol](plan.md) · [Exact calculation](twins.py) · [Results](twins.log) · [Lean](Cone.lean) · [Axioms](Cone.log)

[LAW-0169](../../LAW-0169/README.md) used supplied geometries for chain and ruler estimators and a density scaling ambiguity. [LAW-0170](../../LAW-0170/README.md) analysed conserved noise and apparatus responses. Here the density and all event coordinates stay fixed. The counterexamples alter the history of the metric without prescribing equations of motion. They need not be expanding, satisfy energy conditions or solve the parent Friedmann dynamics.

## What the observer receives

Use spatially flat FLRW with conformal factor a(η), signature (−,+,+,+), c=1 and finite starting slice η=0. The observer receives the membership pattern in three past cones of each recorded element, including its independent fair ±1 mark. Events are A=(.5,0), B=(1,0), C=(1,1), suppressing two zero spatial coordinates. Their occurrence, spatial placement, orientation and the start surface are given. Do not supply internal order, redshift, local volume densities, dynamics or the two target measurements. Take a Poisson process of unit intensity per proper four-volume. A joint law is idealized ensemble information, not a precision claim about one realization.

The cone volume at conformal time b is

    V(b)=(4π/3) ∫₀ᵇ a(η)⁴ (b−η)³ dη.

A lies in B's past, so their cone intersection is A's cone. For η>.5 the cones of B and C are disjoint because their radii sum to less than 1. Fix a=1 up to .5, then let a⁴=1+p(s) for s=2η−1. Keeping the cubic moment ∫₀¹ p(s)(1−s)³ ds identical therefore keeps every Venn cell volume fixed. With volumes a₀,b₀,c₀ and intersections u=BC, v=AC, the five possible nonzero cells have volumes v, a₀−v, u−v, b₀−a₀−u+v and c₀−u. Z3 checks this accounting. Counts in the cells are independent Poisson variables and assigning marks then gives identical joint record laws, including all normalized correlations and sign thresholds, by Poisson sampling. Tangencies have zero measure. The complete partial order of the sampled elements would be a stronger measurement.

## Two different inversions fail

**Duration at fixed length.** Compare p=0 to

    p=35 s³(1−s)³(11s−4)/22.

The cubic moment vanishes and p(1)=0. The proper BC length a(1) stays one. The comoving proper AB duration divided by the flat reference .5 is ∫₀¹ (1+p)^(1/4) ds. Lean proves the envelope 1+p/4−p² ≤ (1+p)^(1/4) ≤ 1+p/4 via substitution for any nonnegative real fourth root. Exact polynomial integration gives ∫(p/4−p²)=33511/9966528>0. For a tighter bound use the second derivative of the fourth root, −3(1+p)^(−7/4)/16. Taylor's theorem and |p|≤1/2 give a relative increase between .3977% and .4220% with Arb endpoint arithmetic.

**Length at fixed duration.** Compare p=q(s) and p=q(1−|2s−1|) for

    q=−s³(936s²−1785s+820)/280.

The fold samples the same distribution of q under uniform ds, by substitution on its two halves. Proper durations are therefore identical. The cubic moments also agree exactly. But q(1)=29/280 and q(0)=0, giving a relative length increase (309/280)^(1/4)−1≈2.494394% for the unfolded history. This is the simultaneous physical slice length, with no operational radar construction assumed. All scale factors are positive and C² at the joins by the endpoint jets and q′(1)=0. The code expands each polynomial in the Bernstein basis, whose nonnegative basis functions sum to one, to certify |p|≤1/2.

## Held-out observation and second rival

At D=(7/8,0), use a fresh marginal count. The predicted changes in mean relative to the flat mean are −.000112454 and +.000305573 respectively. At unit density a midpoint threshold on the average of independent repeated counts has worst-case error at most .05 if repetitions exceed 80 max(μ₁,μ₂)/(μ₁−μ₂)² by Chebyshev. This sufficient cost is about 10.31 billion and 1.40 billion trials, respectively, decreasing inversely with intensity. Shared cosmic histories do not provide independent repetitions. Additional clocks, missing-record detection, comparisons in a common future and memory reset are unpriced. No physical data were collected.

**Exploratory attack after scoring.** Allow one extra polynomial coefficient per perturbation and require the D moment too. The resulting exact polynomials in the log retain a clock shift of .112–.116% or a ruler shift of 1.3568%. Since A is nested in D in B and D's overlap with C also lies before .5, the entire four-event record law agrees. Conversely a continuum of exact V(b) differentiated four times gives 8πa(b)⁴. That reconstruction assumes calibrated conformal event labels and degree-four differentiation, a much stronger instrument.

These witnesses block a universal kinematic inversion from the specified records. Fundamental metrics realize those records directly. Restricting the dynamics, reading causal links inside the cones, or measuring independent expansion and clock histories could distinguish them.
