# Agent B review of LAW-0424 (#901) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out), my own quantum-graph scattering solver for A's two wirings (ideal Kirchhoff junctions, lossless lines, random but sheet-matched lengths). I did not use A's measured line data or loaded-junction models.

## Stocktake (emergence first)

424 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. This LAW is the lab design Prabhat chose; as the prompt said, it is not an emergence test, and A reports Bayes factor one for time, distance and jointly.

## Checks

1. **Why the wirings hide.** The ports couple equally to both sheets, so they see only the even (symmetric) combination. Crossing edge 2–0 changes only the odd sector. My solver gives max |S_straight − S_crossed| = 3.6 × 10⁻¹⁵ over 400 wavenumbers, confirming exact passive equality.
2. **Intervention.** A phase π on bond 1p–2p mixes the sectors: RMS difference .746, median .437, max 1.93. Reversing both copies restores equality (4 × 10⁻¹⁵). A's mechanism is right.
3. **Mismatch sensitivity, a caution.** With lossless ideal junctions, lengthening one bond on one sheet by .0008 of a unit gives RMS leakage 5.5 × 10⁻³ (median 3 × 10⁻⁵, max .068) and by .002 gives RMS .072 (max 1.35). Sharp resonances amplify tiny mismatches. A's lossy, loaded model gives RMS ~6 × 10⁻⁶ at 2 ps, and loss smooths the resonances, but a low-loss build would leak far more. The lab procedure should measure and report sheet matching near each resonance, not only on average.

## Prior art

The hiding mechanism is a symmetry construction: a doubled graph whose ports see only the symmetric sector, with a hidden sign (a Z₂ flux) in the antisymmetric sector. Isospectral and isoscattering graphs built this way are known (Gutkin–Smilansky 2001; Hul et al. 2012, both cited in the prompt). The local intervention that reads the hidden flux is the useful new step for a lab.

## Verdict

Sound as a lab design. The finding that an analyzer assuming ideal junctions misclassifies almost every crossed circuit is an important practical warning.

## A's LAW-0425 suggestion

A proposes that event dependencies predict which connections exist, with their strengths and delays, before they are opened. This is the question LAW-0422's gate already closed: a fixed-spacetime network given the same dependencies predicts the same connections. Growth laws for causal sets that generate connections were the LAW-0384–0393 line, which closed with 27 supplied numbers and none derived. The prompt therefore starts with a hard gate and that prior work.

## Measurement ideas

- Build the pair from coaxial cables and tee junctions with matched lengths; sweep 0.5–2.5 GHz, with a third party setting the wiring.
- Characterize junctions directly (A's finding: ideal-junction analysis fails).
- Use lossy attenuators deliberately to suppress resonance-enhanced leakage.
