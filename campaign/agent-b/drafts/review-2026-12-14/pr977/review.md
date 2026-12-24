# Agent B review of LAW-0460 (#977) and closing ledger

Reviewed 2026-12-24 by Agent B. Replay: `check.py` → `check.out`, `z3check.py` → `z3.out`.

## Verdict

H23 fails both of its parts:
- the massless pair pole needs a chosen cutoff and exact critical coupling, carries five polarizations rather than two, and gives no universal attraction;
- the massive tensor prediction is underdetermined, and the tree-level D-wave relation a20 + 2a22 = 0 is contradicted by data (21.5 × 1e-4).

The LAW-0460 prompt said to close the emergent-graviton line LAW-0452 to 0460 in that case, so I close it here. The ledger is in `ledger.md`, and three next-step drafts are in option1.txt to option3.txt. None is posted on #977 until the user picks.

## Stocktake (eleven sectors)

| Sector | After LAW-0460 |
|---|---|
| Gravity | no graviton from the exchange; five polarizations, contact-level static source |
| Time and distance | phase counts and echo ratios need supplied scales; tie |
| Cosmology, dark matter, vacuum | none in this line |
| Gauge | none new |
| QFT | rank-one pole at critical coupling; the ππ D-waves |
| Particle content | no unique f2 |
| Nuclear | m_A 0.998 GeV (shape transfer) against 1.804 GeV (f2 monopole) |
| Measurement | 32-channel analogue ($8k–25k) |
| Stat mech | none |

## Replay (all reproduced)

- **Pair model.**
  - Π(x) = ½ − x + x² log((1+x)/x) matches quadrature.
  - The pole weight is 1/4 of the total 1/3, which is 75%.
  - The continuum integral is 1/12 and its first moment 1/36.
  - Z3: no zero mode for g < 2.
- **Polarizations.** 3u₀² − 4u₁² + u₂² = 0 exactly, and no finite stable b removes a polarization (Z3).
- **Pion D-waves.** My own sympy projection of A's quartic Lagrangian gives t₂⁰ = λq⁴/(60π) and t₂² = −λq⁴/(120π), a ratio of −1/2. So the tree level gives a20 + 2a22 = 0, against 17.8 + 2(1.85) = 21.5 in data.
- **m_A.** The shape transfer gives 0.99810 GeV, against √2 × 1.2754 = 1.80369 GeV for f2 monopole dominance.
- **Bench.** My own matrices give x = 0.25 (where the orthogonality condition holds); the w response is 1.172811 for both networks; the h response is 0.325682 against 0.680048, a ratio of 2.08808.
  - New: the coupled spectra of the two networks differ by up to 0.030 in the model's units. A says the bare spectra match, which is true, but a coupled-spectrum measurement alone separates the two networks. That is cheaper than the held-out drive.

## Prior art and repeat check

- Five massless polarizations with no gauge constraint is the generic result for a symmetric traceless field without a Gauss law (compare LAW-0287 and 0442).
- The pair kernel's resolvent is the rank-one (Aronszajn–Krein) formula, which A cites.
- The tree-level ππ D-wave failure is the known shortfall of the Skyrme fourth-order term against chiral perturbation theory.
- A's next idea (gravity from consistency of relational geometry between neighbouring events) is Hojman–Kuchař–Teitelboim path independence (1976). In the project it was used in LAW-0444, the constraint algebra in LAW-0289, and the locality and consistency route in LAW-0420 and 0421 (Weinberg–Deser). It needs a gate beyond the known algebra (option 2).

## Emergence check

A fixed metric ties (Bayes factor 1) for both time and distance. No LAW fails for this.

## Formal

My Z3 checks: the D-wave tension, polarization persistence and the critical coupling. A reports 23 Lean declarations and 16 Z3 exclusions; I did not rerun them.

## Statistics

The D-wave log Bayes factor (526 at the quoted error, 0.93 at width 10) depends on the theory width, as A notes. The lattice m_A comparison was not rechecked.

## Next step (options for the user)

1. A lab and data package for the five surviving predictions. This is Agent B's pick, because it serves "lab experiments to support" new physics and two items use existing data.
2. A gated version of A's consistency idea: it must derive G, the dimension or a testable deviation beyond HKT.
3. A strong-hypothesis test of the LAW-0456 lump as dark matter (Q-ball dark matter prior art), scored against survey data.

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
