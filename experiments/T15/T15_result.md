# T15 · A first-click detector separates routes that matched at a fixed gate

**The T14 pair lost its A match when read by a permanent first-click detector.** At the primary detector rate, a far click occurred on **50.0753%** of R1 launches and **52.1683%** of R2 launches. Conditioned on those clicks, A's signed reading was **+0.113127** on R1 and **+0.039197** on R2. The difference of **+0.073930** exceeds the frozen matching tolerance of 0.005. B distinguished the routes by **+0.094187**. B's separation alone cannot test the sufficiency of a shared A record here, because the new A records already differ.

| Detector and route | Acceptance per launch | A signed Q | A excitation | A analyzer zero probability | B signed Q |
|---|---:|---:|---:|---:|---:|
| T14, 32-cell chain at gate 16, R1 | 0.746379 | +0.076567 | 0.158255 | 0.240939 | +0.399248 |
| T14, 32-cell chain at gate 16, R2 | 0.746379 | +0.076567 | 0.158255 | 0.240939 | +0.381178 |
| T15, far first click, R1 | 0.500753 | +0.113127 | 0.147938 | 0.286138 | +0.287840 |
| T15, far first click, R2 | 0.521683 | +0.039197 | 0.171878 | 0.264328 | +0.193653 |

T14's B gap of +0.018070 had fallen below its own 0.02 threshold. With first-click detection the B gap exceeded 0.02, but the A match was lost. Both acceptance floors passed. Of the 12 paired differences in the frozen score, only the agreement of X_A and the separation of Q_B passed. The A analyzer's positive, zero and negative outcome probabilities give further ways to distinguish the routes. The primary Q analyzer yielded (0.413494, 0.286138, 0.300367) on R1 and (0.387434, 0.264328, 0.348238) on R2. The separate rest-phase law evaluated at each new A reading predicted B=+0.169236 and +0.058776. Those are two different single-interval predictions because the A inputs already differ. [T14 fixed-gate result](../T14/T14_result.md) · [Imported lock](T14_locked.csv) · [Far readings](far.csv) · [All analyzer probabilities](analyzers.csv)

## What changed at the detector

The initial state, contacts, three hopping strengths on each route, and finite chain came directly from T14. Every chain cell now monitors the carrier, with material-blind rate κ. Each launch ends on its first click. A click in the first two chain cells is a near result; a click in the remaining 30 is far and accepted. The jump preserves the superposition of S, A and B on the clicked cell. Distinct click locations and times are recorded by the environment, so their density matrices add without interference. A trial recorded as near cannot contribute a later far click. T14 instead measured chain occupancy at a prescribed time, allowing a carrier to revisit the chain before readout. This transfer changes the measurement and the conditioning ensemble together.

Write R_x for extraction of all three amplitudes at chain cell x. The no-click generator in units of J=ℏ=1 is K=−iH−κP_chain/2. On the decaying, detector-visible subspace, the launch density has time integral X solving KX+XK†=−ρ_launch. The raw far state is D_far=κ Σ R_x X R_x† over far cells, with near defined by its two cells. The matrices account for probability per original launch; the conditioned phase is −2 Im D_far[j,S]/Tr D_far. The source excitation remains the internal phase reference. The experiment assumes the Hamiltonian dynamics, ℏ/J scale, irreversible Markov jump law, rate, material-blind detection and site boundary. Removing an externally selected readout gate leaves those time-dependent physical assumptions in place. [Raw first-click matrices](matrices.csv) · [Protocol](T15_protocol.md)

## Rate dependence and verification

| κ (J/ℏ) | R1 far | R2 far | Q_A difference, R1−R2 | Q_B difference, R1−R2 |
|---:|---:|---:|---:|---:|
| 0.25 | 0.675930 | 0.704265 | +0.068561 | +0.081068 |
| 0.50 (primary) | 0.500753 | 0.521683 | +0.073930 | +0.094187 |
| 1.00 | 0.288593 | 0.300829 | +0.081758 | +0.113834 |

At every tested rate a stronger detector made far first clicks less probable on both routes. The A match failed at all three rates. No route, rate, endpoint or hop was refitted. [Signed comparisons](comparisons.csv) · [Figure](T15_first_click.svg)

An independently assembled internal-major generator propagated the full no-click state. Integrating the first time unit and composing equal intervals gave both class matrices within 1.47×10⁻¹² per complex entry of the balance solution across the six physical cases and blank/detached controls. The slowest case used a cutoff of 32,768 ℏ/J. These cutoffs serve the numerical benchmark only. The maximum error in near + far + dark was below 5.0×10⁻¹⁴. The blank delivered 0.510723 far with zero phase signal, and the disconnected receiver recorded no clicks. All 154 apparatus and numerical checks passed. A third calculation integrated the modal expansion directly to infinite time and agreed on all 108 complex entries of the six physical cases to 6.98×10⁻¹⁴. [Independent modal audit](modal_audit/README.md) [Checks](checks.csv) · [Finite-tail convergence](tails.csv) · [Decay and balance diagnostics](diagnostics.csv)

A **post-score positive trapping control** used AB. and A.B arms with all three tunable hoppings equal to one. It gave near probability 0.527157 and far probability 0.439510. An exact graph eigenvector has no port amplitude and contributes 4/120=1/30 launch probability. An integer observability matrix has rank at least 23 modulo a prime, so its 24-dimensional graph space contains exactly that one invisible direction. The numerical no-click probability agreed with 1/30 to 2.4×10⁻¹⁵. This control was added after scoring to check the treatment of a genuinely trapped component. [Exact witness and computation](dark_control.py) · [Positive trapping control](supplementary_dark.csv)

A search that matches routes directly using first-click acceptance and the A analyzer can test B prediction in this detector. T15 establishes that the earlier fixed pair cannot perform that test without a new match. [Reproduction](README.md)
