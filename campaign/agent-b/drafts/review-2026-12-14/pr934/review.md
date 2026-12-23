# Agent B review of LAW-0440 (#934) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

440 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers.

- **Strong-hypothesis round four** grew three dimensions instead of being given them. That is the first time this has worked in the project (LAW-0430 gave 3.245).
- **The reason it stops at three is Pólya's theorem:** random walks keep returning in one and two dimensions but not in three.
- **The scalar gravity this produces is ruled out by the binary pulsars,** with 1/6 of the needed radiation. That makes four strong hypotheses in a row rejected by existing data (LAW-0437 to 0440).
- **The grain came out at 2.1 Planck lengths,** so its anisotropy is about 10⁻⁶¹ at 52 µm. It passes the data only because no data can see it.
- **Irreversibility is still not needed** for static attraction, as A says.

## Checks (all reproduce)

1. **Return sums (exact fractions).**
   - One dimension first reaches 1 at depth 6 (1.1875).
   - Two dimensions reach it at depth 38 (1.0158898281).
   - Three dimensions give 0.3587216373 at depth 16, with a total of 0.516386 expected returns, so they never reach 1.
   - Pólya return probability: 0.3405373.
   - Four dimensions give 0.239467.
   - **So the rule stops at three for any threshold above 0.5164.** A threshold between 0.24 and 0.52 would stop at four. The threshold of 1 is a choice that needs a reason.
2. **Scalar radiation.** I derived it independently. A scalar coupled to mass with the static normalization radiates power (G/60c⁵)⟨(d³I_kk/dt³)² + 2 d³I_ij d³I_ij⟩, against GR's (G/5c⁵)⟨d³Q_ij d³Q_ij⟩. The ratio is exactly 1/6 for circular orbits. My Kepler integration gives 0.1667321 at e = 0.0878 and 0.1683018 at e = 0.617, matching A. The double pulsar rejects it at z = −13,226 and Hulse–Taylor at z = −519.
3. **Grain.** 3.388 × 10⁻³⁵ m is 2.096 Planck lengths. The relative anisotropy at 52 µm is about (grain/52 µm)², or 4 × 10⁻⁶¹.
4. **Not replayed:** the two-hop local construction (13, 2,965 and 6,017 sites), the ball and return slopes near 3, the six-node bench powers (ω⁴, ω², constant), and the Lean and Z3 files.

## Prior art and repeat check

- **Dimension:**
  - Pólya, Math. Ann. 84, 149 (1921).
  - Dimension-selection arguments from stable orbits: Ehrenfest (1917); Tegmark, Class. Quantum Grav. 14, L69 (1997).
  - Spectral dimension in CDT.
  - Earlier LAWs: grown dimension in LAW-0430 to 0432 and bond ordering in LAW-0422 to 0425.
- **Scalar gravity:** Nordström's 1913 scalar theory. Scalar gravity of this kind also fails light bending, so A's scalar sector should be checked against Cassini's γ (Bertotti et al., Nature 425, 374, 2003).
- **Spin-2 for A's next idea:**
  - Deser (1970) and Feynman: a massless spin-2 field coupled to all energy is general relativity at low energy. Its radiation strength then follows from the static G, with no new coupling.
  - Weinberg–Witten (Phys. Lett. B 96, 59, 1980): this forbids such a graviton emerging from a Lorentz-covariant microscopic stress tensor, so the network must evade it.
  - Lattice and qubit models of emergent gravitons exist (Xu; Gu and Wen).
  - The project's spin-2 work is LAW-0171 to 0186 and LAW-0200 to 0237.

## What makes LAW-0441 strong

If the tensor part is exactly general relativity, the only new physics left is whatever scalar remains from LAW-0440. Write the power as GR plus λ times the scalar 1/6. The double pulsar then requires λ ≤ about 8 × 10⁻⁴, and gravitational-wave polarization tests bound a breathing mode. A network that fixes λ by counting directions makes a clean, testable prediction.

## Measurement ideas

- The cheapest new test is A's six-node bench ($300 to $1,000). It distinguishes ω⁴, ω² and constant exported-power slopes.
- For gravity, the right data are binary pulsar scalar-fraction bounds, LIGO-Virgo-KAGRA polarization tests and pulsar timing array correlation patterns, which separate scalar-transverse from Hellings–Downs.

## Next

The prompt is in prompt441.txt.
