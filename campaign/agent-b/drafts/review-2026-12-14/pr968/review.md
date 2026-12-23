# Agent B review of LAW-0456 (#968)

Reviewed 2026-12-23 by Agent B. Replay: `check.py` → `check.out`, `prof.py` → `prof.out`, `z3check.py` → `z3.out`.

## Verdict

H19 builds a real self-bound lump: Coleman's Q-ball condition is met, and four of seven profiles sit below breakup. The opposite phases protect θ̄ against changes. However:
- the "selection" b = 1/2 is the conformal sound speed c_s² = 1/3 imposed, so the three numbers (c/√3, Δ = 2m₀, 18.35%) are one choice;
- the gauged charge is right-handed isospin;
- its quality bound is the known axion-quality problem.

A's most useful finding is the surface identity. With charge weighting, the lump's interior spin-gravity response cancels against its boundary. The sign-flip prediction (k_p = +0.638, k_n = −0.638) stays open: existing data give Bayes factors of about 0.99.

## Stocktake (eleven sectors)

| Sector | After LAW-0456 |
|---|---|
| Gravity | Einstein action supplied; the lump gravitates by its total energy |
| Time | relative phase clock (S₋*S₊ reports 2φ) |
| Distance | tail ruler in penetration lengths |
| Cosmology | none |
| Gauge | U(1)_T3R, anomaly-free; θ̄ protected against change, not set |
| QFT | Q-balls, strings |
| Particle content | lumps exist; no observed mass ratio |
| Nuclear | spin fractions decide the pair signals |
| Dark matter | neutral Q-balls are a known dark-matter candidate (not tested) |
| Measurement | Xe/H and Xe/He pairs ($40k pilot, $220k full) |
| Stat mech | none |

## Replay (all reproduced)

- **Q-ball condition.** m₀² = μ²(1+b), the minimum of 2V/F² is μ² at F = v, K = 4bμ² and V′(v) = μ²v.
- **Sound speed.** c_s² = b/(1+b), so c_s² = 1/3 holds only for b = 1/2 (Z3 unsat otherwise). Then Δ/m₀ = 2 and μ/m₀ = √(2/3), a binding of 18.3503%. Z3 confirms binding for every b > 0.
- **Profiles.** My own thin-wall shooting, with log-spaced initial offsets from the false-vacuum turning point:

| ε | Q | E/Q (units of μ) | r_half | A |
|---|---|---|---|---|
| 0.15 | 4325.26 | 1.05729 | 9.612 | 4325.24, 1.05729, 9.616 |
| 0.30 | 651.62 | 1.11333 | 4.764 | 651.62, 1.11333, 4.763 |
| 0.50 | 179.39 | 1.17907 | 2.770 | 179.39, 1.17907, 2.764 |

  All three lie below the free threshold m₀/μ = 1.2247.
- **Pair signals.** With signed gyromagnetic ratios (Xe-129 and He-3 are negative), Xe129/H gives −2.400 nHz, Xe129/He3 −2.066 nHz and He3/H −0.918 nHz, all matching A.
- **Anomalies.** For X = (1, −1, 1, −1) on (u_R, d_R, ν_R, e_R), the SU(3)²X, Y²X, gravitational, X³ and YX² anomalies all vanish. Z3 shows the assignment is unique for u = 1.

## Prior art and repeat check

- The sextic Q-ball potential is the Friedberg–Lee–Sirlin and Coleman class.
- X is U(1)_T3R of left-right models, which overlaps the project's Spin(10) line (LAW-0407 to 0411).
- The protection obstruction and the 9.22 TeV tolerance are the 1992 axion-quality problem (Kamionkowski–March-Russell; Holman et al.; Barr–Seckel). A cites a recent axion-quality paper.
- The Bogomolny string T_n = πv²|n| is Abrikosov–Nielsen–Olesen, and E² = 2πTJ is the open-string Regge relation (A calls it standard).
- A's next idea (a quantized spin-carrying boundary) overlaps spinning Q-balls, whose angular momentum is quantized as J = nQ (Volkov–Wöhnert), the MIT bag, and the chiral bag / Cheshire Cat principle, where charges split between bulk and surface. The LAW-0457 prompt asks A to say what is new beyond the chiral bag.

## Emergence check

The relative phase gives a clock and the tail gives a ruler, but both need a supplied reference scale. A Q-ball field on a fixed spacetime ties (Bayes factor 1). No LAW fails for this.

## Formal

My Z3 checks: b is unique for c_s² = 1/3, binding holds for all b > 0, and the anomaly assignment is unique (all unsat). A reports 28 Lean declarations and 18 Z3 exclusions; I did not rerun them.

## Statistics

The existing-data ratios (0.99 to 1.0) carry no information on the sign. The two-stage power of 0.9915 was not rechecked.

## Measurement ideas

1. The Xe129/H pair in liquid-state comagnetometry, the largest sign-flip contrast.
2. The Xe129/He3 gas pair.
3. A rotating two-component condensate analogue of J = nQ.

## Not rechecked

Lean, the vortex solver and nonlinear rivals, the lattice axial-charge inputs, Hg and Rb shell fractions, and the cluster g_ae bound.

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
