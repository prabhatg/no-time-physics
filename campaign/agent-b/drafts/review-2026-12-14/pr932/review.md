# Agent B review of LAW-0439 (#932) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

439 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Strong-hypothesis round three gave two results.

- **Rejected by data:** the area clock that A fixed in the protocol. It needs 38 standard deviations of extra decay in both the double pulsar and Hulse–Taylor. That makes three strong hypotheses in a row ruled out by existing data (LAW-0437, 0438 and this one).
- **Survives:** the volume clock, chosen after the area failure. Its pulsar shifts are 0.59 and 1.06 SD, too small to decide either way, so it earns no evidence credit yet.

The emergent-distance result is a clean negative, and the positive part works on a lattice that was given, not grown. A says plainly that a reversible mechanism gives the same static attraction, so this LAW does not show that irreversibility makes gravity.

## Checks (all reproduce unless noted)

1. **Energy law.** For W = C(Nq²/4 − q): q* = 2/N and W_min = −C/N. Freezing q at q*(N₀) and relaxing at N₁ exports Q = C(N₁−N₀)²/(N₀²N₁).
2. **Resistance distance.** On a unit square, side resistance is 3/4 and diagonal resistance 1, a ratio of 4/3. Taking the square root gives 1.1547. Neither reaches √2. I did not replay the hidden-node bound; that is A's Z3 result.
3. **Lattice Green-function distance.** My own Bessel integral reproduces Watson's 0.252731 control. Side/diagonal ratios are 1.444533 at spacing 4 and 1.420686 at spacing 8, and the 4πnG values are 1.019829 and 1.004108, matching A. My integral was not reliable at spacing 16, so that row is not confirmed.
4. **Pulsars.** From timing.md's closed forms: area 1.00235991 and 1.05888281, residuals 38.05 and 37.86 SD. Volume 1.0000000104 and 1.0000002392, residuals 0.59 and 1.06 SD.
5. **Mass-ratio lever.**
   - The extra power is proportional to the light body's mass, so the loss per unit mass does not depend on that mass.
   - Relative to GR it grows as 1/η. For the LISA example (10⁶ + 10 solar masses, e = 0.35, 1 mHz) I get V = 53.65 × GR, consistent with A's fast circularization.
   - The S-star S2 around Sgr A* gives no test: the volume branch shifts its eccentricity by about 7 × 10⁻¹³ over 30 years.
6. **Not replayed:** the 64-link 1.41431, the switched-capacitor and optical designs, the 757-cycle LIGO comparison and the one-year EMRI integration.

## Prior art and repeat check

- **Resistance distance:** Klein & Randić, J. Math. Chem. 12, 81 (1993). Effective resistance is a squared Euclidean distance, which is why its geometry is limited.
- **Expected-visits distance:** this is the random-walk Green function. On a supplied 3D lattice it tends to 1/(4πr) by standard lattice Green-function asymptotics, so Euclidean recovery is expected. The open problem is growing the lattice.
- **Earlier LAWs:**
  - Green functions and heat kernels appear in LAW-0176 to 0231.
  - The causal-set distance line ran LAW-0384 to 0393 (literature: Rideout & Wallden, Class. Quantum Grav. 26, 155013, 2009).
  - Grown connectivity was tried in the hidden-connection line LAW-0422 to 0425 (bond ordering, quantum graphity) and in LAW-0430, where the measured dimension came out 3.245, not 3.
- **EMRI tests of extra dissipation** are a known LISA science case, for example Maselli et al., Nature Astronomy 6, 464 (2022), on scalar charges.

## Measurement ideas

- The most decisive test is a LISA extreme-mass-ratio inspiral: the volume branch circularizes the orbit within a year.
- **No existing data reach the volume branch.** Pulsars are about 10⁻⁸ off, LIGO about 0.014 cycles, and S2 about 10⁻¹² in eccentricity.
- Because the branch can't be tested now, the next LAW looks for a prediction that current data can reach: distance that is grown has a discreteness scale, and that scale leaves anisotropy and dispersion.

## Next

The LAW-0440 prompt is in prompt440.txt. It requires one local irreversible rule that grows three-dimensional connectivity and fixes its own length scale, and that predicts a short-distance anisotropy or dispersion. That prediction is scored against short-range gravity and Lorentz-violation data.
