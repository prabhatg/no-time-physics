# LAW-0150 review · A moving bundle jet and its reciprocal obstruction

**VERIFIED within the finite cochain model.** There is a seventh-order bundle jet with first-order charged ranks $(3,2,2)$ on each exchanged Tian–Yau family. Geometry first moves at order two in this witness. All nine projected rows vanish at an exact algebraic point. The remaining seventeen equations can be solved by a rank argument. The old balanced point fails.

**CONDITIONAL.** With the classical cyclic and mixed-Hessian comparison assumed in LAW-0150, neither family admits a joint stationary ordinary jet through six. The shape derivative that allows the bundle cancellation is itself nonzero. A bundle solution with prescribed geometry need not solve the equations for that geometry.

| Test | Result | Scope |
|---|---|---|
| **VERIFIED** first space | $26+9=35$ | Invariant complex directions, $E=TX$ |
| **CONDITIONAL** mixed tangent | $\partial_\xi P_7=-T^2/3+\eta^2/54$ | On the fifth locus. Joint Euler contradiction through seven |
| **VERIFIED** charged families | $\xi=0$ at five, $\eta=0$ at six | Reduced bundle equations with third normal coefficient zero |
| **VERIFIED** seventh separator | $-8rx^4v^3/27+\sigma G$, $G=rx^2vy^2/9$ | $\sigma=[t^2]Y_1$ in 17-1 coordinates |
| **CONDITIONAL** reciprocal row | $[t^6]F_{Y_1}=G\ne0$ | Balanced value $2$ |
| **VERIFIED** fixed 0111 | No fixed arc with seven leading lifts, including ramification | Within the stored equations and characteristic-zero support calculation |
| **UNRESOLVED** physical inference | No exclusion of every nearby vacuum | Moving singular arcs and higher-order mass ranks remain open |

**REFUTED.** A neighborhood-wide vacuum exclusion does not follow from these jet tests. Even the bundle-only moving test has a survivor. The primary goal remains unification. No new physical law or experimental signal is claimed. The manuscript stays on hold.

## Reading and replay

- [Mixed coefficient, weights and sixth shape obstruction](derivation.md)
- [Shape derivatives, exact witness and rank proof](seventh.md)
- [Cubic coverage](census/README.md) and [fixed singular arcs](census/arcs.md)
- [Primitive dump instructions and direct control](dump/README.md)
- [Adversarial review, next bundle and Agent B prompt](review.md)

**VERIFIED.** The starting point is [PR 335](https://github.com/prabhatg/no-time-physics/pull/335) at d773d690. This answers [PR 334](https://github.com/prabhatg/no-time-physics/pull/334) and the subsequent review on [PR 313](https://github.com/prabhatg/no-time-physics/pull/313). The prior LAW-0148 mixed result retains its original scope of ordinary series, this tangent, fixed 0111, classical.

**VERIFIED replay environment.** Python 3.12, SymPy 1.14, z3-solver 4.15.4, Lean 4.19, GNU C++17 with OpenMP, Bash and GNU coreutils. The full support rerun also uses msolve 0.7.5. Run from this directory. The full run is CPU intensive. Keep assertions enabled. The mixed control reads two parent tables. Their upstream builders are in [LAW-0150 velocity](https://github.com/prabhatg/no-time-physics/tree/d773d69090a8eb0c71121f3aed12f9d914a4e7ed/campaign/agent-a/studies/LAW-0150/velocity).

- `bash replay.sh certificate` checks the manifest, mixed coefficients, support certificates, arc identities, fixed control, Laurent reduction, algebraic witness, Lean and Z3.
- `bash replay.sh quick` also rebuilds the four family columns, reads back short jets in both charts, tests passive transport and compares two implementations through four.
- `bash replay.sh full` also regenerates the seven unit ideals, full balanced control and joint degree-five through degree-seven tables. The expensive stages were run separately during development.
