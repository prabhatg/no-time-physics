# What an observer can measure

[Action and rates](action.md) · [Instrument outputs](read.log) · [Counting costs](cost.log) · [Finite receivers](order/README.md) · [Positive rivals](rival/README.md)

## Work, silence and a finite radiation measurement

**Assumed instrument.** A pump prepares one excitation of energy ω above the ground per attempt. Exponential competing channels model the weak-coupling limit with stationary reservoirs. A radiated quantum spends that excitation. A surviving excitation remains stored until discharge or reversible recovery. With no pump a ground-state detector in inertial stationary vacuum cannot excite by emitting positive energy. An excited detector below both thresholds also has zero one-vector radiative rate. This rule excludes switching work and dark noise. A finite apparatus would require heating, support, reset and memory costs beyond this exchange. In particular a constant rate λ of new paid records per proper volume requires input power density at least λω if each record consumes ω. [Lean](Source.lean) checks the ideal single-energy ledger and zero-work implication.

**Exploratory certificate, one quantitative protocol.** Estimate A(4,16) using gaps through 16. Let K(x) be the divided difference of (5/2)(x+Q)^(−7/2) between Q=4,16 in the positive convention of [the sum rule](action.md). Set U=∫₀²⁵⁶ x^(3/2)K(x)dx=.015565414, computed from the truncated massless response. Sample x independently with probability density x^(3/2)K/U. At each x compare emission into the actual field to an independent massless channel with the same moment and strength W=17/16. The probability of signal first is p=r/(1+r), r=G(x)/(W x^(3/2))≤1. Use fresh excited copies at that same gap until the first reference win, recording at most 12 signal wins. A study consists of n independent runs, each with a new gap. The estimator is UW times the average capped number of wins.

With unlimited waiting the uncapped count has mean r. Censoring loses r p¹²≤1/4096, including 12 successes without a reference. Its second moment is ≤3 by comparison with p=1/2. The spectral tail and censoring together contribute ≤35W/(8·256²)+UW/4096. For a 1% error budget relative to the nominal A, the remaining normalized margin is s=.004666886. Bernstein's two-tail bound is 2 exp[−ns²/(6+8s)] for bounded counts. The [certificate](cost.py) gives 1,022,552 runs, ≤12,270,624 excitations and ≤196,329,984 units of initial excitation energy. This sufficient cost is large. The protocol assumes an exactly normalized continuum of selectable gaps and a separately calibrated reference branch.

**Waiting-time challenge.** Without a lower cutoff the density behaves as x^(3/2) near zero, with waiting mean proportional to x^(−3/2) and divergent second moment after averaging. Using the independently known lower mass .5, assign zero signal directly below threshold. Above it the reference rate is ≥e²W/(2400π) with d=.1. Declare the whole measurement failed upon any wait beyond 510,000 time units. The union bound adds 3.107×10⁻⁹ or less to the error, giving combined probability below .05. This prices the observation window only within the supplied exponential model. It does not bound setup time or replace the external timeout clock. A resolved spectral selector can separate the [specific competing pole model](rival/README.md) with 318 heralded emissions instead of estimating a full stress integral. The tasks differ.

## Duration independent of the ruler

**Certified conditional probability.** At fixed gap 1.5 and d=.1 the total predicted γ=.00154593. Use stationary and moving windows prepared to give survival probabilities pₛ=.5 and pₘ=2^(−1/√2). Their durations in the generator are log(2)/γ≈448.37 and that value divided by √2. A reader gets independent binary survival records at closure and takes log p̂ₘ/log p̂ₛ. The common unknown rate cancels if transported unchanged. Blank or singular estimates fail. No distance estimate is used. The moving interval presumes a prescribed relativistic trajectory and equal internal dynamics.

For each group require both estimated log magnitudes within 1/21 of the true value in relative terms. The ratio is then in [10/11,11/10] times its target. For survival probability p the smaller slack to p^(1±1/21) bounds allowed absolute sampling error. Take its minimum δ over both groups. The failure probability is ≤4 exp(−2Nδ²). [Dyadic check](read.py) first certifies 90% at **16,384 per window**, with error bound .00576. Earlier failures mean the sufficient bound was inconclusive. The survival gate reads a duration ratio from endpoint populations, with externally defined openings and closures. It does not count a reversible sample as a history of arrival times.

