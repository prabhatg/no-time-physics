# What a material record can predict

Consider a preparation x, a record R(x) available to the instrument, and a target reading Y(x). An exact deterministic forecast from R exists precisely when every pair of preparations with the same record has the same required reading. A new calibration on a subset of preparations cannot repair a violation of this condition on a held-out pair. For a stochastic instrument, Y can be a specified distribution or an expectation. A single noisy sample cannot establish equality of two underlying records.

For a common forecast p and two exact readings separated by Δ, at least one absolute error is at least Δ/2. The test applies to clock records and material spans separately. Applying it requires either an explicit collision in the accessible record or a model establishing that collision. The result gives a necessary condition for a proposed clock or ruler. It supplies no time parameter, geometry, Hamiltonian or physical coupling.

Lean checked the general factorization equivalence and the finite-resolution integer-bin obstruction. Z3 checked that the overlap of error bands is impossible for exact real inputs whenever Δ > 2ε. The factorization theorem uses classical choice. It establishes existence without supplying an effective calibration algorithm. These are analytical checks accompanying the numbered simulations.

```sh
lean Reading.lean
python3 check_z3.py
```

The recorded versions are Lean 4.14.0 (410fab728470) and Z3 4.13.3.0. Lean returned success for `MaterialRecord.factors_through_record` and `MaterialRecord.incompatible_bands`. The real-arithmetic query returned `unsat`.
