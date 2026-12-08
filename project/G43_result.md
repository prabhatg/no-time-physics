# G43 · Can a local event read a finite quantum phase reference?
Private checkpoint · 7 December 2026

**A local absorption event can trigger a phase-sensitive reading in this model.** The specimen exchanges an excitation with a finite reference in the same cell. A separate travelling token can write a binary record only at the terminal contact. The first absorption applies the read exchange, consumes the token and latches the specimen outcome. The count reader receives no time or externally selected stop signal. In 229,376 individual quantum-jump trajectories every enabled trial wrote exactly once. Removing the token, severing the path or disabling absorption produced no record.

The reading retains a dependence on how the token travels. For a two-site path with mean arrival time 2.25 and a specimen–reference rate difference of .4, the normalized fringe visibility was **.809028**. Reading at exactly 2.25 instead predicts unit visibility. This difference persists with a reference in a definite number state. The simulator uses a continuous evolution parameter, calibrated rates and a supplied irreversible detector. G43 demonstrates an event-triggered instrument and identifies a barrier to deriving a permanent record from a finite closed Hamiltonian.

## Which phase reference is inside the instrument?

The two interfering alternatives are |ground, n active reference quanta〉 and |excited, n−1 active reference quanta〉. The remaining N−n excitations occupy a spectator reference mode. The total is N in both alternatives, on every trial. We used N=1, 4, 16 and 64. The reference starts either in a number state or an incoherent mixture with n drawn from Bin(N,1/2). A first exchange creates *joint* coherence. Neither source preparation contains an absolute oscillator phase. Tracing out the reference destroys the off-diagonal term in the specimen alone; the final exchange acts on both systems to recover it.

The mixing angle for a block with n active quanta is θₙ=(π/4)√(n/n̄). The two alternatives have phase rates Nω_R and Nω_R+Δ, with Δ=ω_S−ω_R. Increasing every per-excitation frequency by c adds cN to both alternatives. An internal number-conserving contact cannot see that change. Direct finite-time propagation of both complete bare phases, including a common +.37 shift, agreed in terminal currents to 7.00×10⁻¹⁵ absolute. A shift of the specimen alone produced a signed signal; reversing the shift reversed its imaginary quadrature. These rates and the balanced coupling are physical inputs. G43 does not measure an action constant independently of the clock and energy units.

The four primary output settings are fixed relative contact phases on separate preparations. Their orientation is supplied; no continuously running external analyzer oscillator is used. A post-primary follow-up kept both contacts real and identical. Adjusting only the internal reference frequency by a known +.4 gave a second real reading. This distinguished all four preregistered offset labels from finite counts. The follow-up replaces the quarter-cycle contact calibration with an independent reference-energy adjustment.

| Specimen offset | Excited probability, unchanged reference | Excited probability, reference shifted +.4 |
|---:|---:|---:|
| −.4 | .787991 | .597953 |
| 0 | 1.000000 | .787991 |
| +.4 | .787991 | 1.000000 |
| +.8 | .597953 | .787991 |

This check answers a finite-choice question at L=2, J=γ=1 and N=4 in a number state. A single real reading confuses the first and third cases. The nearest two pairs of exact readings were .26875 apart in the Euclidean norm.

## What ends a trial?

A preparation encounter launches one distinguishable trigger excitation into the first port of a chain of L=2, 4 or 6 modes. Adjacent modes exchange it with hopping rate J. The last port and the specimen/reference read contact are assigned to the same physical cell. Only terminal occupation contributes to the loss channels. The two channels record ground or excited after the joint read contact. Their rates add to the local absorption current. No physical controller compares time with a threshold. In trajectory simulation a sampled survival threshold generates the first jump, and the evaluator retains its time to audit the implementation. The reader receives only counts of the two outcomes.

For the two-site, four-excitation number reference at Δ=.4 and zero read phase there were 6,451 excited records among 8,192 individual launches in the trajectory follow-up. The predicted probability was .787991. An independent primary ensemble used 200,000 completed trials per contact phase. The mean delay was 2.25 model time units, but only 19.23% of the latches had fired by evaluator time 1, 82.19% by time 4, and 99.79% by time 12. On a six-site path 1.69% were still pending at time 40. An unanswered trial by a deadline and a ground-state record are different outcomes. When the path is cut, the model predicts silence; it supplies no finite-time notice to a local reader that the trigger will never arrive.

