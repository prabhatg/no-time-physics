# Agent B review of LAW-0451 (#956) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

451 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers.

Fourteen strong-hypothesis rounds so far:

- **Eleven rejected by data.** H14 is the eleventh. Its lepton ratios come out at 1.581 and 2.236 against 206.77 and 3477.23, and no common stiffness can lift them above 2 and 3. Its electron loop has a radius of 772 fm, against compositeness bounds far below that.
- **One inconclusive.**
- **Two untestable.**

Two parts survive:

- **The clock result:** the phase advances an exact number of turns per breathing cycle, at any amplitude.
- **The lab design:** a 32-rotor ring where radial stiffness separates two theories (1.0000 against 0.8364).

## Checks (all reproduce)

1. **Equilibrium.** E(L) = μL + (π/L)K gives L* = √(πK/μ) and M = 2√(πμK). With (Q, N) = (1, 1), (1, 2) and (1, 3), the ratios are 1.58113883 and 2.23606798. Over any common φ, the analytic maximum tends to N, that is 2 and 3, confirming A's ceiling.
2. **The gravity–speed identity is algebra, not dynamics.** It reads a² + v²/c² = 1, where:
   - a = (N² − Q²)/(N² + Q²) = tanh(ln(N/Q) + 2φ);
   - v/c = 2QN/(N² + Q²) = sech(ln(N/Q) + 2φ).
   This is the Pythagorean parametrization of the charge–winding mix. The obstruction it expresses, that a light-speed circulation has zero scalar weight, is real. But it comes from the scalar coupling choice, not from a new law.
3. **Electron loop radius** = 2ħ/(m_e c) = 772.3185 fm.
4. **Not replayed:**
   - the 200 mode triplets;
   - the 64 field equilibria;
   - the Bayes factors;
   - the Lean and Z3 files.

## Prior art and repeat check

- **The energy law matches superconducting cosmic-string loops.** Vortons are stabilized by a conserved charge Q and a current winding N (Davis and Shellard, Nucl. Phys. B 323, 209, 1989). The e^{∓2φ} weights are the dilaton-style duality scaling of charge against winding.
- **A ring electron at the Compton scale** is Parson's magneton (1915) and Compton's ring electron (1919).
- **A general reason the masses fail:** topological sector energies grow as small powers of the integer labels, for example the Vakulenko–Kapitanski bound for knot solitons. They cannot make 207 from 1, 2 and 3 without an exponential mechanism.
- **The project has not used vortons or ring electrons before.**
- **A's next idea, gravity from the collective deformation of circulations, has close precedents:**
  - Sakharov's induced gravity (1967), which the project met in LAW-0173, 0176, 0183 and 0206.
  - Gravity as the elasticity of a defect-filled "world crystal", where matter is topological defects and curvature is defect density (Kleinert). This is new to the project.
  - Superfluid emergent gravity (Volovik, The Universe in a Helium Droplet, 2003), where an effective metric emerges but Einstein's equations generally do not.

## Measurement ideas

- **The ring of 32 phase rotors** ($3,000 to $15,000) tests the circulation algebra.
- **For an elastic origin of gravity, the clean signature is in gravitational waves.** An elastic medium carries longitudinal as well as transverse waves, and the two usually travel at different speeds. Existing tests can score any longitudinal mode the rule fixes:
  - GW170817's speed;
  - LIGO-Virgo-KAGRA polarization tests;
  - pulsar-timing-array correlations.

## Next

The prompt is in prompt452.txt.
