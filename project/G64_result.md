# G64 · Can a local absorption event serve as the clock reading?

Private checkpoint following G63, 7 December 2026.

**Yes, within this apparatus.** A finite source released its excitation under fixed couplings. A finite absorber's own capture event latched an internal count and launched a flag to the probes. For the weaker source coupling, the register had reached four counts on 49.61% of launches. Doubling the rate of the entire optical process and the counter together preserved that probability. Doubling the optical rates alone reduced it to 16.20%. No experimenter chose a final sampling time for that count. Continuous evolution, signal speeds, materials and geometry still enter the model.

The gravity comparison also depends on which physical event fires the trigger. A long flag path eliminates the modeled extra force sourced by energy in the guide when the reading is tagged by the same absorption. An independent launch's click, with the same timing distribution, gives a residual. Separate probe timing errors could imitate the short-path difference. A follow-up with both probes latched by one local flag separated the simulated scalar from the bounded errors for both source preparations and both support impedances.

## The apparatus and what the clock measures

One loaded emitter, five intervening guided modes and an absorber occupy a seven-site nearest-neighbor chain. The source coupling J is .25 or .40, internal couplings .50 and receiver coupling .35. Frequencies are in radians per model time. The hopping dispersion of the uniform chain is 2J_rail cos(k) relative to its carrier. The single excitation has bare energy 2 and the reduced action input is .8. The absorber has a local Markov capture channel of rate .60 into a stable record. With this channel closed off from the emitter by cutting its first link, capture cannot occur. No scheduled pulse or receiver rotation is used. Pulse shape, capture and reflection follow from a fixed generator after preparation. The tabulated phase readout uses a separately supplied coherent reference and coordinate-time characterization gate.

The probability of eventual capture was one to numerical precision in both connected designs. At source coupling .25 the click density peaked at time 10.44 and the mean was 14.7900. At .40 the peak moved earlier to 9.56 while the mean moved later to 20.6912. A few slowly decaying modes make a single arrival-time summary inadequate. The numerical integration cutoff was extended after the initial run missed its tail thresholds.

In a post-primary clock test, an independent local register takes Poisson increments at rate .30 and saturates at four. A common preparation initializes it and the optical system. The absorber's click latches the value. At count n the time-integrated no-click population solves a linear equation with an additional exit rate .30 and an input from count n−1. This gives the histogram directly without selecting a final time. Independently integrating the click density times a Poisson probability reproduced it.

| Source J=.25 | 0 ticks | 1 tick | 2 ticks | 3 ticks | 4 or more |
|---|---:|---:|---:|---:|---:|
| Baseline | 3.86% | 11.17% | 17.04% | 18.33% | 49.61% |
| All optical and register rates doubled | 3.86% | 11.17% | 17.04% | 18.33% | 49.61% |
| Optical rates doubled, register held fixed | 17.51% | 27.83% | 23.75% | 14.71% | 16.20% |

The invariance follows from changing variables in the click-time integral: a common multiplier scales the density and counter rate together. It applies to the recorded count distribution. The synthetic Poisson process supplies a clock resource; its energy, initialization and physical increments have no microscopic model here.

## A reading conditioned on the same event

Let A=−iH−γP_B/2 be the no-click generator in the rotating frame and U(s)=exp(As). A starts from the source excitation with density ρ₀. Its integrated dwell matrix R solves AR+RA†=−ρ₀. For a weak source observable O, suppose the detector samples O a time v>0 before its own click. The click-weighted expectation, integrated over all possible launch-to-click intervals, is

    F_O(−v) = γ Re [U(v) O R U(v)†]_{BB}.

