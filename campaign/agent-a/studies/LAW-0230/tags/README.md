# Can the observer select the right pulse without a supplied sampling time?

[Plan](plan.md) · [Noise design](noise.md) · [Independent offsets](extension.md) · [Arb and Z3](check.py) · [All cases](check.log)

A count-triggered instrument can select the [LAW-0229 pulse window](../../LAW-0229/action.md) with finite registers in an ideal sampling model. In a deliberately restrictive physical implementation the labels alone cost more energy than the illustrative 100-unit allowance. The weakness is serious. A change of count density can reverse the apparent sign.

## Clock from arrivals

Use the same flat 3+1 panel and uniform Poisson sampling. Mark the start and end of the drive on an inertial observer. The observer can read the increasing integer C of all events above the start and below the current point on the detector line. This requires the causal past to be accessible with no missing messages. One ideal implementation has each eligible event send exactly one mark to the detector along a null ray as soon as it occurs. Its arrival coincides with entry into the past. This assumes transparent propagation, adequate aperture, distinguishable events and unlimited throughput. We do not derive the drive's stop, count service or their stress.

Let R be C at switch-off. For N midpoints xᵢ=(2i+1)/N−1, i=0,…,N−1, set uᵢ=3+.25xᵢ in the evaluator's units of a two-unit drive. Trigger as soon as

    C ≥ ceil(R (uᵢ/2)⁴).

The ratio uᵢ/2 is a rational constant. The rule needs no clock value at sampling. It encodes the window relative to the observed drive duration. It cannot discover which window was intended without a protocol. Any order of simultaneous deliveries gives the same threshold crossing instant.

The evaluator uses E C(t)=λ(t/2)⁴. For m preparations reserve B=m(2N+1)+2 count checks, including a shared spatial calibration. Put

    ε=√(3 log(80B)/λ),    r=(1+ε)/(1−ε),    b=(1+10⁻¹²)r^(1/4).

Check C at the stop and at both fixed endpoints uᵢ/b, b uᵢ for each prospective trigger. All means are at least λ. Poisson Chernoff and a union bound give simultaneous relative errors ≤ε with failure ≤.025. On this event C(uᵢ/b)<R(uᵢ/2)⁴<C(b uᵢ), including the effect of integer rounding. No fixed-time Poisson likelihood is applied at a random stopping time. Every sample follows switch-off and time error is ≤3.25(b−1). The temporal count is below 8λ through the last bracket. For λ=10¹² a 43-bit counter suffices, plus a saved stop count, threshold arithmetic and control registers. Saturation, zero stop and inconsistent labels flag an unresolved preparation. This bounds register size, with no bound on the energy of handling trillions of messages.

## Independent chord

Use one spatial period d=4π for k=.5 along a transverse axis in a separate preparation. Allow each marked crest to move by up to w=.001 from its nominal center on the same time slice. The observer receives the identity of the adjacent crests. The evaluator puts their common tip on the axis of symmetry with tip-to-slice time √(d²+d²/4), making each unperturbed arm duration d. The observer does not need this last time. The design assumes knowledge of simultaneity in the detector rest frame. A null waist chord would instead need a condition matching its phase to that frame.

Read L on one arm and J on the common past above the tip. Use R of the first preparation for the time unit. From the [equal-arm inverse](../../LAW-0229/ranging/README.md) set

    H(z)=z²(3−z)/(1+z),    g(z)=(1−z)/√z,
    d̂=2(L/R)^(1/4) g(H⁻¹(J/L)),    k̂=2π/d̂.

No wave speed enters this rule. To allow independent offsets, sandwich the common past between the past intersections for the extreme centered chords d±2w. At every spatial point the greatest distance to either crest is monotone under inclusion of the segment between crests. This proves the sandwich without assuming that the perturbed arms stay equal. Extreme arm durations are ℓ∓=√(5d²/4−(d±2w)²/4). With h(q)=H(g⁻¹(q)), the ratio of expected J to expected L lies between

    h((d+2w)/ℓ₋)(ℓ₋/ℓ₊)⁴   and   h((d−2w)/ℓ₊)(ℓ₊/ℓ₋)⁴.

Widen by factors 1/r and r, use the decreasing inverse chord and widen arm estimates by r^(±1/4). The [calculation](check.py) brackets H⁻¹ by Arb bisection. At λ=10¹² each spatial count fits 51 bits on the coverage event. Missing a crest gives a factor-two wavelength ambiguity, and reversing spatial orientation leaves |k| unchanged. A density change between temporal and spatial preparations invalidates their common unit.

## Actual delayed pulse and detector

Use the parent's atom, s≈13.29103908, W≈114.54140036, coupling √s, drive sin⁴(πt/2) on [0,2]. At k=.5 put ω=√(s+k²),

    F=3π⁴ sin ω/[ω(ω²−π²)(ω²−4π²)],    Y=√s W F/ω,
    M(t)=−Y sin[ω(t−1)].

The envelope Y≈48.51057 gives |M′|≤178.51. For q=ω/4 the exact weighted mixed target after integration by parts is

    −s M(3) × 15[(3−q²) sin q−3q cos q]/q⁵ = 534.049998…

