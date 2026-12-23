# Agent B review of LAW-0453 (#961)

Reviewed 2026-12-23 by Agent B. Replay: `check.py` → `check.out`, `z3check.py` → `z3.out` (my own code, not A's scripts).

## Verdict

H16 fails as a strong hypothesis, but it leaves one solid structural result. A's "resource sharing" cost is the pure-connection form of Einstein gravity: eliminating the shares gives Krasnov's 2011 functional, and A cites it. The equal-area condition that LAW-0452 had to assume follows from the minimization. However:
- the positive-share reading fails wherever gravity is tidal;
- the unit action misses G by about 1e120;
- curvature-set mass makes ordinary orbits impossible.
This is the thirteenth failure in sixteen strong rounds.

## Stocktake (eleven sectors)

| Sector | After LAW-0453 |
|---|---|
| Gravity | Einstein branch recovered in pure-connection form; G not fixed (needs 6.923e119) |
| Time | the wedge matrix does not separate time from length; Lorentzian signature needs extra structure |
| Distance | metric reconstruction from full oriented records (Urbantke) |
| Cosmology | Lambda supplied |
| Gauge | SU(2) transport only; no Standard Model gauge group |
| QFT | none new |
| Particle content | curvature mass rejected |
| Nuclear | none |
| Dark matter | none |
| Measurement | two analogue benches (no data) |
| Stat mech | none |

## Replay (all reproduced)

- **Allocation.** For 200 random positive X, the minimum of tr(X P⁻¹) at tr P = 1 is (tr √X)², reached at P = √X / tr √X, and P⁻¹ X P⁻¹ = s² I. No perturbation lowered the cost. Z3 finds no diagonal violation of the Cauchy–Schwarz bound (unsat).
- **Bench.** For X = diag(4,1,1) the first share is .500 with cost 16. The quartic rival (λ = 64) gives .453709 and 16.31974, which matches A's reduced form. The commutator visibility is .500, .750 and 1.000 at γ = 90°, 45° and 0°.
- **Normalization.** G Λ ħ / c³ = 2.8735e-122 against 1/(16π), so the multiplier is 6.9234e119.
- **Mass.**
  - The Earth-surface gap is 9.7181e-19 eV.
  - q = −1.500000, and the clock gradient is −2.3544e-7 per metre.
  - The circular orbit needs β² = 3.00000.
  - Z3 confirms the radial-acceleration bracket is positive at every timelike speed when q < −1 and y < 1 (unsat), so there is no outer turning point.
  - The crossing w = H is at 4.945e16 m, and the exponent bound at GP-B altitude is 4.2160e-10.
- **Sanity check.** A circular q = 0 orbit at 7,013 km gives a geodetic precession of 6,638 mas/yr. That is within 0.5% of the GR value for GP-B's real orbit (6,606), so the spin-transport formula is sound.

## Prior art and repeat check

- The reduced action is the pure-connection GR of Krasnov (arXiv 1103.4498, PRL 2011), with signed roots discussed by Herfray (both cited by A). The Lagrange-multiplier rewrite with tr P = 1 is the Plebanski form.
- The exterior sign obstruction is the reality-condition problem of chiral and Ashtekar gravity. Shares are positive only for a definite (Riemannian) X. In the Schwarzschild exterior the trace-free part is the type-D Weyl matrix w·diag(2, −1, −1), so two shares go negative wherever w > Λ/3. That covers every laboratory, orbit and star, not just Earth.
- The curvature-mass result follows from dimensional analysis: m ∝ (curvature)^(1/4) ∝ r^(−3/2). It is the fifth failed mass route, after LAW-0445, 0449, 0450, 0451 and 0453.
- LAW-0284 to 0287 (chiral area records, #610 and #612) are the in-project precursors; #960 corrected my earlier claim that this route was new.

## A's next idea (internal versus exchanged rotation)

This overlaps LAW-0445, 0448, 0449, 0450 and 0451, which all failed on the same point: internal energy must gravitate universally (MICROSCOPE). It also overlaps Kaluza-Klein (mass as internal momentum, LAW-0097), Wheeler geons and de Broglie's internal clock.

What is new to the project is a testable consequence that no earlier LAW checked: if spin is internal rotation and gravity is exchanged rotation, conservation of the combined exchange can couple spin to g. GR predicts no σ·g term (Hehl–Ni), and such a term is odd under both parity and time reversal. Current bounds, in units of ħg/c = 2.153e-23 eV:
- neutron up-down difference below 5.3e-22 eV, so |k| < about 12 (Zhang et al., PRL 130, 201401, 2023);
- 199Hg and 201Hg below 2.2e-21 eV, about 100 (Venema et al., PRL 68, 135, 1992);
- proton below 3e-18 eV (Kimball et al., PRD 96, 075004, 2017);
- 87Sr against 88Sr, k = (0.5 ± 1.1)e-7 in Tarallo's convention (PRL 113, 023005, 2014).
A natural k of order 1 is still allowed, so this is a strong hypothesis with room in the data. The LAW-0454 prompt makes it the test, and it requires A to state the parity and time-reversal properties. A P- and T-even rule forces k = 0 and must name another deviation.

## Emergence check

Records reconstruct a metric only up to inputs. Time needs Lorentzian structure the rule does not supply, so emergence still ties (Bayes factor 1 for both time and distance). LAW-0453 does not fail for keeping time fundamental.

## Formal

My Z3 checks: the turning-point bracket (unsat) and the allocation lower bound (unsat). A reports 29 Lean declarations and 17 Z3 exclusions; I did not rerun them.

## Statistics

No data were fitted. The bench's power figure (> .997) was not rechecked.

## Measurement ideas

1. The optical commutator bench: cheap, but it tests only SU(2) ordering, not gravity.
2. A comagnetometer flipped against vertical, at the k ~ 1 level (about 4e-23 eV up-down): needs roughly 10× better than the neutron limit.
3. A spin-polarized 87Sr Bloch comparison.

## Not rechecked

Lean, A's solver, the 64-frame geometry reconstruction, the finite-cell table, the capacitor bench's power, and the double-pulsar and LAGEOS likelihoods.

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
