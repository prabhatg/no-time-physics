# G135 · Can a local probe distinguish a dark loop from a cut?

Compare a connected half-flux diamond against a diamond with both sink bonds cut. Launch first at the head, then locally on the upper arm. Read the sink and ancillary local populations.

## Preparation, units and supplied structure

A static four-vertex diamond joins the source and sink via an upper and a lower arm. Each edge has unit hopping, possibly multiplied by a phase or spin unitary; reverse hopping uses its adjoint. Start with one excitation. The Hamiltonian and the duration t in inverse hopping units are supplied (ħ=1), as are the graph, couplings, initial state and detector basis. Each number is an unconditioned port or joint outcome probability unless explicitly described otherwise. This is coherent graph transport, with no independently derived metric, electromagnetic dynamics or gravitational field.

## Frozen comparison

The source sees only the symmetric arm mode in both rigs. An upper-arm launch also occupies the antisymmetric mode, which couples to the sink only in the intact rig.

Zero head-to-sink transmission implies a disconnected sink under every preparation.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in sink probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.1 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in loop.py.

[Aharonov–Bohm cages](https://doi.org/10.1103/PhysRevLett.81.5888)
