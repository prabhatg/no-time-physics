# What was checked

[Lean 4.14.0](Check.lean) verifies seven statements in namespace Phase. The integer run accumulates unreduced mark labels with initial s. Reducing modulo d gives the cyclic phase index, since reducing each summand before addition leaves the residue unchanged.

* swap gives one extra index unit on exchanging two unlike neighbours for arbitrary incoming label and common suffix. anchorB fixes the two registered B calibration residues.
* separation distinguishes integer sixth-turn lifts at a common offset on the 1/600 grid. For a real offset the triangle inequality gives the same conclusion since 2×0.01 < 1/6. This extension is analytical.
* fixedOnProduct proves exact equality across all pairs forces constant readings in any output type. onlyZero proves the intersection of the two phase alphabets.
* maxMass checks the column bound. validWeight checks only the integer edge subtraction. The amplitude and probability computations are numerical.

[Z3 4.13.3](check.smt2) checks an impossible double match on the integer grid, impossibility of 49 matched parts with the stated marginals, feasibility of 48 and impossibility of any cell above 48. [Stored output](expected.txt). The continuous bound uses the same nonnegative column inequality. Physical accessibility of histories, preparation and realizability of the gates are assumptions. The formal checks do not validate these or the numerical code.