Integrate the polynomial window against the sinusoid to obtain this expression. The midpoint weights for a uniform pick of i are

    Dᵢ(k)=(15/8)[16(12xᵢ²−4)+k²(1−xᵢ²)²].

Estimate with the average of Dᵢ(k̂)M at the triggered points. Bound deterministic error by adding exact midpoint bias from the ideal model, mean |Dᵢ(k)| times Yω times total time error, and Y times the mean of (15/8)(1−xᵢ²)² times the absolute squared-wave-number error. The k error is an error in the filter coefficient on the actual .5 pulse, without changing the launched mode. A different physical drive requires a new test.

For noisy trials select one uniform midpoint independently of the arrival stream in each fresh preparation. Conditional on detection the calibrated sign mean is M/Y, with detection probability .8 independent of sign. Score silence zero. Multiply by Y Dᵢ(k̂)/.8. On the geometry event |Dᵢ(k̂)|≤241. Conditional on the entire set of potential trigger times and the spatial calibration, independent selection and detector noise give an additional Hoeffding radius (241Y/.8)√(2 log(80)/m) at failure .025. Assume potential trigger paths are unaffected by measurement choice. Charge up to .0001 further uncompensated sampling latency. The forecast is per tested design at ≥95% joint coverage over all attempted preparations, with no postselection. For noiseless evaluation all nodes are read without backreaction.

| N=512, stop mean | Attempts | Trigger time error | k relative error | Total relative error with latency and signs |
|---:|---:|---:|---:|---:|
| 10⁹ | 10⁹ | .000504 | .1060% | 2.124% |
| 10¹² | 10⁵ | .00001345 | .0481% | 25.971% |
| 10¹² | 10⁹ | .00001594 | .04834% | .6170% |
| 10¹⁵ | 10⁹ | .000000504 | .04651% | .5694% |

At λ=10¹² and m=10⁹ the no-latency geometric and quadrature error is ≤.05262%. Reversing the calibrated response negates the prediction. An orthogonal mode gives zero. With trusted gains and correct geometry these intervals are well separated. Arbitrary additive signal or unobserved sign conventions defeat this interpretation.

For independent count pairs of means λ and λv⁴ the profiled timing information is 16λv²/(1+v⁴). For the cumulative process use independent increments instead. Conditional on R and a fixed threshold n>R, λ[(T/2)⁴−1] at the trigger has a gamma distribution of shape n−R. This counts arrivals from the stop onward. The information on λ from the ideal trigger time given R is (n−R)/λ², but the observer has no independent T to use that information. For equal arms J conditional on L is binomial with information L H′²/[H(1−H)] in z. A regular interior sign mean μ contributes .8(∂μ)²/(1−μ²) per shot on the parameter being tested. Unknown multiplicative gain is degenerate with mode orientation amplitude.

## Calibration and physical failures

* Double the Poisson intensity only for events whose first possible arrival on the central line is after the stop. The count after switch-off now has mean λ[1+2((t/2)⁴−1)]. The count-only trigger reads identical integers in sequence and fires at limiting time [(uᵢ⁴+16)/2]^(1/4). At 512 nodes the intended +534.05 becomes **−99.47**. Resolving more of the causal order or an independent density calibration could expose this rival. A plain .5 unreported latency gives +135.50. Neither error goes away with increased counts.
* Scale lengths and times together by two, divide Poisson density by 16, and halve k and all frequencies. The order and dimensionless phase records are invariant. Spatial and temporal labels recover ratios. A fundamental metric with identical records survives.
* For [compact null tags](../../LAW-0229/width/README.md) take a transverse amplitude cos(πx/(2w))/√w on |x|≤w at the marking plane. A freely propagating massless carrier with fixed longitudinal P⁺ has mean energy at least (P⁺+π²/(8w²P⁺))/√2 ≥π/(2w) by the transverse kinetic moment. Confine just one transverse direction and neglect all other costs. Two such markers at w=.001 cost at least **3141.59** in model energy units. The spatial readout above grants the simultaneous marks even though their preparation fails this budget.
* Consider also an isolated autonomous timing device with time-independent Hamiltonian bounded below, in units ℏ=1. For a pure state or purification with mean excitation E, |1−⟨exp(−iHΔ)⟩|≤EΔ by spectral averaging after subtracting the ground energy. If a readable binary mark distinguishes the same device at times separated by Δ=.0002 with each error ≤.05, the purified overlap is ≤2√(.95×.05) by splitting into the two measurement outcomes and using Cauchy–Schwarz. Thus E≥2820.55, or 5000 for exact orthogonality. This is a separate screen for a sharp readable transition. A statistical estimate over many preparations need not require such a transition. A driven clock must account for its drive to use this bound. Do not add these bounds if they constrain the same resources.

Both specified physical implementations fail the illustrative 100-unit ceiling. No universal minimum energy for all timing and ruler designs follows. Even with a larger budget, delays, emission recoil, control and reset, causal transmission and the tags' own gravitational stress still need a complete model.
