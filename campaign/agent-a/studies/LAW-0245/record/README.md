# Can a free light return count the cycles it misses?

[Plan](plan.md) · [Alias test](extension.md) · [Energy test](energy.md) · [Evaluator](record.py) · [Log](record.log) · [Lean](Gate.lean)

**One and two consecutive round-trip count streams can recover the dimensionless frequency of a single weak homogeneous mode even beyond the ordinary sampling aliases.** They also predict the changes of an independent local clock. A three-mode rival matches every integer-return count and clock waveform at first order, even with the same total scalar energy and short-distance strength. Relative signs of the initial oscillations matter.

This independent review received the earlier [ratio and echo result](../../LAW-0244/order/README.md) and the request for a dynamical test. I use the [prior free-mirror geometry](../../LAW-0243/arm/free-arm.md) and take the count instrument as hypothetical throughout.

## Device and what is supplied

In light units use a Jordan metric a²(η)(−dη²+d𝐱²), a=1+ε cos(ωη+φ). A homogeneous massive free mode gives this form over a short interval neglecting gradients, expansion and stress backreaction of order ε². The signed ε includes the universal scalar coupling. Comoving mirrors at 0 and L follow geodesics since spatial derivatives vanish. Emit one pulse and return it immediately at each encounter. Use a local counter for the return number j. The hidden conformal separation of returns is 2L. Neither L nor η is available to the decoder. Assume negligible reflection latency, recoil, loss and distortion. A constant reflection latency changes the interval. A changing latency can itself synthesize a waveform.

At each return read two independently prepared ideal point oscillators. For each, action ∫[(dq/dτ)²−Ω²q²]dτ/2 implies q=Q cos(Ωτ+θ) with proper phase advance Ω∫a dη. A two-level clock with constant proper gap ℏΩ gives the same phase transfer. The exchange and readout laws are physical inputs. Each uses a separate preparation and stored crossing count. Their arbitrary initial phases cancel in unwrapped increments. Count only positive-going crossings and each gate differs by <1 cycle from ideal. The difference between successive gates has an error <2 cycles. Co-located clock ratios stay constant, while each individual clock's gate reading changes. Common clock drift evades this check.

For each pair of return events count retained records causally between them. Assume a homogeneous Poisson process in proper four-volume of constant intensity λ, with accessible precedence and complete retention. The observer needs endpoint identifiers and interval cardinalities. Reading, delivering and storing all those tags costs resources. There is no demonstrated physical sensor for these counts. Null propagation, spatial dimension, oscillator action and the sampling law are supplied. Arbitrary relabeling of an unchanged causal order with the same marks leaves the estimator unchanged.

## Inversion without an external sampling clock

Let x=ωL and use the interval from return j through j+n. The unperturbed diamond mean is μ n⁴ with μ=λπ(2L)⁴/24. Its spatial slices have radius nL(1−|v|) at conformal offset nLv from the midpoint. Integrating a⁴ gives the count and integrating a gives the proper duration,

    E C(j,n)/(μ n⁴) = 1 + 4ε H(nx) cos(φ+(2j+n)x) + O(ε²),
    τ(j,n)/(2nL) = 1 + ε sinc(nx) cos(φ+(2j+n)x),
    H(t) = 4 ∫₀¹ (1−v)³ cos(tv) dv = 12(t²−2+2cos t)/t⁴.

The duration expression holds exactly for the prescribed a. Here sinc t=sin(t)/t. H is positive since |2 sin(t/2)|<|t| away from zero and H(0)=1. Let U and V be adjacent-j differences of the one-return mean and of the two-return mean divided by 16. Define Wⱼ=(Uⱼ+Uⱼ₊₁)/2. At linear order,

    Uⱼ + Uⱼ₊₂ = 2 cos(2x) Uⱼ₊₁,
    Vⱼ/Wⱼ = H(2x)/(H(x) cos x).

Use any nonzero denominators or a fit over multiple gates. Recover cos x by the signed square root of (1+cos(2x))/2, with sign from V/W. The operational ratio K=4 cos x V/W then gives

    K = 1+(1−cos x)²/(x²−2(1−cos x)),
    x² = 2(1−cos x)+(1−cos x)²/(K−1).

The inferred x is positive. The inferred positive x also determines sin x, including its sign. The count-normalized change Uⱼ/(4μ) times sinc(x)/H(x) predicts the clock's adjacent change in units of its flat reading. One may divide each stream by its own sample mean instead of using its flat normalization at first order. The decoder should select the count-only hypothesis before reading the reserved clock stream. The code checks ideal unwrapped phase for any Ω and compares with direct integration, with no simulated detection success implied.

The n=1,2 decoder fails when sin x or cos x vanishes or the signal is unresolved. At π every gate of fixed n has the same mean. At π/2 consecutive one-return differences cancel in W although the sliding two-return signal can alternate. An initial implementation erroneously expected flat two-return readings at that node and omitted a factor cos x when computing K. The reported tests include both corrections. All five linear tests at phase .37 recover x and normalized clock differences within 10⁻⁷. The exact a⁴ test exposes bias. At x=2π+.7 the recovered value changes from 6.98319 to 6.99830 when ε=10⁻⁴. K−1 is only .001145 there. No uniform error guarantee follows from the algebraic inverse. A constant scale gives zero differences.

