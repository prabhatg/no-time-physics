# T16 · Equal source–A records at first detection, different source–B phases

Two simulated routes have the same probability of a far first click and the same complete source–A quantum state among those clicks. Their signed source–B readings differ by **0.0286709**. The prespecified discrimination threshold was 0.02. An exact-arithmetic certificate establishes the result for a pair within 10⁻¹³ of the printed hopping coefficients.

## What was selected and what was predicted

T15 showed that moving a route pair from a fixed-time receiver to a continuously monitored chain changed its source–A readings. T16 searched on that monitored chain itself. The search excluded both T15 arm families. Every launch starts in S, with two three-site arms leading to a 32-cell chain. All chain cells have the same click rate κ=0.5 in units of J/ℏ. The first click at cells 1–2 counts as near, and a first click at cells 3–32 counts as far. An observer using these labels needs no external arrival-time cutoff.

The search used only the far-click probability F, signed source–A phase Q_A, A population p_A, and the probability of a zero outcome in A's analyzer, p0. That zero probability equals the spectator B population. With positive rates fitted independently on two isolated reference specimens, each locked Q_A gives the same rest-based prediction to the precision shown. The first family pair and first starting point met the selection cuts. The selection used 46 optimizer residual evaluations plus refinement. The four-number lock was fixed before reading the held-out signed source–B phases. [Frozen protocol](T16_protocol.md) · [A-only search](selection_A_only.csv) · [Route lock](locked.csv) · [Separate calibration](calibration.csv)

| At the printed controls | R1 | R2 |
|---|---:|---:|
| Upper and lower arm words | AB. and A.B | .BA and B.A |
| Near first click, per launch | 0.643452391327 | 0.643452391327 |
| Far first click, per launch | 0.356547608673 | 0.356547608673 |
| Far source–A signed phase Q_A | 0.266769847585 | 0.266769847585 |
| Far A population p_A | 0.284256036216 | 0.284256036216 |
| Far A analyzer zero p0 | 0.249143884342 | 0.249143884342 |
| Far source population p_S | 0.466600079442 | 0.466600079442 |
| Rest-calibrated B forecast | 0.394073705933 | 0.394073705933 |
| Far source–B signed phase Q_B | **0.419519351170** | **0.390848452231** |
| Q_B minus forecast | +0.025445645237 | −0.003225253702 |
| F × Q_B, per launch | 0.149578621452 | 0.139356080996 |

The signed R2-minus-R1 difference is −0.028670898939 for conditional Q_B and −0.010222540455 per original launch. All conditioning uses the full set of far first clicks. The spectral calculation gives unit eventual collection and zero surviving dark mass on either locked route. Both routes therefore also have the same near-click probability at the exact match. Their internal near-click states were recorded separately and are outside the matching conditions. [Primary score](primary.csv) · [All readings](readings.csv) · [Dark modes](dark.csv) · [Raw near/far matrices](density.csv)

## Why this is a complete source–A match

At each receiver site the bipartite graph enforces opposite phase classes for S and either probe. In the gauge where amplitudes on one color are multiplied by i, the no-click generator is a real matrix. The purely real diagonal loss in that generator preserves this property. Tracing over receiver sites therefore gives zero real S–A and S–B coherences at every gate and after integrating over click times.

Trace out position and B. In the one-excitation sector, the remaining modes have basis vacuum, S, A. The vacuum probability is p0, the material weight is p_A, the source weight is 1−p_A−p0, and the only possible off-diagonal entry is the S–A coherence fixed by Q_A and the zero real quadrature. Thus the matched variables specify every outcome of a measurement confined to those source and A modes of the **far** subensemble, including its per-launch weight. The isolated B marginal is also fixed by p0 in this sector. The distinguishing observable measures the off-diagonal S–B coherence jointly. At the printed route centers the conditional source–A trace distance is 1.32×10⁻¹⁴. [Source–A marginals](marginals.csv) · [All analyzer distributions](analyzers.csv)

## Exact witness and independent checks

The decimal controls have a maximum observed coordinate mismatch of 1.25×10⁻¹⁴. A separate rational contraction argument proves an exactly equal four-coordinate pair exists inside the stated box with four varying controls. The common far mass is positive. Throughout the two enclosures the **absolute Q_B gap lies in [0.0286708929471990, 0.0286709049315427]**. Consequently any model assigning one B phase to this common source–A state and far probability must miss at least one route by 0.0143354464735995. The certified per-launch gap is at least 0.0102225389469444. [Certificate derivation](certificate/README.md) · [Control boxes](certificate/boxes.csv) · [Contraction and gap bounds](certificate/contraction.csv)

The primary calculation integrates the no-click covariance with a real-Schur Lyapunov solve. A second calculation builds the original complex Hamiltonian with a different indexing and integrates near/far flux over doubling time windows out to 65536 ℏ/J. Its largest difference across all 36 raw complex matrix entries was 2.21×10⁻¹⁴ or less. A third calculation integrates eigenmode pairs directly to infinite time and agreed within 1.35×10⁻¹³. Exact modular rank checks exclude dark states at both printed locks. A blank route delivered far mass 0.3236383 with zero probe responses within tolerance; detaching the receiver gave unit survival. A separate symmetric control has exact nonzero dark mass 1/30. All 48 primary validation checks passed. [Checks](checks.csv) · [Finite-window data](windows.csv) · [Independent modal integration and dark tests](modal_audit/README.md) · [Replay](README.md)

The assumptions include the graph, prescribed material exchanges, real hopping, source preparation, phase orientation, Markov monitoring and its calibrated per-time rate, the quantum evolution law, and the action/time units in the evaluator and isolated rest pulses. Conditioning on a physical first click removes the fixed gate from the observable. Conventional timed open-system quantum mechanics predicts the same result. This comparison rules out a universal B-phase function of this apparatus's far probability and source–A marginal. It leaves open descriptions that retain other route records or additional degrees of freedom, and supplies no derivation of physical time or spatial distance.

![Source–A match and source–B split at the far first click](T16.svg)
