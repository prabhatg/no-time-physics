# Replacing the hidden lift labels by empty intervals

[Protocol](plan.md) · [Binned challenge](bins.md) · [Witness extension](pilot.md) · [Lean](Covers.lean) · [Code](check.py) · [Output](check.log) · [Replay](replay.sh)

**Result.** The [LAW-0219 mixing order](../../LAW-0219/order.md) admits an alternative two-leg transmitter. Select consecutive null events and reweight **all** noncollinear turns by their mean density at the measured squared chord. This removes the height, saturation and unit-product labels from the instrument. The long-window quadratic noise exponent and short-window cubic frequency cost survive. Exact continuum response still uses an external chord, a calibrated ensemble density and path memory. A finite table and a much more expensive order-witness alternative are given below.

## Instrument

Use the earlier profile w. Heights in [1,2] always survive and heights in (2,H] survive independently with probability κ/b⁴, where H=2^(n+2), ℓ=2/H, κ=1/[(n+1) ln 2], Z=19/4. The laboratory receives all retained events in a causally convex bounded region, without their lattice labels. For a comparable pair accept a leg exactly when its open order interval is empty and it is null. This chooses at most one neighbor on each directed null ray. The gap between zero and any positive squared separation is at least 2/H² by integer pairing. [Covers.nullBit](Covers.lean) and [Z3](check.log) show that absolute squared-interval error strictly below 1/H² suffices to decide the null bit. Equality allows ambiguity.

Use the endpoint chord A of two such legs to select ℓ<A≤1/2. On a launch store the source identity in the first message. Apply the net two-step weight below at reception, compensating any separately chosen single-step gain. Depth and direction probes are part of the laboratory test. Availability of all relevant candidates and comparabilities, and sufficient work to handle them, are assumptions. No fixed number of total messages per unbounded experiment is asserted.

## Exact calibration without selected lift labels

**A, analytical.** Condition on a typical middle site, of height b in the proof only. Use the [primitive shear representation](../../LAW-0217/reader/README.md). A ray with primitive vector U has candidates at displacement U/t, with effective height t=u+jb/m, m≥1, gcd(m,j)=1, lift height mt and u uniform on [0,b). This also applies to a reversed incoming ray. Let q_b(t)dt be the probability of a surviving nearest neighbor there for this ray. An explicit formula is to sum over m with 1≤mt≤H. For each m use the unique j with u=t−jb/m∈[0,b), discard noncoprime pairs, and multiply w(mt)/b by the product of 1−w(m't') for all admissible competitors t'>t at the same u. These products are finite since m'≤H/t. Primitivity ensures no ties. Thus

    q_b(t) ≤ S(t)/b,      S(t)=Σ_{m≥1} w(mt).

For distinct directions the two primitive rays have jointly uniform shear phases on a torus and disjoint thinnings, so the densities multiply at fixed b. Let F=2C₀ and ρ(k) be the [corrected primitive pairing law](../../LAW-0219/ratio/README.md). For U·V=k≥1 the transverse density relative to two bare forward null sheets is Fρ(k)δ((U+V)²−2k). Indeed the transverse partner shear has relative density ρ(k) against the pairing delta and the sum-square convention contributes the factor two. The two sheet changes of scale and that delta give the following density for all selected turns against the physical bare sheets.

    D(A)=(F/Z)∫ b³w(b) db Σ_{k≥1}ρ(k)∫ t v q_b(t)q_b(v) δ(A−2k/(tv)) dt dv.

Every sum on a compact chord band is finite since t,v≤H and tv=2k/A. This defines a calibration integral without evaluating millions of lattice directions. Calibration cost can grow rapidly. Take net weight 1/(4π²D(A)). The joint mean on this band is then the product of two massless sheets L=δ₊/(2π), even with arbitrary bounded insertions. One leg uses the constant 1/(2πc), where c=C₀∫b³w(b)db∫ t² q_b(t)dt/Z. These are mean identities rooted at any of the three vertices by stationarity. The massless channel can be multiplied by the previous spectral coefficients.

**P/C, bounds on the analytical calibration.** Retain only the parent low-low-high saturated unit paths for a lower bound. On either saturated leg an intermediate lift must be a positive integer combination of its endpoints. With endpoint heights ≥1 its height is ≥j+k for integers j,k≥1 by [nearest](Covers.lean), and >2 almost surely. Conditional on the original path, the chance of a retained blocker per leg is at most

    κ Σ_{j,k≥1} (j+k)⁻⁴ = κ (ζ(3)−ζ(4)) < .09.

The original density K κ A, K=F(3/2)(15/4)/(4Z), thus keeps at least 82% by [rescue](Covers.lean). Conversely tv≥4 requires at least one effective height ≥2 almost everywhere. Say v≥2, and allow a factor of two. Then S(v)≤κζ(4)/v⁴. Substitute v=2k/(At) with Jacobian v/A. By [jac](Covers.lean) the product tv(v/A)/v⁴ equals A t³/(4k²). Integrating t³ S(t) gives Zζ(4). Consequently

    .82 K κ A ≤ D(A) ≤ C₀ W ζ(4)² [Σρ(k)/k²] κ A,
    W=∫ b w(b)db ≤ 3/2+1/(16 ln 2).

The shear sum is ζ(2) Catalan/[ζ(3) L(3,χ₄)], with L(3,χ₄)=π³/32. [Arb](check.log) bounds D(A)/(κ A) between .25309 and 1.25610. The one-leg lower bound uses the same single blocker estimate, and its upper bound uses ∫ t² S(t)dt=ζ(3)∫ t²w(t)dt. Thus .54370<c<.95740. The checks bound the calibration integral, without evaluating the actual table or equating it to the parent table.

