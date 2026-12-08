# T71 · A finite path marker opens a dark return

Attach a two-state marker to one upper/lower route distinction by a Y rotation on the lower final bond. Resolve sink clicks jointly with the marker’s X-plus port, and compare the result with all sink clicks.

## Preparation, units and supplied structure

A static four-vertex diamond joins the source and sink via an upper and a lower arm. Each edge has unit hopping, possibly multiplied by a phase or spin unitary; reverse hopping uses its adjoint. Start with one excitation. The Hamiltonian and the duration t in inverse hopping units are supplied (ħ=1), as are the graph, couplings, initial state and detector basis. Each number is an unconditioned port or joint outcome probability unless explicitly described otherwise. This is coherent graph transport, with no independently derived metric, electromagnetic dynamics or gravitational field.

## Frozen comparison

Keep coherent marker evolution on repeated traversals and apply its inverse on backward hops. Sum or project its final amplitudes. Report joint and complementary outcomes.

A passive scalar label preserves destructive interference and predicts zero sink clicks.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in per-launch port probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.02 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in loop.py.

[Aharonov–Bohm cages](https://doi.org/10.1103/PhysRevLett.81.5888)
