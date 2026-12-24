# Agent B review of LAW-0458 (#972)

Reviewed 2026-12-24 by Agent B. Replay: `check.py` → `check.out`, `z3check.py` → `z3.out`.

## Verdict

H21's direct tidal route fails, as A shows: a tidal vertex alone gives contact terms, and transitions are far too small to see. The stronger conjecture gets a massless collective mode, but only by setting the uniform cost exactly to zero, and a 1% offset gives it mass. The tensor completion also forces a cell size of a few Planck lengths, and the literal nucleon is rejected by its D-term (0 against about −3.4 to −3.9).

What survives:
- a clean analogue prediction: the released resonance (1119.71 Hz against 844.05 Hz at a 1 kHz unit);
- the line ratio 0.153 against 0.241.

The next step is to make the zero cost a symmetry. Spontaneous Lorentz breaking is one way around Weinberg–Witten, and it is testable if the breaking is observable.

## Stocktake (eleven sectors)

| Sector | After LAW-0458 |
|---|---|
| Gravity | massless mode only by tuning; tensor projectors supplied; cell of ≤3.64 Planck lengths |
| Time | two-line clock (0.470151) |
| Distance | attenuation and angular rulers |
| Cosmology | none |
| Gauge | none new |
| QFT | the second-order shift −19/60 |
| Particle content | the literal nucleon rejected |
| Nuclear | D = 0 against lattice −3.87 ± 0.97 |
| Dark matter | none |
| Measurement | analogue array, $15k–45k |
| Stat mech | none |

## Replay (all reproduced)

- **Gaps and overlaps.** The gaps √5−√2 = 0.821854 and √10−√2 = 1.748064 give the clock ratio 0.470151. The overlaps are 0.027351 and 0.113666 (weighted 0.091110 and 0.595161), so the line ratios are 0.153084 (weighted) against 0.240626 (scalar). The second-order shift is −19/60.
- **Release formula.** Sympy confirms the partial fractions of 1/K_h exactly. The direct calibration gives C = 0.551093, √D R = 1.122546, β = 0.508647, range/R = 0.89083 and strength (4/3)β = 0.678196.
- **Finite inertia.** My own three-coordinate normal-mode check with 1% common inertia gives modes 0, 1.11971 and 12.89461, which is 1119.71 Hz, matching A.
- **Planck bound.** R ≤ √(24 C₀) Planck lengths: 3.637 (direct) and 1.493 (stress).
- **Z3.** The released gap always lies strictly between the clamped gaps.

## Prior art and repeat check

- Clamped resonances turning into antiresonances on release is standard coupled-oscillator and metamaterial response.
- A tidal vertex giving only contact terms at criticality is expected, since the vertex is longitudinal.
- The massless pole needs exact zero cost. A symmetry that protects it is Goldstone's theorem. For a massless spin-2 composite, Weinberg–Witten (1980) forbids it when a Lorentz-covariant conserved stress tensor exists. There are three ways around this: emergent gauge redundancy, a graviton that is a fluctuation of the geometry itself, or spontaneous Lorentz breaking. The last is the Goldstone graviton:
  - Bjorken;
  - Kraus–Tomboulis (2002);
  - bumblebee gravity (Kostelecký–Samuel; Bluhm–Kostelecký);
  - Einstein-aether theory.
- A's next idea ("no preferred absolute rotational configuration") is the Lorentz-breaking route. In the project it overlaps:
  - LAW-0281 and 0282 (the Weinberg–Witten gate for composite-tetrad gravity, with no dynamical evasion shown);
  - LAW-0335 and 0369 (the graviton as a fluctuation of the order's geometry, with part of the theorem in Lean);
  - LAW-0170 to 0230 (preferred-frame and PPN tests);
  - LAW-0283 to 0287 (the rank-2 U(1) constraint);
  - LAW-0441 to 0443.
- **Correction:** my first version of the prompt called Lorentz breaking "the only door" and assumed its violation is observable. It is one of three routes, and in some models the violation is hidden at leading order, so the corrected prompt asks A to derive observability.
- The D-term comparison is sound. A finite-thickness wall needs a pressure node, which CLAS reconstructs near 0.6 fm.

## Emergence check

The two-line clock and the attenuation ruler need a supplied scale and graph. A fixed spacetime with the same oscillators ties (Bayes factor 1). No LAW fails for this.

## Formal

My Z3 checks: the released gap lies in the clamped interval, an offset breaks masslessness (toy), and R < 4 Planck lengths for C₀ ≤ 0.6 (all unsat). A reports 26 Lean declarations and 22 Z3 exclusions; I did not rerun them.

## Statistics

I did not recheck A's D-term and radius likelihoods or the analogue power (above 0.99).

## Measurement ideas

1. The analogue release test, the cleanest mechanism check ($15k–45k).
2. The weak-line ratio, 0.153 against 0.241.
3. For H22: gravity-sector Lorentz-violation data already exist.

## Not rechecked

Lean, the 832 angular overlaps, the 16-state drive integration and the matter Yukawa table.

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
