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