**Controls.** The first opening of the [old unsaturated ray](../../LAW-0217/reader/README.md) at b=3/2,u=3/4 uses m=4, j=−1. The finite enumeration still applies when closer high lifts are absent, with positive probability at finite H. A primitive product k=2 is possible with U=(1,1,0,0), V=(1,−1,0,0), endpoint heights 3/2 and 6. A=4/9 is interior to the gate, with positive density nearby and a positive chance of no blockers. The earlier unit selection drops these paths. Its calibration cannot simply be copied.

## Total second moment for every rooting

**A/P.** Bound the directional degree in one orientation up to depth two at any retained vertex. At effective height ≤2 the spherical packing bound gives at most 512 rays. In a dyadic shell R≤t<2R, R≥2, there are ≤128R² possible directions since primitive depths are ≤4R and distinct primitive products are ≥1. The chord separation of the directions is ≥1/(2√2 R). At fixed m on one ray the number of candidates is ≤2mR because the lift heights differ by b≥1. A union bound gives probability ≤2κζ(3)/R³ per direction. Summing the shells gives a degree mean bounded by D₀=512+768κζ(3)<1200 (allowing a spare factor three on the shell sum) conditional on the unthinned geometry and root survival.

Different rays use independent thinning variables. Conditioning further on a specified selected turn can affect at most two exceptional rays at any participating vertex. Indeed the conditions reveal only the vertices and blockers on the two segments. At either endpoint, every site on the other open segment is timelike separated from it. All other rays are unaffected. By [offdiag](Covers.lean), the second moment of the unexceptional degree is ≤D₀+D₀². Including the exceptional rays gives a uniform conditional second moment M=2(4+D₀+D₀²)<3 million using the sharper numerical D₀ in the log.

At a middle root, Cauchy bounds squared absolute transfer by the product of incoming and outgoing degrees times the sum of squared weights. At a source, apply [multiplicity](Covers.lean) twice, first to the sum over first neighbors and then inside each sum over continuations. Each squared path weight is multiplied by the source degree times its own middle degree. At a destination reverse the argument. Condition path by path as above and apply Cauchy to the two degrees. The result is at most M times the expected sum of squared weights. No independence of the two degrees is assumed.

[Reciprocal](Covers.lean) bounds that diagonal term by the [previous long and short formulas](../../LAW-0219/signal.md) with K replaced by .82K. The peak per turn is ≤1/(4π²·.82K κ ℓ). Thus the long power is O(n²) and the normalized short power O(nQ³), with the same class lower bounds. At n=16 the loose long cap is 9.09×10⁶ and peak ≤154579. This is a conditional implementation of the asymptotic rates. The large constants are real limitations.

## Finite table and a separate order-witness control

**A/P/C.** For long depths [1,2] divide each [L,2L] octave into 64 equal bins of width Δ=L/64. Discard the first and last bins in each octave, a 1/32 continuum loss. For each retained bin calibrate the reciprocal of its mean D, divided by 4π². At exact classification this matches all bin masses and any bounded query constant in A within each bin, at fixed depths, first direction and relative azimuth. Indeed the angle measure is flat in A on this support. Finer angular tests, exact continuously varying phases and the boundary masses are excluded from this statement.

For absolute error e=2^(−2n−24), disagreements at the two edges have total length ≤4e, within the same octave. Their raw density is bounded by 2L times the upper coefficient times κ. The table denominator uses at least L times the lower coefficient times κ. Since the coefficient ratio is below 11 and 2²⁰e≤L, [leak](Covers.lean) and Z3 give error against the open mass below 1% for every retained bin and every unit-bounded binned query, even allowing adversarial errors. At n=1 the bound is .000336, and at n=64 the required absolute precision is 1.76×10⁻⁴⁶ or better. These estimates assume trusted table entries and exact causal comparisons.

**Exploratory removal of the chord input.** In a separately marked independent Poisson stream of known intensity λ, count open-interval witnesses for a preselected comparable pair. Conditional on the base chart this gives N of mean μ=λπ A²/24, exactly zero for a null pair. Use Â=√(24N/(λπ)). Exponential Markov applied to the Poisson generating function bounds either tail at threshold x by exp(−x log(x/μ)+x−μ) in the appropriate direction. The exponent cost is ≥(√x−√μ)² by y log y−y+1≥0 with y=√(x/μ). Handle x=0 by continuity. For up to a million comparisons fixed given the base sample, take λ=720/(πe²). The union failure probability is at most 2×10⁶ exp(−30)<1.88×10⁻⁷ even for intersecting intervals. Apply the cover test to the base order alone. Witness counts require only membership in causal intervals once the streams are prepared.

At n=64 this control consumes about 7.47×10⁹³ witnesses per chart four-volume. The union law is mixing, but the fixed-density budget is lost. Pilot initialization and its independent visibility, chart intensity and the finite query cap are additional inputs. Do not discard oversize lists silently. No unconditional transfer-error guarantee follows for unbounded candidate lists, or for rare large amplitudes on misclassified runs. Duration and length still use externally calibrated chart geometry or the pilot rate. A fundamental metric remains compatible. No finite exact decision from the lone unmarked order has been shown.

Eight Lean theorems use Mathlib 4.19.0. Palm and orbit reductions, thinning and angular disintegration, conditional noise estimates and the probabilistic observation model remain analytical. Initial proof attempts needed better field simplification and explicit second-moment entries in the indicator matrix. No data were collected.
