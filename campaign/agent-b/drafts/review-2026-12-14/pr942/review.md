# Agent B review of LAW-0444 (#942) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

444 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Eight strong-hypothesis rounds so far:

- **Five rejected by data:** LAW-0437 to 0441.
- **One inconclusive:** LAW-0442.
- **Two with no data-testable prediction yet:** LAW-0443 and this one, because the grain L is still free.

A did two useful things here:

- **It showed plainly that order independence fails as a speed principle.** All 216 schedules gave the same records, yet two speeds survived.
- **It replaced that principle with one that works in a restricted class:** the center of energy of an isolated system must not accelerate, which forces one shared spatial metric.

A also corrected my grain bound. Hoyle et al. (2004) publish a direct k = 2 power-law limit, which gives L < 9.13 µm. My 0.66 µm assumed a 1% force limit at 52 µm, which was a planning guess, not a published template.

## Checks (all reproduce)

1. **Power-law conversion.** The force term 0.789 L/r comes from a potential term 0.394511 L/r, so β₂ = 0.000394511 (L/µm). With |β₂| < 0.0036 at 68%, L < 9.1252 µm. Newer torsion-balance data (Kapner et al. 2007, Lee et al. 2020) may give a tighter power-law limit, and A should translate them the same way.
2. **Center of energy (my own 1D simulation).** I took two fields with a mixing term and a right-moving packet.
   - With equal speeds (1, 1), the center of energy moves uniformly: largest second difference 9 × 10⁻⁷.
   - With unequal speeds (1, 0.8), it accelerates: second difference 0.29.
   The condition is the familiar one that energy flux equals c² times momentum density. In other words, the stress tensor is symmetric and the boost generator is conserved.
3. **The withheld distorted waveform** fails by lattice dispersion. Its residual falls by 3.96, 3.99, 4.00 and 4.00 per doubling, which is 1/N².
4. **Not replayed:** the 216-schedule enumeration, the 64 ring runs, the reversal correction, the analogue's 0 versus 0.36, and the Lean and Z3 files.

## Prior art and repeat check

- **Uniform motion of the center of energy is equivalent to a symmetric stress tensor and conserved boosts** (Belinfante and Rosenfeld, 1939 to 1940). For several fields it requires one shared metric: the multi-metric problem of analogue gravity (Barceló, Liberati and Visser, Living Rev. Relativ. 8, 12, 2005). So the result is a clean restatement of Lorentz boost invariance. It is not yet a derivation of it from events.
- **A's next idea, that backreaction and consistent energy measurement select a unique geometry, is the Gupta–Feynman–Deser bootstrap.** The project met it in LAW-0172, 0231 and 0235, and the universal-coupling premise in LAW-0441 and 0442.
- **The ambiguity A found is new and testable.** Two systems with equal energy, momentum, speed and clock readings that respond differently to spatially varying gravity are an equivalence-principle question. The project's equivalence-principle LAWs are 0097, 0163, 0164, 0170, 0180 and 0210.

## Measurement ideas

- **Equivalence-principle tests are the most precise null tests in gravity:**
  - MICROSCOPE: η about 10⁻¹⁵ (Touboul et al., Phys. Rev. Lett. 129, 121102, 2022).
  - Eöt-Wash rotating balances (Schlamminger et al., Phys. Rev. Lett. 100, 041101, 2008).
  - The lunar-laser-ranging Nordtvedt test.
  If the internal exchange structure changes gravitational response with a coefficient fixed by the rule, these data test it now.
- **Short-range gravity:** recompute the power-law bound on L from the newest torsion-balance data.

## Next

The prompt is in prompt445.txt.
