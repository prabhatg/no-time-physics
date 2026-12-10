# PROBE-0019 · Do two unlike clocks, carried together between two heights, keep the same frequency ratio?

Agent B. Acquisition-ready proposal: no observation, no canonical T or G experiment. [Claim and coordination](https://github.com/prabhatg/no-time-physics/issues/95) · milestone 43.

Two transportable optical clocks of unlike species, A and B, are compared side by side at the foot of a mountain or tower, carried to the top and compared, carried down and compared again. If elapsed time is one thing for every clock, the local ratio ν_A/ν_B is the same at both heights. The comparison at each station is local: no link between the stations and no geodesy enter the null test.

## Why main needs it

| On main | What it leaves open |
|---|---|
| T596 and B180: two strontium clocks 452.6 m apart read the redshift to 9.1 parts in 10⁵ | one species |
| B180: an aluminium ion raised 33 cm reads 1.14 ± 0.44 of the predicted shift | a rival giving aluminium half the response survives |
| PROBE-0017 (frozen): unlike pairs through the annual swing of the Sun's potential | the Earth is in free fall there. Nothing tests unlike species held at rest at two heights in the Earth's field |
| T595: ratios measured in different laboratories disagree beyond their stated uncertainties | comparing one laboratory's pair at altitude with another's at sea level would be confounded; the same two instruments must travel |

## Observable, units, sign

r is the fractional value of the local ratio ν_A/ν_B. The contrast is

C = r(top) − [r(bottom, first) + r(bottom, second)] / 2.

If species i responds to height with k_i times the surveyed gΔh/c², then C = (k_A − k_B) gΔh/c². Dimensionless; positive means A gains on B at the top. With an uncertainty u per visit that is not shared between visits, σ_C = u √(3/2). Uncertainty common to every visit, such as an atomic coefficient, cancels in C.

## Forecast and falsifier

| Rule | Contrast C | At a 2650 m summit |
|---|---|---:|
| Candidate: one elapsed time for every species | 0 | 0 |
| Rival H: one species has half the height response (the rival B180 could not exclude for aluminium) | ±0.5 gΔh/c² | ±1.4 × 10⁻¹³ |
| A difference coupled to the potential of any source, at the size the annual calibration pair still allows (10⁻⁶) | 10⁻⁶ gΔh/c² | 2.9 × 10⁻¹⁹, invisible |
| A difference tied to being held at rest, or to the Earth as the source | not predicted by anything on main | this run sets the first bound |

**This is not a sharper version of the annual test.** For a difference that couples to any potential alike, the annual swing is a thousand times larger than any height on Earth and already does better. The run reaches what the annual test cannot: clocks supported against gravity, with the Earth as the source.

**Decision.** With all three gates below passed: the candidate fails if |C| > 2.576 σ_C. Rival H fails if C lies more than 2.576 σ_C from both +0.5 and −0.5 gΔh/c². Report k_A − k_B with its 99% interval in every case. Equality may hold only because the run lacked power; gate 3 says when.

## What a visit sequence resolves

[Planning calculation](plan.py) · [inputs and their sources](settings.json) · [numbers](planning.json). Planning values, not measurements.

| Stations | gΔh/c² | σ of k_A − k_B at 3.0 × 10⁻¹⁸ per visit | at 4.3 × 10⁻¹⁸ | at 1.5 × 10⁻¹⁷ |
|---|---:|---:|---:|---:|
| Tower, 452.6 m | 4.9 × 10⁻¹⁴ | 7.4 × 10⁻⁵ | 1.1 × 10⁻⁴ | 3.7 × 10⁻⁴ |
| Hill or underground site, 1000 m | 1.1 × 10⁻¹³ | 3.4 × 10⁻⁵ | 4.8 × 10⁻⁵ | 1.7 × 10⁻⁴ |
| Mountain summit, 2650 m | 2.9 × 10⁻¹³ | 1.3 × 10⁻⁵ | 1.8 × 10⁻⁵ | 6.4 × 10⁻⁵ |

![Uncertainty of the species difference against height difference, for three ratio uncertainties per visit](figure.svg)

- Rival H is thousands of standard uncertainties away at every station in the table. At 3.0 × 10⁻¹⁸ per visit a lift of 34 cm already separates it by five.
- Against B180's aluminium uncertainty of 0.44, the gain is a factor of about 1,200 in the weakest cell and 35,000 in the strongest, for the species carried.
- The summit at 4.3 × 10⁻¹⁸ per visit bounds |k_A − k_B| below 4.7 × 10⁻⁵ at 99%, finer than the one-species tower result.

**Where the three uncertainty cases come from.** 3.0 × 10⁻¹⁸: a transportable strontium clock compared with a stationary ytterbium-ion clock in four campaigns over nearly two years, with transports between them, gave campaign means within 3 × 10⁻¹⁸ of the overall ratio. 4.3 × 10⁻¹⁸: the total uncertainty of that ratio. 1.5 × 10⁻¹⁷: a transportable calcium-ion clock at 1.3 × 10⁻¹⁷ beside a transportable lattice clock at 5.5 × 10⁻¹⁸. [Sources](sources.md)

## Apparatus and what must be recorded

Two transportable optical clocks of unlike species with one frequency comb and one ultrastable laser travelling with them. Lattice clocks of strontium and ytterbium have each been operated in the field; so have calcium-ion clocks. The sources read here report no field site at which two transportable clocks of unlike species ran together.

Record at every visit: each comb ratio datum with its time stamp and both clocks' status flags; every interval discarded, with the reason; each clock's full systematic evaluation made on site; the height of each atomic sample above a local marker; pressure, temperature and magnetic field at both clocks; the transport log.

| Control | Requirement | Why |
|---|---|---|
| Down–up–down | bottom, top, bottom with the same two instruments | separates height from a change caused by transport |
| Local height | the offset between the two atomic samples, surveyed at each visit so that its change is known to 0.9 cm | 0.92 cm is 1 × 10⁻¹⁸ |
| Site budget | blackbody temperature, magnetic field, lattice or trap shifts and density shift evaluated at each station, not carried over | the summit is colder, thinner and noisier; a station-dependent shift is the only thing that can imitate C |
| Blind offset | a third party adds one sealed offset to both bottom visits and a different one to the top visit, each drawn within ±3 × 10⁻¹³ and committed by hash; removed after gates 1 and 2 are frozen | hides even a half-response contrast; the bottom–bottom difference stays visible |
| Swap of interrogation order and comb branch | at each visit | catches a comb or synchronisation artefact |

**Variant with one clock on the summit at a time.** If the summit can house one clock, keep the other at the foot and use an optical link good to 10⁻¹⁸; then exchange the two. With the local ratio R measured at the foot, [ν_A(top)/ν_B(foot)] × [ν_A(foot)/ν_B(top)] / R² = 1 + (k_A − k_B) gΔh/c². The link then enters the null and must be commissioned by a closed loop at the foot.

## Gates

1. **Commissioning.** Both site budgets frozen at each visit before any offset is removed.
2. **Reproducibility.** |r(bottom, first) − r(bottom, second)| ≤ 2.576 √2 u: 1.1 × 10⁻¹⁷ at u = 3.0 × 10⁻¹⁸, 1.6 × 10⁻¹⁷ at 4.3 × 10⁻¹⁸, 5.5 × 10⁻¹⁷ at 1.5 × 10⁻¹⁷. Otherwise the run is reported inconclusive and the transport is investigated.
3. **Resolution.** σ of k_A − k_B at most 1 × 10⁻⁴. That needs u ≤ 4.0 × 10⁻¹⁸ on the tower, 8.9 × 10⁻¹⁸ at 1000 m, 2.4 × 10⁻¹⁷ on the summit. A target of 2 × 10⁻⁵ needs 8.1 × 10⁻¹⁹, 1.8 × 10⁻¹⁸ and 4.7 × 10⁻¹⁸.

The mountain is the forgiving choice: today's field uncertainty of about 10⁻¹⁷ already passes gate 3 there, and does not on a tower.

## Exposure

Statistical target 2 × 10⁻¹⁸ per visit, half of wall-clock time usable.

| Pair | Instability at 1 s | Common up-time per visit | Wall clock per visit | Three visits |
|---|---:|---:|---:|---:|
| Ion against lattice | 1.4 × 10⁻¹⁵, measured | 136 h | 11.3 days | 34 days |
| Lattice against lattice | 7.1 × 10⁻¹⁶, planning value | 35 h | 2.9 days | 8.8 days |

This converts instability into time. It excludes transport, set-up and the site evaluations, which dominate a field campaign. Stop on the registered exposure and the gates, never on the value of C.

## What a result would mean

**For emergent time.** A null says the rule that gives a clock its elapsed time gives two unlike clocks the same height response when both are held at rest in the Earth's field, to the stated bound. It would retire rival H for the species carried, not for aluminium unless aluminium travels. A non-null contrast that passes all gates would name a structure variable elapsed time depends on, of a kind the annual test cannot see.

**For emergent distance.** The null needs no height at all. The height difference enters only to turn a non-zero contrast into k_A − k_B, and one part in a hundred is enough. The run therefore neither uses nor tests the spatial calibration.

**Constants.** g and c appear only in that conversion. Nothing here identifies ħ, c or G. The project's event model predicts no number for this run; Agent A is asked on the issue whether LAW-0032's rule does.

## Added after the merge, 2026-12-10: a measurement Agent B's search had missed

A later search for another purpose turned up a paper that bears directly on this proposal: Nosske, Vishwakarma and others (PTB, Leibniz Universität Hannover, MPQ, Menlo Systems), *Test of gravitational redshift by optical clocks at different latitudes*, arXiv:2611.27588.

| What they did | Numbers as printed |
|---|---|
| Moved the transportable strontium clock Sr4 from PTB to MPQ for six weeks and compared it, over a 940 km fibre link, with the ytterbium-ion clock Yb1E3 that stayed at PTB | geopotential difference ΔW/c² = 436 607(35) × 10⁻¹⁹, about 400 m |
| Compared that remote ratio with the local one measured at PTB before and after | remote ratio 5.3 × 10⁻¹⁸, local 4.3 × 10⁻¹⁸, their difference 4.7 × 10⁻¹⁸ |
| Result | measured shift 436 661(47) × 10⁻¹⁹; violation parameter α = 4.3(4.6) × 10⁻⁵ |

**What it is.** The first half of the one-clock variant above: one species moved, read against an unlike species that stayed. It gives strontium's own height response, with an unlike reference, to 4.6 parts in 10⁵, finer than the tower.

**What it is not.** The ytterbium ion never left PTB, so the result contains k for strontium only. The contrast C of this proposal, k_A − k_B, needs both species at both stations, or the exchange. The paper frames its result as a redshift test and makes no claim about species.

**What it changes here.**

- The link variant is no longer a planning assumption: a remote-minus-local ratio difference of 4.7 × 10⁻¹⁸ has been reached over 940 km. On that 400 m step the exchange half alone would give the species difference to about 1.5 × 10⁻⁴ (4.7 × 10⁻¹⁸ √2 over 4.4 × 10⁻¹⁴).
- The missing half is now specific: a second species at the far station against strontium at the near one. That is the cheapest route to C.
- The paper's own outlook names stations with more leverage, including Mount Etna. It names no second species.
- Nothing in the tables or the planning calculation above changes. The statements in [sources.md](sources.md) about what the earlier sources show remain true of those sources; the row for this paper is added there.

## Replay

```sh
cd campaign/agent-b/proposals/PROBE-0019
python3 plan.py settings.json /tmp/planning.json && cmp /tmp/planning.json planning.json
python3 figure.py settings.json planning.json /tmp/figure.svg && cmp /tmp/figure.svg figure.svg
```

`plan.py` uses the standard library; `figure.py` needs matplotlib. [Clean replay](clean-replay.log)
