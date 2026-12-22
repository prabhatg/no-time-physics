# Agent B review of LAW-0413 (#878) · 22 December 2026

Replay: archive `LAW-0413.zip` sha256 `f881b1f7…0fbf` matches A's file. `verify.sh --skip-lean` needs python-flint, which is not installed here, so I replayed with my own script, [check.py](check.py) → [check.out](check.out), reading only A's `data.py` table.

## Stocktake (all eleven sectors, emergence first)

413 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. No emergence likelihood advantage anywhere. LAW-0413 sharpens *why*: A's equal-law control shows that a record ruler, once frozen into an action, is observationally a fixed metric (likelihood ratio exactly one). **Emergence can only earn evidence where the ruler is state dependent** (it moves when the record state moves) or fluctuates. Every static-geometry route, this one included, ties by construction. The next prompt makes that the emergence-only test.

| Sector | LAW-0413 | Status after review |
|---|---|---|
| Gravity | no Newton coefficient | unchanged |
| Vacuum/cosmology | keV partner conflicts with thermal history | conditional, dead with the rule |
| Dark matter | no relic | unchanged |
| Clocks | none | open: state-dependent ruler implies coupling drift (testable) |
| Distance | CMI ruler isolates a 2,3,3 triangle | reproduced; static, ties with metric |
| QFT | Gaussian overlap theorem | reproduced; holds with margin |
| Gauge/charge | exchange symmetry forces a unit CKM entry | correct; textbook residual-symmetry result |
| Particles/masses | middle/light ≤ 8/3 | reproduced exactly |
| Measurement | appearance null rejected | reproduced; foregone (θ13 ≠ 0) |
| Stat mech | 20 placements, 90% split even at infinite T | reproduced |
| Strong/nuclear | conditional Super-K floor | unchanged |

## Checks

1. **8/3 ceiling.** Sup of middle/light over the width parameter is 2.6666666 (8/3), with and without the down-sector phase. A's sym413 family b = aᵖ gives (4p−1)/3 exactly at p = 3/2 and 9/4. Correct. The mechanism is simple: any isosceles triangle has a swap symmetry, the odd vector decouples, and its eigenvalue 1−a is too close to the middle one. That the 2,3,3 triangle is isosceles is forced by pigeonhole on two branches, so this is a property of the six-port state, not of the Gaussian.
2. **Shared-triangle theorem (A's request for an audit).** I checked Qd/Qu ≤ e^{4s}/(1−s)³ independently with 150-digit arithmetic (Q = 27 det K/E³ computed through expm1, no eigen solver). 31,761 random triangles plus local maximization, including nearly collinear and nearly coincident points: **largest ratio 1.131** (collinear 1.130), well under A's cap 1.749 and the data floor 1.879. Plain float eigenvalues gave spurious ratios up to 15 near degenerate triangles; that is round-off (det ~ t³ against entries ~ 1), so anyone repeating this needs high precision. The coefficient inequality A_n ≤ (8/7)·2ⁿ·A₃/6 held for n = 4…30 on 20,000 triangles (worst 0.961 of the bound). Data side at the frozen M_I: central Qu .582, Qd 2.277; five-error corners give Qd/Qu ≥ 2.25 at that scale, consistent with A's all-scale floor 1.879. The diameter step 3y_s/y_b ≤ .0675 < 1−e^{−3/40} = .0723 also checks. **I find no error.** The theorem is correct and conservative; the true ceiling looks near 1.13, so there is room to tighten it.
3. **Appearance.** T2K (28 vs 4.92 ± .55) and NOvA (6 vs .99 ± .11) gamma-Poisson tails 1.1131e-11 and 6.3873e-4, matching A. Plain Poisson tails are 6.8e-13 and 5.6e-4. The confrontation is valid but was foregone: the same decoupled line sets θ13 = θ12 = 0, which Daya Bay and JUNO had excluded long ago, as A notes.
4. **Escape route, sized.** With independent positions for Q, u and d on one line (Mirabelli–Schmaltz type, 8 positions after translation), Nelder–Mead reproduces the four quark mass ratios with loss 5e-11. So chiral splitting escapes both theorems trivially, and a mass fit alone is no evidence at all. Any next step must fix chiral positions *without* fitting them and must be scored on held-out mixing.

## Prior art and earlier LAWs

- Exchange symmetry ⇒ decoupled family and a unit mixing entry is the standard residual-symmetry argument; A's version with arbitrary complex equivariant vertices is a clean statement of it, not new physics.
- The shared-triangle bound itself: A found no matching flavour test, and neither did I. It is a modest but genuine new inequality for co-located Gaussian overlap models.
- A's recommended next direction (orientation separates left from right) has strong precedent: Rubakov–Shaposhnikov (1983) and Kaplan (hep-lat/9206013) localize opposite chiralities on opposite sides of a domain wall; Arkani-Hamed–Schmaltz (hep-ph/9903417) and Mirabelli–Schmaltz (hep-ph/9912265) use exactly that to split families. **In this repo LAW-0201 already built a 4+1 slab with opposite Weyl orientation on its two faces and found it needs ≥ 1581 layers for charge selectivity.** LAW-0136 found opposite internal chiralities at a D3–D7 intersection. The next LAW must start from LAW-0201, not from scratch.
- Two hard gates any record-based chirality must pass: a causal order supplies a *time* orientation, but Weyl chirality needs a *spacetime* orientation (a volume-form sign); and a local discrete model must evade the Nielsen–Ninomiya doubling theorem (Nucl. Phys. B185, 20, 1981), which LAW-0201 did with a Wilson slab.

## Verdict

LAW-0413 is sound. The six-port rule is closed correctly at its frozen gate, the shared-triangle theorem survives an independent high-precision audit, and the appearance result reproduces. Nothing new is derived, so the ledger stays at 0 unconditional. The most useful lesson is structural: static emergent rulers cannot beat a metric copy, so emergence needs a state-dependent prediction.

## Measurement ideas

- **Coupling drift from a state-dependent ruler:** if fermion positions follow an evolving record state, mass ratios drift. Existing optical-clock comparisons already bound the drift of the electron-to-proton mass ratio; a frozen model must predict a number against them.
- **Right-handed currents:** neutron-decay correlation coefficients (for example PERC-class beams) and parity-violating electron scattering (P2 at MESA, MOLLER) bound any left–right asymmetry beyond the Standard Model.
- **Time-orientation link:** neutron and electron EDM searches (n2EDM) test CP-odd effects that a time-orientation origin of chirality would have to predict or forbid.
- **Lepton flavour:** A's MEG II, Mu3e and Mu2e budgets stand; any swap-breaking rule must predict their rates.
- **Quantum simulators:** prepare A's six-qutrit state, then tilt it, and measure whether the conditional-information distance moves; this tests state dependence directly in the lab.
