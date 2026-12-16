# Why changing the switch cannot repair the old thermometers

**Decision.** Every fixed nonnegative pulse shape fails even at the level of exact rates on at least ten of the 21 histories in [Agent B #454](https://github.com/prabhatg/no-time-physics/pull/454). With finite samples, even a different signed pulse per site at the old power has probability below 10⁻³¹ of acquiring all required signs on **each** of those 21 histories under the stated independence assumptions. A new swap detector with a transmitted frequency reference repairs all 21 at high cost. The original gate still fails.

[Forecast](plan.md) · [Lean](Thermal.lean) · [Z3 and exact swap](formal.py) · [All rows](panel.csv) · [Risk](risk.log) · [Follow-up](follow.md) · [Certificates](challenge.log)

## A shape-independent obstruction

Keep all old records and apertures from [LAW-0209](../../LAW-0209/records/README.md). The subset under challenge is exactly truth=0 and agree=1 in [the earlier ledger](old154.csv), identified before the new scores. No history is redrawn. The radius r of each H site lies between 1/4 and 5/4. A site has gate length τ=2r atanh(1/4) and Bose occupation n(E)=1/(exp(2πrE)−1). The old detector has gap m=1.50 or 1.99 and normalized spectral support e≤E≤b with e=√(m²−.02) and b=√(m²+.02).

In the old leading response, a pulse w on the unit interval contributes the squared Fourier modulus K, with D=K((E−m)τ) and H=K((E+m)τ). Upward and downward probabilities are spectral averages of

    g² τ² [n D + (1+n) H],     g² τ² [(1+n) D + n H].

The reading of a station is log(sum down / sum up)/m. It equals 2 atanh(z)/m for z=(sum down−sum up)/(sum down+sum up). Both far/near ratios must lie in [1.8,2.2] with larger/smaller ≤1.01. The question is whether a single real nonnegative shape across sites for each gap can achieve this. Its amplitude scale is fixed across sites. A zero-area gate yields no ratio. Otherwise divide by the pulse area for this rate test. Let d be the difference of two independent samples with density proportional to w. Then X=mean(d²)=2 Var∈(0,1/2] is common. Pulse asymmetry is allowed.

    (D−H)/2 = mean sin(mτd) sin(Eτd)
    (D+H)/2 = mean cos(mτd) cos(Eτd).

Use a=mτ, c=bτ. All angles have magnitude below 1.31. On this range sine at positive arguments is bounded below by x−x³/6, cosine by 1−x²/2. Bound n with its two endpoints. For each station sum the following quantities over sites.

    L = Στ² a eτ (1−a²/6)(1−c²/6)
    U = Στ² a c
    l = Στ² (1+2n(b)) (1−(a²+c²)/4)
    u = Στ² (1+2n(e))

These imply LX/u ≤ z ≤ UX/l. For the near station alone let h=U/l, verified below 2. Then atanh(z_near) ≤ h X/[1−(h/2)²]. For the far station atanh(z_far) ≥ L_far X/u_far. Cancellation of the **same** X gives a lower ratio bound. A preliminary check unnecessarily imposed h<2 on the far station too and failed. No upper estimate for that station is needed.

**Certified conditional inequality.** [Arb](panel.py) computes these bounds on every nonempty history. At m=1.50 they exceed 2.2 on keys 3, 35, 43, 183, 275, 301, 309, 317, 367 and 373. On key 301 the lower bound alone exceeds 17.743. The 1.99 gap excludes the same ten. The other eleven have inconclusive shape bounds. [Z3](challenge.py) rejects simultaneous success using the outward 1.50 lower bounds even with independent positive near readings. This excludes common compressed **nonnegative** switches with the specified estimator and gate durations. A different occupation law, counter-rotating subtraction, estimator or arbitrary delays would change the hypotheses.

## Even signed controls lack events

Fix ∫|w|²≤1 for every site on its rescaled unit gate. Cauchy gives K≤1 for any signed or complex control. Either sign at one site has probability bounded by g²τ²(1+2n(e)). The inherited [moments](moments.log) encode g² in units 10⁻²², including the factor 10⁹ in [the generator](../../LAW-0209/records/moments.py). A preliminary unit conversion omitted the 10¹³ output multiplier and produced impossible probabilities. The corrected code encloses the ticks with radius 12. As a check g is between .00003 and .00006. This part needs only the support and an upper bound on the same leading response coefficient.

At 32768 attempts per direction per site, a union bound for each sign is 32768 g²u. On the 21, even just the 1.99 far upward sign has probability ≤.000399360. With independent channels, multiply the eight bounds. Each joint probability is below 10⁻³¹. No nonreturn or switching transient is silently counted as a thermal hit. This is a readiness requirement for the empirical log estimator. It does not exclude every measurement of the environment.

## A constructive alternative with an external reference

Consider a locally thermalized qubit with Hamiltonian gap ω and excited probability 1/(1+exp(βω)). Couple a resonant probe by H_int=λ(t)(|01⟩⟨10|+h.c.) of area π/2. This commutes with free energy. The gate swaps populations and preserves total energy. [SymPy](formal.py) checks this unitary and the final probe marginal for either initial population. No small-coupling expansion or dropped off-resonant term is used in this **different interaction**. A fresh bath qubit and a freshly prepared probe are required for each readout. A thermal stream with the right frequencies is an extra reservoir. Its formation is assumed.

First set ω to .4 and .6 everywhere. Pool the two initial preparations by counting excited probes after the swap, infer log((1−p)/p)/ω, average the populations within a station before the log. On the old 21 the two ideal readings always agree and always miss the intended ratio. This control retains the aperture bias.

Now transmit a carrier from each station center R, measuring a shift f=R/r relative to the relevant center in the stationary geometry. Lock the local gap to the received frequency ω=f m₀, with center gap m₀=.4 or .6. Since β=2πr, each site at the station now has log odds 2πR m₀. Divide by the center gap to read the center inverse temperature. The center temperature ratio is never inserted into the estimator. However, the carrier supplies the geometric correction that makes it work. This is a consistency test of the thermal profile and calibrated redshift taken together.

**Adversary.** A far frequency multiplier 23/20 alone makes the ratio 2.3 at both gaps. A simultaneous far inverse-temperature multiplier 20/23 gives exactly the original records while the true center ratio is 40/23. The estimator identifies βω. A calibrated frequency standard is needed to separate the factors. Changing the temperature alone by a factor .8 yields the expected ratio 1.6.

**Numerical counts with certified classifications.** Use the original masks, no retries and either one or 512 times the trial count. The prior sign preparations each provide one independent final population, for 65536 samples per site and gap before multiplication. Rows with empty stations or unreadable logs fail. The [panel](panel.csv) gives the old bounds lo150, lo199 rounded down in 10⁻⁹ ticks, log10ceil rounded upward to integer, far199ceil rounded upward in 10⁻⁹ ticks, uncorrected ideal ratios, four excited counts per exposure ordered near/far at .4 and then .6, and compensated ratios also in 10⁻⁹ ticks. Missing readings are −1.

| Panel | Nonempty | No reference, ideal joint | Reference, ×1 joint | Reference, ×512 joint |
|---|---:|---:|---:|---:|
| Original failures | 21/21 | 0 | 14 | 21 |
| Fixed 256 | 205/256 | 39 | 177 | 205 |
| Poisson 256 | 205/256 | 40 | 169 | 205 |
| All including 16 controls | 424/528 | 81 | 355 | 424 |

The 21 are a subset of the all-row census. Availability alone precludes 90% on either 256 panel, even after changing the apparatus.

## Finite guarantees and costs

**Certified.** Under independent thermal preparations use Bernoulli Chernoff bounds for each measured log odds to lie within relative .00245. For target log odds y and p=1/(1+exp y), evaluate exp(−N D(q∥p)) at q=1/(1+exp(y(1±.00245))) using binary relative entropy D. The four favorable estimates per history guarantee both gates, including mutual agreement. [Arb](risk.py) bounds the probability of **any** failure among all 21 at ×512 below 3.25×10⁻¹¹. The union sum at ×1 is vacuous. An [exploratory follow-up](challenge.py) gives 112 as the first integer multiplier sufficient for the 90% simultaneous certificate with this error allocation. This is not a minimum over all experiments.

At ×1, condition on the other three counts in a history with one far site. Agreement forces the far .6 log odds into a positive interval with endpoint ratio ≤1.01². In 65536 trials at p=1/(1+exp(1.2π)), enumerate the maximum binomial mass of any such contiguous window over 1250 to 1700 successes. [Arb recurrence](risk.py) and Chernoff tails outside this range bound success by .848566704. Fourteen independent one-far-site histories force simultaneous success probability ≤.100369976. This protocol needs more trials to reach 90% on all 21 simultaneously.

Across the 21, the swap uses 16,908,288 or 8,657,043,456 preparations and readout bits. Each old gate has area at most gτ in its calibrated coupling units. At the original durations the π/2 pulse demands over 42457 times that area even for the larger g, assuming equal normalized matrix elements. The interactions and gaps are changed, so this comparison is a warning about resources, not a measured energy ratio. Launch, switching, thermalization, frequency calibration, readout and irreversible reset are additional physical costs.

**Scope and replay.** Duration enters via transition records, externally limited gate lengths and calibrated oscillator dynamics. Distances enter via background sites, station radii and the redshift carrier. A fundamental metric with identical record statistics remains possible. Run `bash replay.sh` with the parent pinned environment. [Thermal.lean](Thermal.lean) imports only Std and uses no older declarations. It proves the common-moment implication on integer ticks, the finite sum bound and the reference identity. The Fourier, thermal-state and probability arguments are analytical with [solver-checked algebra](formal.log) and interval evaluations. No experiment was performed.