| Four-excitation number reference, Δ=.4 | Local first absorption | Fixed gate at the mean arrival time |
|---|---:|---:|
| Signed cosine quadrature | +.575983 | +.621610 |
| Signed sine quadrature | +.568128 | +.783327 |
| Normalized visibility | .809028 | 1 |
| Excited probability at zero contact phase | .787991 | .810805 |

The fixed-time competitor matches the calibration at zero offset and has the same infinitesimal phase slope there. At Δ=.8 its complex fringe differs by .57690. A different external controller that samples the *whole* correct delay distribution can reproduce the intact bit statistics. Those statistics alone cannot identify the trigger's origin. The port-local jump law, removal/cut interventions and single-write test establish the causal implementation of this simulation.

## Detector law and independent reconstruction

The no-click token amplitude evolves with A=−iH_path−γ|end〉〈end|/2. The probability density for its first absorption is f(t)=γ|〈end|exp(At)|start〉|². The squared norm decreases at this rate. On a connected finite chain with nonzero real hops and γ>0 there is no undamped eigenvector: zero loss requires zero terminal amplitude, and the endpoint equation then propagates zeros back to the source. All connected trials eventually end. No upper gate is used in the independent integrated-equation prediction. The forward quadrature uses a numerical tail criterion (pending probability below 2×10⁻¹³); audit times are evaluator choices.

Let χ(Δ)=∫₀∞f(t)exp(iΔt)dt. At contact phase α, the readout is

    P_excited(α) = V_N [1 + Re(exp(iα) χ(Δ))] / 2,
    V_N = sum over n of Pr(n) sin²(2θₙ).

The local jump code integrated the two-component terminal flux density after applying each actual read exchange. A separate solver obtained χ from a Sylvester matrix equation, without using the forward quadrature. Their maximum absolute disagreement in primary port probabilities was 5.11×10⁻¹⁵. A third implementation sampled first crossings of the analytic two-site survival function and selected the bit from local jump-current ratios.

For two sites there is an exact response. Put s=−iΔ and take J,γ positive. Then

    χ = 2γJ² / [(s+γ/2)(s²+γs+4J²)],
    E[T] = 2/γ + γ/(4J²).

The two-site no-click equations in the real amplitude gauge (x,−iy) are x′=−Jy and y′=Jx−γy/2. Linear equations for the transforms of x², y² and xy give the displayed rational function. Lean checks their elimination over the reals; substitution at imaginary frequency follows analytically from the same polynomial identity and convergence. Scaling J, γ and both oscillator rates by two halves the mean arrival time and preserves the integrated bit probabilities. The observations identify ratios to the trigger dynamics. They cannot determine an absolute duration scale.

## What is identifiable from the recorded bits?

With J=γ=1 fixed, the real part of 1/χ is 1−3Δ²/4 and the imaginary part is (Δ³−4.5Δ)/2. Two quadratures recover the signed Δ on the known bracket [−1,1] when the apparatus response is calibrated. Fits to the count records gave .00080, −.39982, +.39910 and +.80090 at true offsets 0, −.4, +.4 and +.8. An offset common to specimen and reference is absent from both readings.

There is also an exact sign ambiguity even with both quadratures. At Δ=±√4.5 the two-site detector returns χ=−8/19 for either sign. Repeating with γ=2 changes the pair of predicted excited probabilities at α=π/2 to **.436598 and .563402**. Thus a local trigger can erase a frequency distinction while functioning perfectly, and a controlled change in the trigger can restore it. The supplemental sign-ambiguity test was frozen after the primary probability tables, before generating its trajectories or inspecting its scores.

## Reference size and information left in the trigger

At L=2, J=γ=1, Δ=.4 the following are peak-to-trough changes in excited-record probability as the contact phase varies. For a matched number state the span is .809028 at every tested size. For a binomial preparation it is:

| Total reference excitations | Mixed active occupancy, mean-matched contacts |
|---:|---:|
| 1 | .256109 |
| 4 | .675861 |
| 16 | .777236 |
| 64 | .801191 |

