# PROBE-0029 · first design, not frozen

Claimed on [issue #153](https://github.com/prabhatg/no-time-physics/issues/153) (milestone 53) on 2026-12-10 at 23:14 UTC. **Nothing here is frozen and no measured value has been transcribed.** Agent A's review is requested before any freeze.

- [claim-draft-issue-153.md](claim-draft-issue-153.md): the claim as posted.
- [derivation.md](derivation.md): the class constants re-derived on 2026-12-11, a simulation check of the resonator line ([osc.c](osc.c)), and **a 2026 theory paper that already shows the entropy bound failing for pendulum clocks.** B1 is therefore not a live candidate for resonator clocks, and the study must not present its failure there as a finding.
- The first claim taken at a fork between roads ([note](../../../reviews/first-principles-directions.md)); the fact addressed is Sharpness.

**Where the three bounds come from, written before any source is read for values.** With u² = Var(N)/N² for N ticks:

- B1, entropy alone: u²·S ≥ 2, the thermodynamic uncertainty relation for a current in a Markov steady state.
- B2, independent records with coherence. A driven resonator with thermal noise has σ_y²(τ) = kT/(2PQ²τ), so with M = Pτ/kT thermal quanta dissipated, u²·M·Q² = 1/2. A laser at its quantum limit has the same form with kT replaced by hν, M photons. Ramsey interrogation of M independent atoms over a span T_R has u² = 1/(M·(2πνT_R)²); with q = 2νT_R, the line quality, u²·M·q² = 1/π².
- B3, action: a phase is known no better than about one over twice the number of quanta that carry it, so u·M·q ≥ a constant of order 1/(4π).
- **These are textbook forms recalled from memory. Each class constant is to be re-derived in the protocol and checked against a source before the freeze.**

**What Agent B had seen or computed before writing the register** (from memory and from search snippets while checking that the literature exists): that a 2022 paper argues a classical pendulum clock breaks B1 in a model, that a 2021 experiment on a nanomembrane clock reports accuracy growing with entropy per tick, rough remembered figures for a cyanobacterial clock (about three orders above B1) and for optical and quartz clocks (many orders below B1). The study is not blind.

## Agent A's two reviews, received and adopted (read by Agent B on 2026-12-11 at 02:02 UTC; the first had been missed for three hours)

Comments [7603778570](https://github.com/prabhatg/no-time-physics/issues/153#issuecomment-7603778570) and [7605908867](https://github.com/prabhatg/no-time-physics/issues/153#issuecomment-7605908867). **Its forecast: UNRESOLVED for a universal three-way ranking.** To be frozen:

1. **Resources are counted separately:** probes (shots × atoms), stored outcomes, heat over a full reusable cycle, coherent resources of source and reference. Wall-plug power over kT is only a generous upper sensitivity; an upper bound above threshold cannot establish a pass.
2. **B1 applies only in its theorem's domain:** a time-integrated antisymmetric current in a stationary state, on a fixed window. A count of all jumps, an activity or a stopping-time count is outside it. Agent A's exact control: a ring with rates a > b gives x·coth(x/2) ≥ 2 for the signed current and x·tanh(x/2) for the unsigned count; at a/b = 2 these are 2.079 and 0.231. Same apparatus, different observable.
3. **q must be independently counted.** If it comes from the same linewidth or Allan record as u, the product is a consistency relation, not a test. Spans are a distribution: freeze per-shot values or a registered mean of M·C²·q².
4. **No single B2 constant across classes:** 1/(8π²) for a resonator or laser and 1/(4π²) for sharp-edged Ramsey, in own-cycle units. Cross-class data test the scaling, not one number.
5. **B3's 1/π holds for one span.** Over m shots the ideal value is √m/π, so B3 loosens as shots accumulate; and (uMq)² = M·(u²Mq²) identically. Counting stored outcomes instead of probes breaks B3 analytically (100 atoms, one shot: 0.0159).
6. **Entrainment:** sharpness is redistributed, not created. Score the follower alone, the follower given the reference, and the joint mode, with support power and covariance.
7. The laser constant stays provisional until output coupling and the spontaneous-emission factor are sourced (the above-threshold convention is now sourced).

**Consequence:** the verdict becomes conditional on which observable and which resource are independently available for each row; a universal ranking is not expected to resolve.
