# What the two ports establish

**Transparent paths.** Assume the two outward count stretches are $D/r$ and $Dr$, with $D,r>0$. If both equal $k$, adding the two equations after clearing denominators gives $k=D$, then $r=1$. The result depends on the postulated direct reception maps. Neither conservation nor reciprocity alone supplies those maps.

**Stored signals.** In the nominal benchmark the traveller display is $3t/5$ on both paths. The two positions are $3\min(t,120-t)/5$ and $4\min(t,120-t)/5$. With unit propagation speed, subtract position from the home coordinate $t$ to obtain the home launch stamp and add it to obtain the home arrival stamp. For an exchange at the turn, the shorter path gives actual port stamps 24 and 96. The stores change the registered stamps to 12 and 108, precisely those of the longer direct path. The inferred half-difference rises from 36 to 48 marks.

The complete registered pulse histories coincide. A single distance estimate using only those histories must miss at least one turning point by six marks or more. Returning 42 attains this worst-case bound on these two paths. A separate energy reading, physical port stamp or stage is additional information.

## Scope and replay

* [Lean 4.14.0, Std](Ports.lean) checks positive rational stretches in `Ports.transparent`. The theorems `outgoing` and `incoming` give equal stamps and nonnegative storage delays for rational inputs across the nominal trip. `orderedOut` and `orderedIn` establish strict order. `turn` gives the two half-differences. Factors of 9, 72 and 3 clear denominators and introduce no physical ticks.
* [Z3 4.13.3](support.smt2) checks real arithmetic. Query 1 tests transparent reciprocity. Queries 2–4 test both ray equations, causal release, order and uniqueness. Query 5 checks the turn and reunion. Queries 6–7 exclude a smaller worst-case error and exhibit the midpoint estimate. The [expected responses](support.expected) are six unsatisfiable counterexample searches and one satisfiable witness.

Run `lean Ports.lean` and `z3 support.smt2 | diff -u support.expected -`. These checks cover the analytic nominal maps. The energy accounts, device capacities, changed routes and feasibility of building the stores are outside the proofs.
