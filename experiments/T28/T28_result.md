# T28 · A two-rail clock can run on local message arrivals

Two rails met at each vertex. The vertex waited for an amplitude on each incoming wire, rotated the pair using its own calibrated matrix, and sent one output down each outgoing wire. With a spatially uniform launch on a five-site ring, this rule produced a local clock reading at every detector. After seven collisions, material A gave **Q=+0.985450, Z=+0.169967**. Material B gave **Q=+0.334988, Z=−0.942222**. The two components identify different angles on the polarization circle even when a single quadrature would be ambiguous. Each site carried one fifth of the probability.

| Material | Measured transmission amplitude | Measured turn amplitude | Fitted rotation per collision | Predicted rest rotation after seven collisions |
|---|---:|---:|---:|---:|
| A | +0.9950041653 | −0.0998334166i | 0.100000 rad | 1.400000 rad of polarization |
| B | +0.9800665778 | −0.1986693308i | 0.200000 rad | 2.800000 rad of polarization |

Bypass interference against reference amplitudes 1 and i determined the real and imaginary parts of each matrix entry, including the relative phase between materials. An R launch at rest gives Q=sin(2Dθ) and Z=cos(2Dθ) at event depth D because the shift preserves a uniform state and the D identical rotations compose. An operating device would need a branch choice or a continuous record to turn this wrapped polarization into an accumulated angle. [Calibration](calibration.csv) · [Raw tomography](bench.csv) · [Detector readings](detectors.csv)

## What depends on placement and coherence

A localized R launch on the blank diamond reached position +9 with probability one. On the same diamond the right-edge probability fell to 0.913794 for A and 0.695986 for B. The other detectors received the remaining norm. In the patterned material at x=8, P=0.051627 and the local signed phase reading was Q=−0.961160. The unfolded coherent histories predicted these values from the isolated matrices. Adding only history probabilities missed one detector in the mass or patterned bank by 0.065810. These are simulated polarizations and event-dependent probabilities; the blank and rotating coins model light and massive propagation in this lattice walk.

Two networks placed one A and one B in the second layer, with A at the launch in both. On putting B at the right-hand site, the x=2 arrival probability was 0.950957. Interchanging those two sites gave 0.980166. Any reader with just the material counts at each layer must err by at least 0.014604 on one of these probabilities. A separate splitter–mirror–splitter circuit makes the role of relative phase visible: the x=−1 detector was ideally dark (computed P=4.93×10⁻³²), whereas adding transition probabilities gave 1/2. The other arm exited at x=+1 with unit probability. Any conditional reading at the dark detector is undefined. [Frozen forecasts](forecast.csv) · [Figure](T28_local_clock.svg)

## Did execution require a common clock?

The firing operation in events.py receives an opaque vertex identifier, a rail label and a complex message. Only arrival of both local inputs enables the rotation. First-in-first-out, last-in-first-out and two seeded randomized message deliveries (one with relabeled identifiers) all finished. In the patterned case, LIFO processed a depth-10 event before a later firing at depth 1. Both had the input messages they needed. The maximum difference from the independently assembled, synchronous position-by-rail matrix evolution was 9.99×10⁻¹⁶ in amplitude across all 44 runs. All **361** checks passed. [Firing traces](events.csv) · [Depth comparisons](schedules.csv) · [Independent layer norms](layer_norms.csv) · [Checks](checks.csv)

The graph builder supplies the oriented diamond, synchronized-depth connectivity, spatial rail routing, phase-preserving wires, initial coherence and detector sites. Each collision applies an assumed unitary with a dimensionless angle. The benchmark explicitly evolves by depth; the asynchronous implementation does not receive elapsed time. This shows that the chosen clock records are independent of how a computer orders causally independent deliveries. It neither fixes the duration of a layer in seconds nor derives the spatial wiring, Lorentz symmetry, or the value of ℏ. [Protocol](T28_protocol.md) · [Replay](README.md)