This is a joint weak-pointer and click statistic. It can have either sign even for a positive observable and must not be interpreted as a classical trajectory of matter. After the click the optical record is stored and the guide is empty. The direct validation propagated the wavefunction, formed the weak-pointer and click product for each elapsed interval and integrated it independently. This calculation uses forward evolution plus information from the later measurement record. [Gammelmark, Julsgaard and Mølmer, Past Quantum States of a Monitored System](https://doi.org/10.1103/PhysRevLett.111.160401)

Each probe responds through a stipulated retarded weak potential sampled with transverse spacing .2 at y=2. The detector statistic is the spatial second difference of the potential per squared spacing with the sign for outward relative acceleration. The universal template sums changes in bare energy at the sites, stored energy and a linearized support dipole. A second template couples only to guide energy, with amplitude .4 and detector gains 1 and 1.5. Both use a 1/r retarded scalar kernel with signal speed 1. This is a weak-potential gradiometer, not a derivation of a conserved relativistic stress tensor. The universal and optional scalar laws are supplied. The comparison tests identifiability, with no measured gravitational input.

At observer time click+path, a site at propagation distance r is evaluated at lag path−r. A flag of path length 9 guarantees positive lag at every guide sample even with timing error ±.02: the largest r is sqrt(25+2.2²), less than 5.47. The guide's contribution is therefore exactly zero at that gate. The length-2 direct path can sample the guide before capture. Changing the support leaves this causal result invariant.

| J=.25, support frequency .45 | Direct flag, length 2 | Long flag, length 9 |
|---|---:|---:|
| Same-launch extra two-probe difference | −2.34997×10⁻⁵ | 0 |
| Independent launch's click, same marginal distribution | +1.96197×10⁻⁶ | +6.29824×10⁻⁷ |
| Universal template, common to the probes at nominal timing | −1.02631×10⁻³ | +5.26269×10⁻⁴ |

Tides are in inverse squared model time. The long-path null concerns the guide-only contribution. Stored energy and support motion can still produce a common reading.

## Timing and support alternatives

The primary test allowed each probe its own latency error up to .02 and support-gain error up to 3%. Separate ideal standards characterized gain, a mechanical impulse and flag transit. The bounds themselves are supplied engineering specifications. Across the four short-path source/support settings, none of the nominal scalar *differences* excluded the full no-scalar nuisance interval. A subsequent root solve found exact numerical counterexamples using timing alone. At J=.25 and support frequency .45, delaying probe 1 by .0031693 relative to probe 2 reproduces the nominal scalar difference without any scalar field. This fits the differential observable at this setting. A fit to both absolute readings is a stronger requirement. In the absolute calibration audit the nominal early readings of each probe lay outside the corresponding conservative no-scalar interval. An additional joint contrast across the two source preparations with stationary probe biases yielded overlapping enclosing intervals; that enclosure alone cannot decide joint feasibility.

We then tested a different wiring choice. Both probes latch on the *same* flag event, with arbitrary common timing error within ±.02 and independent bounded support errors as before. The common timing variation cancels from the universal part of the difference. At J=.25, frequency .45, the bounded no-scalar difference lies within ±1.275×10⁻⁶, while the scalar prediction including all allowed errors lies between −2.511×10⁻⁵ and −2.189×10⁻⁵. At J=.40 the smaller signal was harder to resolve. At frequency .45 the refined no-scalar radius is 1.308×10⁻⁶ and the scalar interval ends at −1.527×10⁻⁶, leaving a gap of about 2.20×10⁻⁷. All four early cases separated after refinement. All four late cases retained the null. A different unknown response for each composition with no independent bound can reproduce any one differential. Shared latching was specified after the primary scores and is an intervention, not a primary success.

The interval scans pad each sampled envelope using exponential-coefficient triangle bounds on the absolute first derivative. The pad covers gaps between timing samples; it is not a statistical error bar. The initial 2,001-point scan could not separate one of the four early common-latch cases. The 10,001-point scan resolved it. The coefficients and pads were computed in floating point. Lean proves the interval algebra and Z3 checks the exact clearance geometry; neither certifies floating-point interval endpoints.

## Recoil, energy and supplied structure

The local bond currents from H satisfy site continuity, including the absorbing-site loss term. On resonance the hopping energy expectation is zero for this input. Each capture transfers the bare carrier energy to the store. The integrated net current into the absorber is one. For a support model, a supplied momentum-per-current coefficient .1 drives two equal masses of 10 in opposite directions about x=6±.35. The reference optical preparation is unchanged as the support resonance varies between .45 and .90, with damping ratio .25. The readout includes the change of retarded time with displacement as well as the shift of the source footprint. Independent convolution verified the oscillator response. The imposed force and its opposite are a force-pair surrogate; optical momentum coupling to a real waveguide needs microscopic derivation.

A separate ledger integrated work input, stored spring/kinetic energy and damping heat for the deterministic *mean-current* support through t=500. For J=.25, frequency .45, mechanical work was about 2.20×10⁻⁴. The finest step and half-step runs both met the 10⁻⁸ work-closure cutoff. The initial coarse step missed in two other cases. This second-order work is external to the leading optical model: optical backreaction, gravity of bath heat, the flag's stress and the energy of the internal counter are unresolved. Mean-current mechanical energy does not equal shot-conditioned energy fluctuations. The setup assumes a flat spatial layout, a coordinate time, guided-mode couplings, a Markov store, ideal weak probes, separate gain and timing standards, a flag route and its speed, the mode phase law and a prepared common origin. The optical array's dispersive hopping is an effective model. It does not establish microscopic relativistic propagation.

## Verification and next comparison

The frozen primary implementation initially missed 16 of 36 checks because its finite integration horizon truncated slow modes. Extending it from 1,200 to 4,800 at the same step .04 left the physical model and thresholds unchanged; all 36 passed. All 32 post-primary decisions passed, and the refined energy audit has eight successful configurations. The archive keeps the failures. Nine Lean theorems cover clearance, late extinction, bounded nuisance and shared-trigger algebra, degeneracy and rate rescaling. Ten Z3 queries gave seven unsatisfiable negations and three satisfiable witnesses. The proofs do not formalize a microscopic clock, the weak-field kernel or the entire quantum evolution.

**G65 should close the counter and latch as physical systems.** Replace the ideal Poisson ticks and identical latch input with a finite energy-bearing clock and two local receiver memories. Calibrate the clock once, hold out its initial energy and the two memory couplings, and compare their joint counts and actual differential latency at absorption. Test whether the early discrimination survives the latency and recoil generated by those same dynamics, and whether a simpler rate-rescaled clock can reproduce the counts. Include the clock, record and signal energy in the source ledger.
