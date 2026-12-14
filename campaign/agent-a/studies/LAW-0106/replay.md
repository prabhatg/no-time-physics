# Replay and evidence levels

Extract the ZIP and run the following inside LAW-0106 with the [recorded environment](environment.txt) on PATH.

~~~sh
sha256sum -c MANIFEST.sha256
bash verify.sh
~~~

[verify.sh](verify.sh) checks the archive contents and starts an empty temporary build with sources, input records, documentation and hashes. [simulate.sh](simulate.sh) runs four calculation groups, keeping one BLAS thread per process. [finish.sh](finish.sh) checks solver output, scores the tables and regenerates the SVG. The second checksum pass compares every generated file. No network or repository parent is required. Binary64, math libraries, fonts and solver versions can affect exact bytes. On another platform retain the original records and compare physical residuals and [table checks](score.py) in a separate build. Figure code is [display.py](display.py).

## Design history

The following commits preserve the design stages. Local decisions preceded the associated evaluations. Public commit dates indicate publication and do not establish external preregistration.

| Stage | Public design | Information available |
|---|---|---|
| [Assembly and transport](protocol.md) | [5e30901](https://github.com/prabhatg/no-time-physics/commit/5e30901f572b0dc4e1d74ed4912fd04b607a42f2) | LAW-0105 |
| [Stress bound and quantum controls](challenge.md) | [04629e8](https://github.com/prabhatg/no-time-physics/commit/04629e83cafef685320ffb16b259d981a3654898) | Fast-shell failure known |
| [Reader](instruments.md) | [2eca804](https://github.com/prabhatg/no-time-physics/commit/2eca8049eb7399a28c4c150b28b5897a6ae27851) | Before fitting currents |
| [Expansion](bath.md) | [744390c](https://github.com/prabhatg/no-time-physics/commit/744390c9aeb8cdd878abbbd106532284ee163d8d) | Prior bath positivity problem known |
| [Mechanical derivative](force.md) | [03479ae](https://github.com/prabhatg/no-time-physics/commit/03479aee929eab2ab1e533ae1778b0e66ed0057e) | After clock and transport calculations |

The six-unit repair in reshape.py is exploratory. The 95% replacement is the planned follow-up. The direct detector comparison originally inherited an unintended gradient. Both the gradient control and the corrected uniform check run in detector.py. The main propagation was uniform throughout. The first draft of the SMT file lacked a declaration for c in the linear balance. The declaration was added and the entire file rerun. The final log contains no unknowns or errors.

Inputs in [locked.sha256](locked.sha256) and [bath.sha256](bath.sha256) include inherited operators, thermal calculations and prior distribution and case data. The final manifest includes all stage specifications. Seed 106 generates the 128 random stacks. Seeds 1061 and 1062 generate independent current preparations and 1063 supplies measurement noise. Thermal occupations are summed deterministically. Refinement tests measure numerical differences, without estimates of experimental uncertainty. The calculations are internal replications. No external laboratory or astronomical measurement maps uniquely onto these idealized systems.

## Formal scope

[Lean](Source.lean) checks 17 statements using Std. [Axiom listings](lean.log) contain no proof placeholders.

- subdivision, step, unique, junction and cross cover integer quadratic costs, uniqueness for the specified recurrence on natural counts and the squared jump identity.
- propagate and cascade concern arbitrary finite layer folds given a common interface rule. attenuate preserves strict order for positive natural multipliers. The real differential law is derived on paper.
- cycle, flight, boundedPacket, duration, stressLimit and splitLoss check integer telescoping, a monotone bound, cumulative step inequalities, signed pressure and transfer balances.
- coherenceTest characterizes additively separable four-entry integer tables. localReference gives the co-location identity. constantReadout checks equality preservation by a function. No Hilbert-space dynamics or Einstein equations are certified by these lemmas.

[Z3](checks.smt2) uses quantifier-free nonlinear real arithmetic with 20 seconds per query. Ten contradictions check the shell square, tangent, restricted quadratic subdivision, pressure, sign of the central shift, power normalization, outer midpoint violation, co-location, a nonnegative update and linear energy cancellation. Several are direct algebraic identities conditional on the encoded inputs. The midpoint violation uses exact decimal rationals and positive roots. The four [satisfiable examples](solver.log) demonstrate the following freedoms.

- Two rates can agree at .75 and then separate by .1. The physical example starts at .748736 with a .100251 shift.
- Energies 1,2,3 admit a fourth energy 4 or 4.01. The coherent and additive simulations instantiate this freedom with computed energies.
- At a marginal weight .8 the exponential law has dimensionless curvature −.64 versus −1. Assembly compares these two flows.
- Angular momenta (1,−1/2) and (0,1/2) have equal total projection. The finite reference evolution tests an actual transition.

No formal result establishes the constitutive assumption, positive matter stability, a quantum theory of gravitation or a fundamental action scale. The separate numerical and observational limitations are discussed in the [report](README.md).
