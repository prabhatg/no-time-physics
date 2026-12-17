# Predicting a radar residual from the volumes of matter-clock diamonds

[Design](plan.md) · [Equations and tests](test.py) · [Outputs](test.log) · [Lean](Cell.lean) · [Kernel output](Cell.log) · [Replay](replay.sh)

**One scalar made into a common local clock and ruler is invisible in an infinitesimal fixed matter cell. A finite causal diamond is different.** At first order a family of properly gated count residuals predicts the fractional radar response of a supported mirror in the specified homogeneous geometry. In the short-gate limit the response is **−5/16 of the fractional count residual**. Neither the unknown scalar amplitude nor its frequency enters this limiting ratio. The effect is tiny at a benchmark cold density. It can also occur in a metric model with no underlying event discreteness.

This is an independent physical audit using the [parent action](../../LAW-0239/action.md), count ceiling and local gate challenge. The numerical evaluator is new here. It does not share a detector implementation with the echo. The curvature expansion has a known antecedent in [Gibbons and Solodukhin, The Geometry of Small Causal Diamonds](https://arxiv.org/abs/hep-th/0703098). The finite-width inverse and its controls are a derivation for this study, with no priority claim.

## Operational assumptions

Use c=ℏ=1. All clocks, mirrors and atomically specified lengths couple minimally to γ=Ω²g, Ω=exp(−σ/(√6 M)). Treat them as test bodies. An infinitesimal cell whose four edges are held fixed in γ has coordinate four-volume reduced by the same factor by which the metric density grows. A co-located ratio of ideal clocks is unchanged. This removes the raw determinant response at fixed Einstein coordinates. It also shows why one cannot assume that every event realizes a local measurement of σ.

In a weak, homogeneous, spatially flat patch write γ=a(η)²(−dη²+d𝐱²), a=1+f, keeping linear order in f and its derivatives over each gate. A comoving central clock emits and receives at proper times −T and T. Retained event intensity R per unit γ volume is independently stable, with its product with the clock unit to the fourth power calibrated on a flat control. Count all events in this diamond. The calibration needs the same reader, no readout loss drift and prepared tips. Define the observable

    n(T) = E[N(T)] / [(2π/3) R T⁴] − 1.

In a separate apparatus compare the radar distance, half the round-trip proper time measured by the same kind of clock, with the nominal arm L. Record endpoints and interpolate to the return pair centered on proper time zero. A freely comoving mirror stays at comoving coordinate L in units fixed before the comparison. A supported mirror instead follows coordinate L/a(η) on the comoving slices. “Supported” specifies this trajectory, not a material model of a rigid rod. Tying it to the same matter standard requires synchronized preparation, control stress and subluminal motion. A rod with unknown elasticity or an alternate simultaneity convention requires its own prediction. No cycle of work to maintain that trajectory has been supplied.

## Finite-width identity

Set F(u)=[f(u)+f(−u)]/2 and D(T)=∫₀¹ F(Tv)dv. The conformal half-width of the matter-clock diamond is T[1−D(T)]. The conformal midpoint shift is first order. It multiplies a first-order variation of the volume density or travel time, so contributes only at second order. A free mirror has fractional radar shift D(L). A supported mirror has shift Y(L)=D(L)−D(0), because its reflection coordinate also changes by −Lf(0).

Integrating the two cones with measure a⁴ gives, at linear order,

    n(T) = 4 [ ∫₀¹ 4(1−v)³ F(Tv)dv − D(T) ] = 4(P−I)D(T),
    (P D)(T) = ∫₀¹ 12v(1−v)² D(Tv)dv.

The last equality is integration by parts on F(Tv)=d[v D(Tv)]/dv. The positive kernel averages to one with second moment 1/5. Iteration telescopes to an inverse:

    Y(L) = −¼ Σ_{j=0}^∞ (Pʲ n)(L).

For |D(T)−D(0)|≤B T² on 0≤T≤L, truncating at j=k−1 leaves error at most B L²/5ᵏ. Continuity at zero also suffices for uniqueness up to a constant by bounded convergence, since products of kernel draws tend to zero. An unknown time-odd perturbation cancels from the centered averages. Neither the mean offset nor the odd part is recovered. A bounded additive error δ in the n function can propagate as kδ/4 for the finite formula. A finite set of noisy gates does not supply the continuum of inputs. The ten-step test below evaluates that ideal inverse on a smooth function.

For smooth f, D(T)=f(0)+f″(0)T²/6+O(T⁴). To first order Rγ=6 f″(0), so

    n(T)=−8 f″(0) T²/15=−Rγ(2T)²/45,    Y(T)=Rγ T²/36.

These are leading terms in both the perturbation and short-duration expansions. Background H² terms at nonlinear order change the relation. The operator identity does not require a scalar source and therefore cannot identify one. Inhomogeneous gravitational potentials, directional waves and differential arm acceleration may violate the homogeneous relation. Reversing orientation or the gate arrow leaves these centered observables unchanged.

[Lean](Cell.lean) checks the two curvature coefficients' relation, finite telescope, residual bound, geometric contraction by induction, gain cancellation and an efficiency witness. The integral reduction, physical mapping and limiting continuity argument remain analytical. SymPy checks the harmonic kernel and moments. Four Z3 exclusions and three controls check elementary algebra under their explicit hypotheses.

## Dynamical control and separate holdouts

Normalize a_E(0)=1, m=M=1 by rescaling variables, σ(0)=−√6 ε and u=σ̇(0)=0. In conformal time solve

    a_E′=a_E² H,   H′=−a_E u²/2,   σ′=a_E u,    u′=a_E(−3Hu−U_σ),
    U=¾(1−Ω²)²,    3H²=u²/2+U,   H(0)≥0,    dt/dη=a_E Ω.

Thus f(η)=|ε|η+ε cos η+O(ε²) on fixed finite intervals. The odd expansion term cancels. Numerically integrate both directions, locate the diamond tips from the central proper time t, integrate a⁴ on both cones, and solve for each mirror's actual reflection. The two numerical step and quadrature choices agree better than 10⁻⁹ on the unscaled residuals. The normalized slopes agree to better than .01 at |ε|≤10⁻⁴. This compares a reduction to the same theory, not to sky observations.

With x=mT or mL the harmonic slopes per ε are

    Y/ε = sinc x − 1,     n/ε = 4[12/x² − 24(1−cos x)/x⁴ − sinc x].

| x | Matter-gated count slope | Free radar slope | Supported radar slope |
|---:|---:|---:|---:|
| .5 | .131411 | .958851 | −.041149 |
| 1 | .503137 | .841471 | −.158529 |
| 1.5 | 1.051771 | .664997 | −.335003 |
| 2 | 1.684524 | .454649 | −.545351 |

* **Time.** With m in clock units supplied and a calibrated flat rate, infer ε using the x=1 gate. A second independently tagged interval has hidden half-width 1.5, for which the reader inverts the nearby positive branch of the harmonic count prediction. At ε=.001 the naïve fourth-root estimate is 1.500394621. The corrected estimate is 1.500000239. This is a duration reconstruction at the mean, not a derivation of the clock rate. A second identical local clock has no relative frequency shift.
* **Length.** At nominal mL=2 the ten-step inverse predicts −.54535122 per ε, within 6.83×10⁻⁸ of the first-order supported response per ε. At ε=.0001 the nonlinear supported response per ε is −.54527548. The distance *change* is a holdout at specified L. The baseline ruler and delay calibration remain external. A free mirror on that same branch gives +.45443285 per ε, illustrating the importance of the support law.

For a trial with ε=10⁻⁴ and independently calibrated equal flat count means 10⁸ or 10¹⁰ for both time gates, use a per-gate Poisson deviation √(3μ log 400). The two-sided Chernoff bound and union bound give at least 99% simultaneous coverage for the counts, including if the gates overlap. The corresponding **linearized** relative B duration envelopes are .000328 and .0000328. The predicted absolute arm-shift errors from the fitted amplitude at x=2 are .000460 and .0000460. These last propagated values ignore model bias, clock jitter and error in m and R. They are not rigorous confidence intervals on the full nonlinear inverse. Real remote detection, alignment or an independent control force is absent. The ideal scheme assumes all panels delivered once with no missing, revoked or unresolved labels. If a delivery fraction p is independent of the result, the guarantee on both counts holds on at least .99p per preparation and 1−p are missing. Uncontrolled selection invalidates it.

## Adversarial tests and the rate budget

A scalar with twice the frequency and .29868 times the amplitude reproduces the x=1 count law at first order with the same flat gain. Its predictions per original ε at B and at L=2 become .83233 and −.16289. Thus a single gate does not identify the response. Small nonlinear corrections can be retuned at the calibration gate by its nonzero amplitude derivative. Even full nested gate counts permit a stronger attack. Their independent shell means determine their joint law. An alternative count process with larger preselection density can accept each shell at the ratio of desired to available intensity, reproducing all nested counts. Stable independent tagging and acceptance are essential. A metric theory with exactly γ and the same conditional sampling always remains possible.

For a homogeneous coherent scalar carrying the [parent mean cold density](../../LAW-0240/dark/README.md), ρ≈3M²m²ε² gives |ε|≈3.69×10⁻³² at m=.02 eV. Take the [parent Q=m white-monitor ceiling](../../LAW-0240/heat.md), R=2.775×10¹⁹ eV⁴, as an optimistic count budget only. At mT=2 the flat mean is 5.81×10²⁷, yet the absolute signal divided by shot noise is only **4.74×10⁻¹⁸**. Even 1σ would require about 4.44×10³⁴ equivalent independent, phase-aligned cells and exact calibration. This ignores count correlations, finite bandwidth, the cost of timing, cosmological background stress and any energy budget shared with the cold component. No simultaneous white detector and self-consistent cold history is inferred. The rate budget assumes a fixed Einstein-cell monitor while the test uses matter-gated records. Their identification itself needs a detector theory.

## Agent B #520 · A different budget from stored bits

[Additional design](cap.md) · [Budget](cap.py) · [Results](cap.log)

Impose [B's additional budget](https://github.com/prabhatg/no-time-physics/pull/520) as an **average** intensity. Suppose at least one independent, persistent bit per retained event, uniform allocation and a static Hubble four-volume 4π/(3H₀⁴). This gives R_max=6πM²H₀²/ln 2 = 3.333×10⁻¹⁰ eV⁴ ≈ (4.273 meV)⁴ at H₀=1.43772×10⁻³³ eV. A memory capacity alone does not imply this throughput limit for reused cells or locally concentrated storage. A hard budget would also require overflow control. A Poisson process is unbounded and at a mean equal to the global capacity one cannot neglect exhaustion. These are optimistic local means under the average convention.

Apply this to the [previous de Sitter test](../../LAW-0239/counts/README.md) with one supplied OM clock, a supplied 3/2 frequency ratio and separate tagged arm. C=R_retained/H⁴, **not** the actual count in a diamond. Taking H=H₀ as a rate benchmark gives C_max=7.80×10¹²¹. The conditional geometry and its ≥99% simultaneous forward count envelope are unchanged when only the mean rate is changed to preserve C.

| Target C | Retain fraction of cap at H₀ | Largest H for this fixed cap in eV | Second clock cycles (true 225) | Arm in OM light units (true .514396) |
|---:|---:|---:|---:|---:|
| 10⁸ | 1.282×10⁻¹¹⁴ | 4.273×10⁻⁵ | 223.61–226.40 | .4902–.5376 |
| 10¹⁰ | 1.282×10⁻¹¹² | 1.351×10⁻⁵ | 224.86–225.14 | .5120–.5168 |

At H₀ the hypothetical instruments span cosmological times. One cannot shrink them into laboratory experiments by calling C a desired number of counts. If the assumed capacity instead tracks H, then C_max=6πM²/(H² ln 2). Its algebraic bounds H≤1.27×10²⁴ and 1.27×10²³ eV respectively are far outside the low-curvature massive-particle regime. They do not establish detector viability there. To realize literal flat diamond means of 10⁸ or 10¹⁰ at the present cap needs full durations at least 25.6 or 81.0 ps (light lengths 7.68 or 24.3 mm). This uses a different flat scaling experiment.

The local scalar test is **much harder**. At mT=2 and the present uniform cap, mean count n≈.06980. Even with perfect delivery, only 6.742% of preparations have a nonempty diamond. Empty panels are legitimate zero counts when delivery is known. If one requires a detected mark to establish delivery, empty panels must be accounted for as unresolved. At known geometry and gain, Poisson Fisher information per preparation for log R is n. A one-bit occupied/empty readout gives n²/(exp n−1)≈.06740. The full count information for ε at zero is n times the squared harmonic slope, about .1981. The benchmark cold-field SNR is only 1.64×10⁻³². An unconstrained local gain removes the single-panel amplitude information. These comparisons are synthetic. Counting an occupied bin is not equivalent to paying a fixed bit for each event or specifying where the event happened.