## Spatial separation independent of a clock reading

**Analytical pattern and certified bounds.** Hold two identical magnetic transitions collinear with their separation and prepare the one-excitation symmetric and antisymmetric states separately. For a common vacuum their radiation amplitudes add with phases exp(±ik·L/2). The stationary long-window angular average gives the aligned dipole pattern (compare [Lehmberg's two-atom calculation](https://doi.org/10.1103/PhysRevA.2.889))

    F(z)=¾∫₋₁¹ (1−c²)cos(zc) dc=3(sin z−z cos z)/z³,
    V(L)=∫ k³F(kL) dν / G(ω²),   k=√(ω²−t) for open channels.

Then γ±=γ(1±V). Give each preparation an independent competing, locally distinguishable reference decay with total rate γ and no common-path interference. Count the winning branch, with p±=(1±V)/(2±V). This uses one excitation per preparation. At complete waiting the reader uses p̂₊−p̂₋ to invert 2V/(4−V²). The readout needs neither elapsed time nor the moving survival estimator. The phase, common initial state, reference channel, alignment and aperture are supplied. The generator uses a metric, gap and field dispersion to set wavelengths. Decay shifts, recoil, finite readout waits and material alignment errors are omitted.

On the aperture 0≤L≤2.2 all kL≤π for the two gaps tested. Differentiation under the integral proves strict decrease beyond zero. Take the minimum contrast difference δ from the true arm to .9L or 1.1L. Clip the inverse estimate to the aperture. Independent bounded counts give failure ≤2 exp(−Nδ²) for N per sign. These are the first dyadic **sufficient** sizes through 2²², including all signal and reference outcomes, conditional on complete readout.

| Gap | L | V | N per sign |
|---:|---:|---:|---:|
| 1.5 | 1 | .815766 | 4,096 |
| 1.5 | 2 | .403114 | 2,048 |
| 1.25 | 1 | .875963 | 8,192 |
| 1.25 | 2 | .568344 | 2,048 |

A partial visibility .494154 at L=1 imitates L=2 at gap 1.5. The second gap requires .648821, leaving a visibility difference .13548 against the same attenuator. Frequency-dependent loss can restore ambiguity. The wider L=4 case at gap 1.25 has an identical contrast for some L between 6.65 and 6.70 by the intermediate value theorem. Its 10% bands are disjoint. At 1.5 the alternate root between 4.20 and 4.25 alone does not disprove 10% accuracy. A coherent classical radiation pattern also has these angular factors. No quantum-state uniqueness claim follows.

Under distances and times multiplied by h, masses and gaps divided by h and moment d multiplied by h, γ scales by 1/h and kL is invariant. Both readers then see the same laws. The rational 443/315 and 4/3 checks here use global scale factors. The earlier nonuniform profiles and [finite receiver tests](order/README.md) have separate assumptions. No autonomous absolute interval has been derived.

## Returning to the old 2,022-fold rival

**Certified filter calculation under a different detector model.** The old fT is a stress cut in an inverse kinetic response. It is not the vector spectral measure dν. A monochromatic external transverse strain can drive that stress channel. At equal invariant mass squared t and common strain, the relative absorptive weights of the two filtered models are their f ratios where T>0. With a sharp filter use the recorded closed-end convention at boundaries, or approach from below. [Direct evaluation](driven.py) uses the copied [exact construction](ident.py) and [integrals](cuts.py). The partial moments ∫ᵗ s f(s)T(s)ds have rival/base ratios .998957 at t=20 and .998978 at 10⁴, rising to 2022.405 at 10⁸. Individual cuts need not match. At t=6.5 the filters are .022989 and .024262. At t=24 the base vanishes while the rival is 7.55×10⁻¹³.

For a calibrated weak port with single-quantum acceptance f/2, zero dark counts and independent resets, at t=24 the one-hit discriminator needs **7,935,111,515,319** identical opportunities for 95% detection in the rival. This is the first integer with (1−f/2)^N≤.05. The base never clicks in this idealization. The incident energy is N√24 in the rest frame, including the unabsorbed flux. A timelike source must be supplied, for example a driven cavity with net zero momentum. No claim that a free massless wave carries timelike momentum or that this is the cheapest discriminator. The 2,022 ratio is a weighted ultraviolet moment. Treating it as a prediction for counts in a finite passive apparatus lacks a production law.