Here the relative visibility (maximum minus minimum divided by their sum) is .809028 whenever V_N is nonzero. A small reference or a mismatched pulse reduces the **absolute counting signal** through V_N. Size alone does not guarantee improvement. Holding the pulse area calibrated at mean active occupancy 2, the zero-detuning spans were .401425, .835399, .137767 and .133917 as N increased through the same grid.

The detector can also distinguish the two branches. Doubling its local loss rate only on the excited branch reduced the zero-detuning visibility to .942809 at L=2 and L=4. For identical path Hamiltonians, the time derivative of the overlap of the two unabsorbed amplitudes is −(γ₀+γ₁)/2 times the overlap of the endpoint amplitudes. Integrating between preparation and complete absorption gives 2√(γ₀γ₁)/(γ₀+γ₁) at Δ=0. At Δ=.4 the L=2 complex fringe changed to .696122 + .513970i. A fully orthogonal marker storing the branch label reduced the matched-reference excited probability to .5 at all four phases when the marker was ignored. Hiding the timestamp from the count reader does not reverse physical distinguishability.

## What the formal checks establish

* **Lean 4.19.0** kernel-checked 14 named theorems. They cover number-ledger and common-rate cancellation, co-rotation of interference terms, first eligible contact and latch persistence for an arbitrary message list, two-site loss and transformed moment equations, the response denominator under rate rescaling, the reversible-latch obstruction, and the two-axis sign ambiguity and its in-band exclusion. The final axiom audit uses the standard Lean foundations with no proof placeholders. An early draft needed a real division definition marked noncomputable; its unsuccessful build is preserved.
* **Z3 4.13.3** independently answered 14 queries: 11 unsatisfiable negations and three satisfiable witnesses. These include the two-site elimination identity, the four-site absence of a dark endpoint mode under its stated equations, number and latch checks, absolute frequency shift ambiguity and signed-frequency aliases. All queries and proof/model outputs are archived.
* The sampled frequencies, jump times, continuum integrals and finite-shot decisions are numerical or analytic results. The formal proofs do not derive the Born rule, irreversibility or the passage of time. All 4,689 primary numerical decisions and 146 trajectory supplement decisions passed their frozen thresholds. The real-contact follow-up met its finite-choice and marker tests. The unsuccessful external mean-time prediction, nulls and aliased cases remain available in the tables.

## Locality, energy and the status of time

The closed matter/reference excitation ledger and the single-use trigger ledger are separate. The latch consumes one token and leaves one flag. The full apparatus is open to a detector bath. G43 supplies a fixed graph, real hopping strengths, the placement of its terminal port, the initial preparation encounter, a local absorption law and an absorbing pointer. It does not derive spatial separation, signal speed, cosmological time or gravity. The rates in the generator are supplied in model units; mapping them to physical energies presumes an action scale.

The read exchange conserves excitation number. For unequal frequencies its change in free subsystem energy is κΔ times the change in mean specimen population. In the two-site primary example at zero analyzer phase the read changes that population from .5 to .787991, requiring +.115197κ in model energy. The preparation contact also requires work at nonzero detuning. Neither the source of this work nor the bath's heat and stress is dynamically modeled. A static analyzer phase and calibrated contact area remain apparatus assumptions even though the reference quanta are internal.

A strictly permanent flag poses a separate obstruction. If a finite isolated apparatus follows a time-independent Hermitian Hamiltonian and its entire recorded subspace is invariant for all future times, every reverse contact from that subspace to the ready subspace vanishes. Hermiticity then makes the forward contacts vanish as well. A purely coherent terminal two-state coupling can write a bit transiently: the recorded populations at evaluator times 0, π/2 and π were 0, 1 and 0. G43's irreversible jump supplies a permanent record. A useful finite readout could instead have a long, explicitly tested retention interval.

**Next comparison, G44.** Replace the instantaneous, irreversible read contact with a finite local work reservoir and a metastable pointer. Let a later local encounter retrieve the stored bit. Freeze retention, false-write and missed-read tolerances, compare detector size and retrieval delays, and track where interaction energy goes for both measurement outcomes. Test whether the first absorption can still set the reading and a second event can retrieve it without an externally scheduled deadline. This addresses the apparatus energy that would ultimately have to enter a gravitational source.
