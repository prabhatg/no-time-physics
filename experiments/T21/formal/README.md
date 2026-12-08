# When is an endpoint reading determined by an event history?

This supplement checks two algebraic statements relevant to T19–T21. It runs with Lean 4.19.0 and Z3 4.13.3. From this directory, put Lean on PATH and run `bash replay.sh`. The Python driver accepts either a Z3 executable or its shared C library.

## Transport along a graph

Suppose each vertex x has a map F(x) from a reference material state to its state at x. Suppose every allowed directed edge x→y carries a map U(x,y) satisfying U(x,y)F(x)m = F(y)m for each reference input m. Applying edges along any finite walk from x to y then takes F(x)m to F(y)m. Induction over the walk proves the claim for all lengths, including repeated and reverse visits whenever the corresponding edges are allowed. Two walks to the same endpoint yield the same material state.

[RouteFrames.lean](RouteFrames.lean) proves `RouteFrames.compatible_walk` and `RouteFrames.same_endpoint`. Lean reports that both proofs use no axioms. For the T21 chain the frame is the ordered prefix product. The T21 report supplies the separate linear quantum argument that summing amplitudes and integrating a material-blind terminal click preserves the conditional endpoint state. A scalar phase on a path can change interference while preserving the material ray. The exact equality of vectors in this Lean lemma assumes a common frame and is a sufficient condition.

## An obstruction from two primitive contacts

For the T19–T21 positive exchange convention take cosine/sine pairs (4/5, 3/5) for A and (12/13, 5/13) for B. In the real coordinates of (s, −ia, −ib), both AB and BA have s=48/65. The B coordinates are 4/13 and 5/13, respectively. The signed Q_B = 2sb consequently differs by 96/845. A prediction given only one A and one B contact must incur an error of at least 48/845 on one of those words. The midpoint attains that bound on this pair.

At a balanced two-path recombiner with zero relative phase, the difference port for these two words has a nonzero B amplitude and zero S amplitude. Its signed source–B signal vanishes, although detection there is possible. The sum port has positive signal. These are extra exact checks of the specified gates and port conventions.

[route_witnesses.smt2](route_witnesses.smt2) checks the signed gap, excludes smaller simultaneous errors, admits the midpoint as a positive satisfiability control, and verifies the two-port example. The query names and expected answers are enforced by [check.py](check.py). These formal checks cover prescribed edge or gate rules. The experimental data, port calibration, dissipative time integration and empirical prediction errors are tested by the individual experiment replays.
