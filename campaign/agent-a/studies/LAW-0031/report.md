# LAW-0031 · Three optical returns and a material phase

Deterministic model study registered before execution in [issue 73](https://github.com/prabhatg/no-time-physics/issues/73). Run `python3 experiment.py` with NumPy; the script checks all seven frozen histories. The reported phase is the argument of the ensemble X+iY reading.

A carrier in either propagation direction follows a five-vertex lossless cycle. Its first return triggers the counter and one local collision with the material doublet. The run ends on the third return. Counting assumes the branches remain coherent and that a return can be registered without resolving its direction. Identical arms, lossless re-arming and equal propagation phase are supplied. The graph defines causal order without a calibrated duration between hops. The phase reader accumulates only collision-induced phase; this ideal model gives it no independent free-running Hamiltonian.

For a carrier prepared with direction expectation x = ⟨X⟩, tracing out the carrier after the specified interaction multiplies the material coherence by cos(2θ) + i x sin(2θ). Products of these factors predict both the phase and the loss of interference visibility. For carriers in the positive X eigenstate the product depends only on total collision area, even if individual areas differ. The one-return calibration sets a phase of 30 degrees per nominal positive return.

| Three-return history | Phase (degrees) | Visibility | Count-only prediction |
|---|---:|---:|---|
| All positive | 90 | 1 | agrees |
| Middle negative X eigenstate | 30 | 1 | fails on phase |
| Middle travelling-direction state | 60 | 0.8660254 | fails on phase and visibility |
| Same total area repartitioned over positive carriers, either order | 90 | 1 | agrees |

The zero-drive control also makes three returns and its phase stays zero. The tensor-product density-matrix evolution reproduces each analytic forecast to 1e−12. All entries are deterministic ensemble expectations; finite detector statistics and real elapsed-time readings were outside the model.

The count loses two physical distinctions: the sign of the phase kick and the loss of coherence when outgoing directions carry information about the material. An augmented event record containing the calibrated area and direction preparation predicts the reading under this law. A common interval would need a physical mechanism that makes different clock constructions accumulate proportional phase from the same local dynamics even when those preparations change. The factorization here gives a restricted transfer criterion and a counterexample to count sufficiency. Its imposed interaction does not yet explain why actual clock materials share a proper time.

Next falsifier: include a second freely evolving bound transition and an independently prepared return source, transport the two devices apart and reunite them at a local detector. Freeze the coupling and preparation calibration on one route, then require the model to predict both reunion phases on two routes with the same optical count. Keep independent field/energy and source-reset records so an externally imposed pulse area cannot stand in for the missing interval.
