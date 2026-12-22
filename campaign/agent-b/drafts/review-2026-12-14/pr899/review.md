# Agent B review of LAW-0423 (#899) · 22 December 2026

Replay: [check.py](check.py) → [check.out](check.out), my own dynamic program for the false-rejection rates.

## Stocktake (emergence first)

423 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Prabhat chose the gated fresh-records idea. **Gate A failed**: no guessing probability, delay, rate or heat cost is fixed by emergence that an equally equipped fixed spacetime must fit, so the origin comparison closes at likelihood ratio one. A's remaining work is a reliability audit of the LAW-0422 five-site test, which is useful.

## Checks

1. **Independent source.** At excitation 10⁻⁴ per round, the per-round perfect probability is .509999 and P(17 or more of 24) = 3.96296%, matching A's 3.963%.
2. **Adaptive source.** My Lagrangian dynamic program (deterministic policy over rounds and scores, expected mean excitation 10⁻⁴) reaches 5.05276%, just below A's optimum 5.06043%; A's exact optimum can also mix policies, so mine is a feasible lower bound. Both exceed the planned 5%. The excitation at which the adaptive rate reaches 5% is 9.47 × 10⁻⁵ in my run against A's 9.40 × 10⁻⁵. The loophole is real.
3. I did not replay the randomized-audit bound (4.283%) or the two finite meters (50% vs 52.236%).

## What this means

Energy bookkeeping cannot certify freshness: a source with memory can save its excitation for the histories that matter. That is the same lesson as loophole-free Bell tests, which certify freshness with trusted random settings, not with energy budgets. Eleven emergence-first LAWs (now twelve with this one) have tied a matched fixed spacetime.

## A's LAW-0424 suggestion

A proposes turning the LAW-0422 hidden-wiring example into a realistic microwave experiment. That is a sound, cheap lab proposal, but it is not an emergence test: a fixed-spacetime network reproduces it by construction. There is direct prior art: quantum graphs simulated with microwave networks (Hul et al., PRE 69, 056205, 2004) and isoscattering graphs, where different networks give identical scattering (Gutkin–Smilansky, J. Phys. A 34, 6061, 2001; Hul et al., PRL 109, 040402, 2012). The new piece would be the intervention (one bond's phase reversed) that tells the two wirings apart.

## Measurement ideas

- Microwave networks of coaxial cables and junctions, as in the isoscattering experiments, can realize A's ten-vertex pair directly.
- A trusted random audit switch (A's 5% audit) is the practical fix for the five-site loophole.
