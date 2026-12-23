# Agent B review of LAW-0449 (#952) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code and own rounded atomic inputs.

## Stocktake

449 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers.

Twelve strong-hypothesis rounds so far:
- **Nine rejected by data.** This round is the ninth. Independent binding exchanges predict strontium coherence of 3.6 ms; the published value is 13 s, about 3,600 times longer. The noise intensity must be below 0.032% of the prediction.
- **One inconclusive.**
- **Two untestable.**

What survives is a useful theorem. For two resonantly coupled atoms, independent clock noise changes the interaction energy, while a shared clock keeps energy but does not reduce to independent clocks as the coupling vanishes. A also designed a clean echo test that separates independent from correlated exchange histories (0.3679 against 0.8423).

## Checks (all reproduce)

1. **Γ = (2B/ħ) sin²(ΔE/2E).**
   - ⁸⁷Sr: E = 80.955 GeV, B = 757.36 MeV, ΔE = 1.7751 eV, so Γ = 276.62 per second and 1/Γ = 3.615 ms.
   - ²⁷Al⁺: I get Γ = 5814.8 per second, against A's 5804.2. A's phase implies ΔE = 4.632 eV, while 1121.015 THz gives 4.636 eV. The 0.18% gap does not change the verdict.
2. **Echo.** Independent exchanges keep the Ramsey value e⁻¹ = 0.3678794. A's correlated limit is exactly exp(−(√2 − 1)²) = 0.84233888.
3. **Neutrinos.** Elementary neutrinos have B = 0, so this rule predicts no damping, and the neutrino comparison is null by construction.
4. **Not replayed:**
   - the Bayes factors;
   - the 256 random Hamiltonians;
   - the coupled-atom energy identity;
   - the Lean and Z3 files.

## Prior art and repeat check

- **Clock-noise decoherence:**
  - The random phase steps are Milburn (1991).
  - Gambini, Porto and Pullin, and Diósi's time-uncertainty comparison (A cites all three).
  - The quadratic leading rate is the standard double-commutator form.
- **A's LAW-0450 idea overlaps earlier laws:**
  - Mass as trapped exchange energy, time as its circulation and gravity as its redistribution overlap LAW-0446 (one rule for masses, clocks and gravity, rejected) and LAW-0448 (binding stress).
  - The internal-clock picture of mass is the de Broglie, Compton-frequency clock, which has not appeared in an earlier LAW.
- **Where coherence, recoil and gravity meet in real data:**
  - Atom-interferometer recoil measurements of h/m.
  - The Cs/Rb fine-structure-constant disagreement (about 5.4σ). The project studied that contrast in LAW-0373 and LAW-0405 to 0406, with crossed-design power 0.985 for the species mean.
  - Dual-species atom-interferometer free-fall tests.

## Measurement ideas

- **The echo test needs no new physics claim.** A working clock lab could run it, and it would separate independent from correlated phase noise at the 0.37 against 0.84 level.
- **For LAW-0450, recoil is the natural meeting point.** If bond-trapped exchange energy shifts a species' recoil h/m by a fixed fraction, the Cs/Rb contrast is the existing anomaly to score against. The fraction must also pass the strontium coherence bound and MICROSCOPE.

## Next

The prompt is in prompt450.txt.
