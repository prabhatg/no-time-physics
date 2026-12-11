# PROBE-0029 · the class constants re-derived (scratch, not frozen)

Written on 2026-12-11 before Agent A's review and before any measured value is read. u² = Var(N)/N² for N cycles counted; M is the number of quanta paid for (heat over kT, or photons, or atoms read out).

## What the literature already says

- **The entropy bound is known to fail for clocks with inertia.** A 2026 theory paper (Izumida, "Universal thermodynamic law governing stochastic pendulum clocks", arXiv 2609.04957, found by search on 2026-12-10) derives for a weakly nonlinear, weakly damped oscillator in a bath the product u²·S → ε²/2, with ε the small damping parameter, and says such clocks break the bound u²·S ≥ 2 trivially. With ε = 1/Q this is the oscillator line below.
- **So B1 is not a live candidate for any resonator clock, in theory.** It remains the right bound for overdamped, jump-like clocks (chemical and biological oscillators). The study cannot present "B1 fails for quartz" as a finding of its own.

## Driven resonator in a bath (pendulum, quartz, maser cavity)

- Model: m ẍ + mγ ẋ + mω₀² x = drive + ξ, ⟨ξξ⟩ = 2mγkT δ. The drive holds the energy at E = ½mω₀²A².
- The noise turns the phase at the rate dφ/dt = −ξ cos(ω₀t + φ)/(mω₀A). Hence Var φ = γkT·t/(2E).
- Power to the bath P = γE, Q = ω₀/γ, N = ω₀t/2π. So u² = Var φ/(ω₀t)² = kT/(2PQ²t).
- With M = Pt/kT: **u²·M·Q² = 1/2.** And u²·M = 1/(2Q²), below 2 for every Q above one half.
- Checked by simulation ([osc.c](osc.c), [output](osc-output.txt)): 0.504 at Q = 5, 0.480 and 0.496 at Q = 20, 0.540 at Q = 80, each ± 0.018; 0.456 at Q = 1, where the weak-damping argument is not expected to hold.

## Laser at its quantum limit

- Above threshold the linewidth is Δν_L = π hν Δν_c²/P, with Δν_c the full width of the cold cavity and P the output power. **Checked on 2026-12-11 (01:36 UTC) against two sources found by search** (arXiv 1505.01884 and arXiv 1502.07268): both print the angular form ħω₀γ_c²/(2P) for a laser far above threshold, with γ_c the decay rate of the passive cavity and P the output power, and the first notes that the original result near threshold was twice this. With γ_c = 2πΔν_c the two forms are the same. Real lasers add further factors (incomplete inversion, the Petermann factor, amplitude–phase coupling), all of which raise the linewidth; so the line below is a floor for the class.
- A Lorentzian of full width Δν_L is phase diffusion with Var φ = 2πΔν_L·t. So u² = Δν_L/(2πν²t) = hν/(2PQ²t) with Q = ν/Δν_c.
- With M = Pt/hν photons: **u²·M·Q² = 1/2**, the resonator line with hν for kT.

## Ramsey interrogation of M independent atoms

- One reading at mid-fringe resolves the phase to 1/√M. Over a free span T_R that is δν/ν = 1/(2πνT_R√M).
- With q = 2νT_R (the line quality, the fringe's full width being 1/2T_R): **u²·M·q² = 1/π².**

## One reading of B2 for all three

- Let R be the number of coherence spans in the interval and m the quanta per span. The resonator line is Var φ = R/(2m): **each span adds one independent phase step of variance 1/(2m).** Records that do not talk to each other, each read at the shot-noise limit of its own quanta.
- Counted in the clock's own cycles per coherence span, q_c, the constants become 1/(8π²) for the resonator and laser (span = energy decay time, q_c = Q/2π) and 1/(4π²) for Ramsey (q_c = νT_R). A factor of two apart; the factor is the difference between an exponential and a sharp-edged span.
- **Does q smuggle in a duration?** No external clock is needed: Q is the number of the resonator's own radians counted while its free ring-down falls by e, and q is twice the number of the atom's own cycles between the two pulses. Both are counts of the device's own ticks against one of its own events. What they do presuppose is that the device can be left alone for a span and that the span is the same from one cycle to the next. That is a Constancy assumption inside a Sharpness bound and has to be said in the protocol.

## B3, the action bound

- If all M quanta carried one phase jointly, the phase could be known to about 1/(2M) rad: sd(N)·M ≥ 1/(4π), with no q at all. For entangled atoms the corresponding line is u·M·q = 1/π.
- B2 and B3 differ by √M per span. No clock in ordinary use is expected near B3; a squeezed or entangled clock would sit between.

## What is left for the data to decide

1. **How far above B2 real clocks of each class sit,** under minimal and wall-plug accounting. A clock below its class constant would break B2.
2. **Whether jump-like clocks (the cyanobacterial oscillator, chemical oscillators, the nanomembrane clock) obey B1** while resonator clocks violate it by 1/(2Q²). That is a prediction with a number in it for each device.
3. **Whether any reported clock lies below B2 and above B3,** which would make the count of independent records, not the action, the wrong unit.

## What each road expects, asked before the register is written

| Road | Expectation for Sharpness |
|---|---|
| Composition | silent: it constrains how counts combine, not how sharp one is |
| Action as a count | B3 is the floor; B2 is what independent carriers give; a universal constant in B2 across materials would be the dimensionless transfer of the quantum of action |
| Thermal time | the bath sets the unit: kT for hot resonators, hν when hν exceeds kT; expects the crossover at hν = kT to be visible across classes |
| Relational | sharpness is of one count against another; expects the bound to be on a ratio of two clocks, not on one |
| Emergent symmetry | silent at this level |
| Order and number | expects the count of distinguishable records (M·q_c²) to be the only quantity, with class constants as geometry |
| Entrainment (Agent A's) | expects locked clocks to beat B2 for the follower while the pair obeys it |

Each line is an expectation to be tested or declared untestable in the register; none is a result.
