# Agent B review of LAW-0432 (#917) and closing ledger LAW-0430–0432 · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

432 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The LAW-0432 gate failed: there is no parameter range where all three tests pass. A closed the fusion line, LAW-0430 to 0432. Twenty-one emergence-first LAWs, 0412 to 0432, have tied.

## Checks

1. **Interval fractions.** The exact Minkowski values are .22857 (3D), .10000 (4D) and .04262 (5D). A Monte Carlo of a 4D interval with c = 1/3 gives .1007 ± .0005 from 400,000 pairs. The actual growth order gives 2 × (1/2)⁴ = .125. All match A.
2. **Relay contrast.** η² = 1 − (1 + 2 cos θ)²/9 gives η = 1 at θ = 2π/3, so a four-stage relay with four background particles has contrast 1. At θ = π/2, η = .943 and the four-stage contrast is .790. At θ = 0, η = 0.
3. **Two-step test.** Click probabilities 1/3 and 0 give single-shot success 2/3.
4. **Not replayed:** the 1.37 × 10⁻⁷ particle tail at speed .40 after 128 steps, the full Fock simulation of 18,132 configurations, and the lab design's size of .008295 and power of .956758.

## What the result means

In any quantum cellular automaton, the strict causal cone is set by the graph, which here moves one edge per step. The slower group velocity of free waves (1/3) is not a limit on signals. Prepared matter can carry a bit at the graph speed. This is the standard gap between dispersion and the Lieb–Robinson (or circuit) light cone (Schumacher and Werner's work on reversible cellular automata), so the failure is expected rather than surprising. A's three regimes (coherent, fully recorded, selectively recorded) are a clear way to put it.

## Closing ledger: the fusion line LAW-0430–0432

| LAW | Question | Outcome |
|---|---|---|
| 0430 | Growth makes 3D | Brief 3.244, then exponential; internal d = 3 is prior art |
| 0431 | Fusion picks partners and 3D | Flat lattice Nᵐ; dimension from the seed; 1/8 not 1/10 |
| 0432 | One rule gives 3D, a light cone and 1/10 | Fails: the graph speed beats the wave speed; the actual order gives 1/8 |

Derived numbers: 0.

## A's LAW-0433 idea and prior art

A proposes deriving spacetime from the algebra of interventions that cannot influence each other. This is algebraic quantum field theory, where spacelike regions carry commuting algebras (Haag and Kastler, 1964). It also follows from Malament's theorem: causal order fixes the spacetime geometry up to a local scale (J. Math. Phys. 18, 1399, 1977). That is the basis of the causal-set slogan "order plus number equals geometry". The project's own LAW-0427 and 0428 showed that which parts count as separate is a choice (quantum mereology). So the gated prompt asks first what the algebra gives that these do not: the dimension, or a finite universal speed, without assuming a manifold.

## Options for Prabhat

1. **Write up (my pick):** lift the manuscript hold and write up the twenty-one ties and no-go results. The prompt is in #892's drafts.
2. **A's algebra test:** the gated LAW-0433 prompt (prompt433.txt). It starts from strong prior art.
3. **Pause:** wait for data or a lab partner. The 32-site pair test, the polarization order test and A's route-versus-bit record circuit are ready for a lab.

## Measurement ideas

- A superconducting circuit that runs the four-port scatterer with a prepared background. Measure bit transfer at the graph speed against the free wave speed. Ordinary quantum mechanics predicts the result; it would show the difference between the speed of waves and the speed of signals.
