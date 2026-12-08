# Which combinations does a cell measure?

This algebraic supplement was added after the numerical forecasts and scores. The solver holds a cell's positive lapse and coordinate width fixed in both models. Optical transit measures B n/N and rod count measures B/pitch times cell width. These are hypotheses supplied to the check. The four SMT queries return the following answers.

1. Equal optical products and the metric/medium identification cannot yield different transit times (unsat).
2. Equal optical products permit different spatial factors (sat).
3. At identical positive rod pitch, equal rod counts force equal spatial factors (unsat for unequal factors).
4. Allowing different pitch permits equal counts with different spatial factors (sat).

For an explicit witness for 2 and 4 use (B,n,pitch)=(2,1,2) and (1,2,1), at the same positive lapse. These are cell-local statements. Recovering a spatial function from finite path integrals poses a further inverse problem. Run python3 identifiability/check.py using libz3 with its standard C API, or pass cell.smt2 to a Z3 executable. Solver results are separate from the finite-grid readings.
