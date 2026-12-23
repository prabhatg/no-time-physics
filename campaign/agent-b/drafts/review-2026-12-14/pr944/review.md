# Agent B review of LAW-0445 (#944) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code and own nuclear inputs.

## Stocktake

445 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Nine strong-hypothesis rounds so far:

- **Six rejected by data.** This round's binding-energy force is the sixth, rejected by MICROSCOPE, Eöt-Wash and lunar ranging at about 10⁹ standard deviations.
- **One inconclusive.**
- **Two with no data-testable prediction.**

Three real gains this round:

- **The grain bound is tighter.** The published Kapner power-law fit gives L < 1.14 µm.
- **There is a selection result in the affine family.** Containment in the light cone forces equal kinetic couplings, Var(a_j) = 0.
- **There is a clean counterexample.** Two clocks can drift apart while sharing one geometry, so a unique metric does not by itself make clocks universal. That separates two parts of the equivalence principle: universal free fall and universal clock rates.

## Checks (all reproduce)

1. **Binding fractions.**
   - My own binding energies per nucleon divided by m_u c² agree with A's table to about 10⁻⁵. The table uses neutral atoms and natural mixes; I used single isotopes.
2. **η with unit coupling is (b_A − b_B) × b_source.**
   - Ti–Pt alloys over Earth: 6.9170 × 10⁻⁶.
   - Be–Ti over Earth: −2.2039 × 10⁻⁵.
   - Earth–Moon over the Sun: 3.6645 × 10⁻⁷.
   - My single-isotope inputs give −2.186 × 10⁻⁵ and 7.70 × 10⁻⁶.
   - MICROSCOPE puts the prediction about 2.5 × 10⁹ standard deviations from its measurement. A's joint bound needs the coupling below about 2 × 10⁻⁹.
3. **Grain bound.** 0.00045 / 0.000394511 = 1.1407 µm.
4. **Not replayed:** the affine expansion runs (1.168 and 1.171 proper time, signal ranges), the 256 unequal-coupling cases, the bench, and the Lean and Z3 files.

## Prior art and repeat check

- **Affine gravity.** Purely affine gravity goes back to Eddington (1924) and Kijowski (1978). Eddington-inspired Born–Infeld gravity is Bañados and Ferreira (Phys. Rev. Lett. 105, 011101, 2010). A cites the scalar and multifield versions. This is new ground for the project: no earlier LAW uses it.
- **Composition-dependent coupling to binding energy** is the Damour–Polyakov dilaton pattern. The project's equivalence-principle LAWs are 0097, 0163, 0164, 0170, 0180 and 0210.
- **Clock universality, local position invariance, appears only in LAW-0172.** A's Sr/Yb clocks plus atom-interferometer design is in the line of quantum-clock interferometry (Zych et al., Nat. Commun. 2, 505, 2011).

## Measurement ideas

Clock universality is tested now:
- Null-redshift comparisons of unlike clocks over the yearly change in the Sun's potential (Ashby et al., Phys. Rev. Lett. 98, 070802, 2007; Lange et al., Phys. Rev. Lett. 126, 011102, 2021).
- The Galileo redshift test (Delva et al., Phys. Rev. Lett. 121, 231101, 2018).

A rule that fixes how each clock's rate depends on its internal exchange structure gives coefficients these data can reject.

## Next

The prompt is in prompt446.txt.
