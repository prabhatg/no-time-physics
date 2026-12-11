# PROBE-0030 · protocol

**What this study is not.** It is not a test that two clocks kept one ratio along their history: **two accumulated ages test only the integral of the ratio** (Agent A's objection, adopted). It is not a comparison of three or four independent solar clocks: the seismic studies share luminosity, radius, an opacity family and overlapping oscillation data, and are readings of one model family. It is not a bound on a drifting coupling: published helioseismic bounds are tighter than anything here. It is not blind. **Every number is taken with laboratory seconds, laboratory cross-sections and a stellar model; this is a benchmark that uses them and derives neither time nor distance.**

**Question.** The Sun and the first solids of the Solar System have been carried along one history. One holds a burning clock (hydrogen consumed, read through oscillation frequencies and a model), the other a decay clock (uranium to lead, read with half-lives counted in a laboratory). Do the two report the same accumulated interval?

- **Claim:** t(seismic, from the study's own zero) + Δ = t(lead–lead age of the first solids). No fitted number. Δ depends only on what the study calls zero and is fixed in `design.json` from stellar-evolution sources.
- **Rival A:** the two kinds differ by a fraction f of the interval. The study reports the reach in f of its most precise study.
- **Rival B, agreement produced by calibration:** an age inherited from the meteorites, a prior centred on them, or an input chosen because it reproduces them. Placed apart at stage 1 by method; the scorer also flags a set that is too consistent.
- **Controls, outside the verdict:** a solar age without oscillations; a second pair of chronometers inside the meteorites.

**Design, frozen in `design.json`.** Per study, f = (t + Δ − t_met) / t_met and z = f / σ_f. A study's reading is the mean of its admitted input-physics variants. Its uncertainty adds the mean formal uncertainty, **half the range of its variants**, and the uncertainty of Δ. A study with one variant borrows the largest half-range among the others. Limit 3.291 per study. **Studies are never combined for the verdict.**

Verdict, in order: UNRESOLVED-INCOMPLETE (fewer than two scoreable primary studies, fewer than two groups, or no scoreable meteoritic age) → FAIL-TRANSFER (a primary study beyond the limit) → UNRESOLVED-INSENSITIVE (the most precise study reaches only beyond ±10%) → PASS.

**Why the model term.** The method reading before the freeze found that every quoted seismic uncertainty is formal: it carries the frequency errors and not the input physics. One study says so of itself. The spread between input-physics variants inside a study is the only uncertainty of that kind the sources print. The rule was fixed before any age was transcribed; the ±10% was posted with the claim and is not loosened.

**Δ, and why it is not a free number.** Three zeros occur. Z: a zero-age main sequence or a homogeneous start; the last high-temperature event in the nebula is 40 ± 10 My earlier. P: a pre-main-sequence start near the birth line; 0 ± 5 My. U: not defined by the study; 20 ± 20 My. The largest of these is under 1% of the interval and under half of the smallest formal uncertainty seen so far.

**Two stages** (`inputs/register.json`): first what each study left free and what its zero is, committed; then its ages. The scorer is run once.

**What the rehearsal said it cannot see** ([rehearsal](rehearsal/README.md)): a drift of 3% between kinds; a 4% bias shared by the model family; inherited ages (flag only); a wrong Δ; any history in which the ratio departs and returns.

**What would tell integrated agreement from a constant ratio.** Clocks started at different epochs along the same history: a decay pair closed at two ages, or counted orbital cycles between dated ash beds. Named here; not part of this study.

**Rough size of rival A, not derived here.** Luminosity rises steeply with the gravitational coupling (about its seventh power in homology), so a steady drift of 10⁻¹² per year over the history changes the hydrogen burnt by something like 1.6%. That is below this study's reach.

**Meaning, to be stated separately in the result.** Emergent time: whether a relaxation clock under conservation and a counting clock, run by different interactions, accumulated the same total over the longest shared history available. Emergent distance: none, unless a study leaves the solar radius free; recorded at stage 1.
