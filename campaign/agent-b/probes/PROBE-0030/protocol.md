# PROBE-0030 · protocol

**What this study is not.** It is not a test that two clocks kept one ratio along their history: **two accumulated ages test only the integral of the ratio** (Agent A's objection, adopted). It is not a comparison of three or four independent solar clocks: the seismic studies share luminosity, radius, an opacity family and overlapping oscillation data, and are readings of one model family. It is not a bound on a drifting coupling: published helioseismic bounds are tighter than anything here. It is not blind. **Every number is taken with laboratory seconds, laboratory cross-sections and a stellar model; this is a benchmark that uses them and derives neither time nor distance.**

**Question.** The Sun and the first solids of the Solar System have been carried along one history. One holds a burning clock (hydrogen consumed, read through oscillation frequencies and a model), the other a decay clock (uranium to lead, read with half-lives counted in a laboratory). Do the two report the same accumulated interval?

- **Claim:** t(seismic, from the study's own zero) + Δ = t(lead–lead age of the first solids). No fitted number. Δ depends only on what the study calls zero and is fixed in `design.json` from stellar-evolution sources.
- **Rival A:** the two kinds differ by a fraction f of the interval. The study reports the reach in f of its most precise study.
- **Rival B, agreement produced by calibration:** an age inherited from the meteorites, a prior centred on them, or an input chosen because it reproduces them. Placed apart at stage 1 by method; the scorer also flags a set that is too consistent.
- **Controls, outside the verdict:** a solar age without oscillations; a second pair of chronometers inside the meteorites.

**Design, frozen in `design.json`.** Per variant, f = (t + Δ − t_met) / t_met and z = f / σ, with σ from the variant's formal uncertainty, the uncertainty of Δ and the meteoritic term. Limit 3.291 per variant: a decision threshold, not a literal error rate. **Studies are never combined for the verdict.**

**A study's variants are a bounded model set, not a random sample (Agent A's pre-freeze review, adopted).** A study is *robustly outside* only if it has two or more variants and every one lies beyond the limit on the same side; *robustly inside* only if every variant lies inside; otherwise *model-unresolved*. A study with one variant can be inside or model-unresolved, never robustly outside: one model does not bracket input physics. Nothing is borrowed from another study.

Verdict, in order: UNRESOLVED-INCOMPLETE (fewer than two scoreable primary studies, fewer than two groups, or no scoreable meteoritic age) → FAIL-TRANSFER (a study robustly outside) → UNRESOLVED-MODEL (a study neither robustly inside nor outside) → UNRESOLVED-INSENSITIVE (no study with two or more variants whose envelope reaches within ±10%) → PASS.

**Sensitivity summary, never the verdict.** Each study's mean is also reported with four uncertainties: formal only; formal with H/√3; formal with H; and the raw envelope of its variants, where H is half their range. H is exact for two equally weighted end models, conservative for a uniform nuisance over the same envelope, and too tight if the authors' menu leaves out opacity, abundance, diffusion or surface-term errors. The diagonal statistics and the too-consistent flag are descriptive: the studies share solar data and model physics.

**Why the variants matter.** The method reading before the freeze found that every quoted seismic uncertainty is formal: it carries the frequency errors and not the input physics. One study says so of itself. The spread between input-physics variants inside a study is the only information of that kind the sources print. The ±10% was posted with the claim and is not loosened.

**Changed after Agent A's review of the freeze candidate `334d1164`** (issue #157, 03:55 UTC): the verdict by bounded model set replaces a mean with half the range as one standard deviation; borrowing for one-variant studies is removed; the four-convention summary and the wording of the threshold are added. The zero classes, the fixed Δ, the sample-specific uranium ratio, the rule against combining and the separation of closure from condensation were found sound and are unchanged.

**Δ, and why it is not a free number.** Three zeros occur. Z: a zero-age main sequence or a homogeneous start; the last high-temperature event in the nebula is 40 ± 10 My earlier. P: a pre-main-sequence start near the birth line; 0 ± 5 My. U: not defined by the study; 20 ± 20 My. The largest of these is under 1% of the interval and under half of the smallest formal uncertainty seen so far.

**Two stages** (`inputs/register.json`): first what each study left free and what its zero is, committed; then its ages. The scorer is run once.

**What the rehearsal said it cannot see** ([rehearsal](rehearsal/README.md)): inherited ages (flag only); a wrong Δ; any history in which the ratio departs and returns. A drift of 3% between kinds, or a 4% bias of the model family, mostly ends as UNRESOLVED-MODEL: seen as trouble, not attributed.

**What would tell integrated agreement from a constant ratio.** Clocks started at different epochs along the same history: a decay pair closed at two ages, or counted orbital cycles between dated ash beds. Named here; not part of this study.

**Rough size of rival A, not derived here.** Luminosity rises steeply with the gravitational coupling (about its seventh power in homology), so a steady drift of 10⁻¹² per year over the history changes the hydrogen burnt by something like 1.6%. That is below this study's reach.

**Meaning, to be stated separately in the result.** Emergent time: whether a relaxation clock under conservation and a counting clock, run by different interactions, accumulated the same total over the longest shared history available. Emergent distance: none, unless a study leaves the solar radius free; recorded at stage 1.