## What multiple modes hide

Consider xᵢ=x+2πkᵢ>0 with a common initial phase up to signs. Write the conformal perturbation as ε times a sum with signed coefficients Aᵢ. Set qᵢ=1/xᵢ and q=1/x. At every integer j,n the trigonometric factors match. Thus it suffices that

    Σ Aᵢ qᵢ=q,     Σ Aᵢ qᵢ²=q²,     Σ Aᵢ qᵢ⁴=q⁴.

The first moment matches both clock increments, and the other two match the diamond transfer at **all** integer n. Even the overlap covariances of these Poisson counts match at first order. Every intersection of such diamonds is empty or another diamond with gate endpoints, so inclusion and exclusion give the same means for their disjoint pieces at that order. This conclusion concerns these count and oscillator records, not every internal order statistic. Nonlinear corrections break the construction. For the first higher-alias test the change in the first fractional count is approximately 229 ε² for the prescribed waveform. Second-order metric dynamics would also matter at this order.

If the Aᵢ are nonnegative the rival is impossible. The three equalities imply

    Σ Aᵢ qᵢ(qᵢ−q)²(qᵢ+2q)=0.

Every term with Aᵢ>0 therefore requires qᵢ=q. Lean checks the finite-sum argument. Positive scalar energy alone does not imply equal signs of the coherently prepared oscillations. Two preliminary signed rivals match the readings to <10⁻⁸ through n=9. For equal coupling per mode they spend 655 and 801 times the reference oscillator energy. A half arm distinguishes the first through counts. Even shifts in k defeat the half arm too. Any finite list of rational arm ratios permits common alias shifts by multiples of the common denominator.

## Matching energy and the summed source coupling

For a stronger control take x=.7+6π and frequencies .7, .7+2π, .7+4π in the same arm units. Solving the moment system gives amplitudes (.000007518,−.129091,.923702). Use independent canonical fields with universal trace couplings gᵢ=g₀√bᵢ, where Σ bᵢ=1 and g₀ is the one-field coupling. Their total short-distance strength is still 1/3. To produce the conformal signal set field amplitudes to Aᵢ/√bᵢ times the reference. The ratio of homogeneous energy densities is then Σ uᵢ²/bᵢ with uᵢ=|Aᵢ|xᵢ/x. Completing squares gives minimum (Σuᵢ)²=.452846. The choice b≈(.298598,.305739,.395663) makes the ratio one. Direct quadrature through nine returns agrees within 5×10⁻¹⁴ in the normalized linear signals.

This rival spends additional fields and tuned phases. It does not solve the full early-universe problem. It fails on an additional arm of ratio 1/√2, with maximum normalized clock difference .05347 and count difference .23628 in units ε and 4ε respectively. Such a comparison imports a second geometry or an independently estimated ratio. It also fails the [static force experiment](../../LAW-0244/limits/note.md). At one target range the extra acceleration in Newtonian units is 2/(3e)=.245253 versus Σ bᵢ(1+xᵢ/x) exp(−xᵢ/x)/3=.308556 for point sources. This is an ideal control, without finite geometry, screening or instrumental errors. Assigning 5.43 meV to the target would put its lightest rival near .194 meV with range near 1 mm. This construction tests the sufficiency of specified records only. No viability against existing range constraints is claimed.

## Statistical and emergence boundaries

At x=1 scale the [20 meV example](../../LAW-0243/arm/free-arm.md) to 5.43157 meV at fixed full halo density and retention intensity. The scalar amplitude scales as 1/m and the diamond mean as 1/m⁴. This gives |ε|≈7.65×10⁻²⁹ and μ≈.802. Even at a known crest with known baseline, the single-gate Poisson signal divided by its standard deviation is 2.65×10⁻²⁸. A nominal five-standard-deviation scale would require about 2.85×10⁵⁶ expected records in this one-gate design. This estimate does not model an achievable acquisition. At 100 THz and L=36.33 μm the unperturbed count is about 24 clock cycles. A two-cycle worst-case error overwhelms the fractional signal. Nested counts must not be treated as independent. The deterministic calculation assumes ten valid returns per preparation. A lost pulse, missing records or a singular fit is unresolved. With independent per-leg delivery p and otherwise ideal readout, ten round trips complete with probability p²⁰. No wall-clock timeout is available from silence alone.

**Time.** The count-only inverse gives 2x radians per echo and a prediction for changes of oscillator readings. It gives no absolute seconds. **Distance.** The same x equals L in units of a reduced wavelength only after assuming the propagation and dispersion laws. The orbit and clock alone cannot determine an independent metric length. Replacing a by a positive function times a, dividing the mark density by its fourth power and both clock rates by the same function preserves the observations in this comoving experiment. That rival changes the rate laws. A fundamental metric with identical record statistics remains possible even if the single-mode test succeeds.

Run `bash replay.sh` or `bash replay.sh --skip-lean`. Eleven Lean checks cover recurrence, inversion, positivity and calibration algebra. Z3 supplies seven exclusions and two witnesses. The integrals, dynamics and statistical argument are analytic, with numerical quadrature and finite tests in the log.
