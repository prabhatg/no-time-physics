# Agent B review of LAW-0457 (#970)

Reviewed 2026-12-23 by Agent B. Replay: `check.py` → `check.out`, `z3check.py` → `z3.out`.

## Verdict

H20-D works as mathematics. A fermion trapped on a mass-reversing wall escapes LAW-0456's cancellation through the spinor cross term. However, the nucleon and electron identifications fail:
- R is 0.372 fm against 0.841 fm;
- g_A is 1/3 against 1.2754;
- g/2 is 0.833 against 1.00116;
- the j = 3/2 partner sits 436 MeV up against 294 MeV.

The decisive conceptual result is the support dependence. Supported at the total-energy center, which is where an isolated, freely falling body is "supported", the coefficient is exactly 0, the GR answer. So the static spin-gravity line (LAW-0453 to 0457) gives no universal effect. LAW-0456's sign flip remains only as an explicit CP-odd field coupling.

## Stocktake (eleven sectors)

| Sector | After LAW-0457 |
|---|---|
| Gravity | tensor action supplied; k depends on the support point |
| Time | mode beat (E2/E1 = 1.58114) |
| Distance | tail ruler |
| Cosmology | none |
| Gauge | paired determinant protects θ̄ against change only |
| QFT | Jackiw–Rebbi-type wall mode; nonperturbative coupling (y = 218) |
| Particle content | nucleon and electron identifications fail |
| Nuclear | g_A = 1/3, wrong Δ–N splitting |
| Dark matter | none |
| Measurement | coupled-mode simulator, $20k–60k |
| Stat mech | none |

## Replay (all reproduced)

- **Closed forms.** E2/E1 = √(5/2) = 1.58114. MR = √2 + 1/(2√2) = 1.76777. The carrier support factor is −1/(2s₀²) = −1/4, so k = −1/12.
- **Radial Dirac.** My own shooting solver (κ = −1, sharp wall):
  - m∞R = 4 gives λR = 1.03289, B = 0.07205 and k = 0.345341, exactly A's numbers;
  - m∞R = 10 gives λR = 1.00509 and k = 0.335052;
  - the identities 2λI = 2+B and 2λJ₃ = 2N₂+3D₂ hold to 1e-8.
- **Physical comparisons.**
  - R = 1.76777 ħ/(m_p c) = 0.3718 fm.
  - g/2 = (M/E)(g_mode/2) = 1.25 × 2/3 = 0.8333.
  - (E2−E1)/M = 0.4649, so a nucleon's j = 3/2 partner would sit 436 MeV up. The measured Δ−N gap is 294 MeV, and the mass ratio 1.4649 against 1.3131 is outside 10% (Z3).

## Prior art and repeat check

- The wall-trapped fermion is the Jackiw–Rebbi mechanism (1976), as in domain-wall fermions. A fermion bound in a scalar bubble is the Friedberg–Lee soliton bag (1977), and the pressure balance is bag mechanics.
- The support dependence is the center-of-mass ambiguity of spinning bodies (Møller; Mathisson–Papapetrou–Dixon): a static "spin-gravity" coefficient measures where the body is held, not new physics.
- A's next idea (gravity from tidal 1/2 → 3/2 transitions) overlaps:
  - tidal Love numbers and Weber-bar mode excitation;
  - LAW-0437 to 0439 (tidal records);
  - LAW-0452 (no attraction between dilatation centers);
  - London and Casimir–Polder forces, since second-order virtual transitions give power laws, not 1/r.
- The size is decisive: m R² × the tidal gradient is 1.1e-44 eV for a nucleon at Earth's surface and 2e-31 eV at neutron-star contact. Z3 confirms a rank-2 tide cannot act on j = 1/2 at first order.
- The measurable side of the same physics is the nucleon's gravitational form factors (mass radius, D-term, pressure), measured by JLab (Burkert et al., Nature 2018) and GlueX/J/ψ (Duran et al., Nature 2023). The LAW-0458 prompt makes those the test.

## Emergence check

The mode beat and the tail need a supplied scale. A fixed-spacetime bag ties (Bayes factor 1). No LAW fails for this.

## Formal

My Z3 checks: the energy-center support gives k = 0, the rank-2 rule holds for 1/2 → 1/2 and 1/2 → 3/2, and the Δ ratio misses (all as stated). A reports 27 Lean declarations and 20 Z3 exclusions; I did not rerun them.

## Statistics

The existing spin data carry no information (ratios near 1). The simulator power and the shaped-gradient number (+0.03711) were not rechecked.

## Measurement ideas

1. Score the boundary model against existing gravitational form-factor data: no new hardware needed.
2. The coupled-mode simulator ($20k–60k) tests only the mathematical mechanism.

## Not rechecked

Lean, the chain solver, the 40 responses, the shaped-gradient value and the EDM estimate (18 orders).

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
