# T07 · One phase reading matches, the second separates the routes

Two separately calibrated simulated probes shared a finite, resonant carrier. Two new routes gave probe A a source-relative quadrature of **+0.200000**. Their B quadratures were **+0.119198** and **+0.184075**, a difference of **0.064877**. A fixed rest-calibrated interval predicted **+0.297465** on both. The signed quadrature of probe A is insufficient to predict the signed quadrature of probe B in this apparatus.

| Route | Upper / lower arm | Upper launch hopping magnitude, J | A reading | B forecast | B reading | Observed minus forecast |
|---|---|---:|---:|---:|---:|---:|
| R1 | AB / AB. | 0.961021668 | +0.200000 | +0.297465 | +0.119198 | −0.178267 |
| R2 | AB / .BA | 1.086791965 | +0.200000 | +0.297465 | +0.184075 | −0.113390 |

A dot is a transit site without a probe. Each arm contains one A and one B site, with the same local coupling strengths on both routes. The same contact inventory can produce different interference on return to the port. The difference depends on these contact arrangements and the changed upper launch bond. The experiment does not separate their individual causal contributions. [Tabular readings](selected.csv) · [Figure](T07.svg)

## What was predicted

In the separate rest experiments, only the source and one probe exchange the excitation. Their relative quadrature after a supplied pulse of duration u is Qⱼ=−2 Im ρ[j,S]=sin(2gⱼu). A single labeled reference pulse at u=1/4 gave g_A=2/3 and g_B=1, each in J/ℏ. Predictions at u=0 and 1/2 agreed with numerical two-level propagation within 1.2×10⁻¹⁶. On the common rising branch, a reading of +0.2 corresponds to u=0.15101844 ℏ/J. Substituting this into B's calibration curve fixes the forecast on each route. This u is an inferred rest-equivalent pulse duration. No route traversal duration was measured. [Rest measurements and fit](calibration.csv)

The two new routes use the time-independent graph, one-excitation launch, hopping, disposition of contact sites, and irreversible port collection of T06. Only one hopping magnitude per route was tuned. The selector enumerated the fixed bank in order, evaluated A on the prescribed grid, then bisected the first eligible crossing of +0.2. The first two templates qualified. It wrote both route settings and the calibration-only B forecast before extracting B readouts. The numerical mismatches from the target were below 3.5×10⁻¹³. Positive and negative residuals occur on both wider enclosing intervals. The simulator has full access to the state; the selection function exposes only A's signed quadrature to the route search. [Frozen design](T07_protocol.md) · [A-only search](selection_A_only.csv) · [Locked routes](locked.csv)

## Checks on the comparison

The deposited density is the integrated port flux of a carrier launched at the common entrance. The primary solver projects onto visible eigenspaces before solving a continuous Lyapunov equation. An independently assembled full-basis timed propagator integrates the port flux through 65,536 ℏ/J. The two solvers' largest absolute difference across the 18 deposited matrix entries was 2.83×10⁻¹³. Both routes delivered unit mass to numerical precision. Blank-arm controls erased both probe responses. All 18 prespecified criteria passed. [Complete complex matrices](density.csv) · [Checks](checks.csv)

A finite-precision coincidence alone could conceal a steep B(Q_A). The generator on each selected route is stable in a neighborhood of the match. A positive solution of K†P+PK=−I gives a bound on how much the integrated density can vary with the hopping. Using the wider sign-changing brackets, the numerical bound on B variation is 0.000124 for R1 and 0.001615 for R2. The resulting conservative separation at the two interpolated roots exceeds 0.06312. These particular bounds use binary64 matrix solves and residual checks. [Residuals and bounds](continuity.csv)

A separate exact-integer verification establishes the continuous match in the complete-collection model. On each route, exact residual bounds place A below +1/5 at one end of a rational hopping interval and above +1/5 at the other. A common stability bound makes the deposited state continuous throughout each interval. At an exact A crossing the enclosed B ranges are [0.119039707730, 0.119356496604] on R1 and [0.183781793684, 0.184368426654] on R2. The separation exceeds **0.06442** regardless of where the crossings lie in their intervals. The verifier uses floating point to propose matrices and checks their residuals with integer arithmetic. [Certificate argument and replay](certificate/README.md) · [Outward-rounded bounds](certificate/bounds.csv)

## What this establishes for the time hypothesis

The result rules out this transfer from one material's signed phase reading to another's on the specified routes. The other source–A quadrature changed from +0.09073 to +0.13590, and A's excitation fraction changed from 0.32290 to 0.31347. Thus an observer granted additional A data could distinguish these routes. The readings require repeated preparations with separate analyzer settings, because the two probes share one excitation. They do not represent simultaneous ticks on one particle.

A common elapsed time in the conventional timed simulator remains entirely consistent with these observations. Its graph, launch, quantum dynamics, ℏ, relative couplings, ideal detector and rest calibration durations are supplied. The calculation gives a constraint on operational clock design. A proposed shared interval needs a physical reason for the two probes to accumulate compatible readings through repeated contacts and reflections. A direct transfer test is to retain the frozen R1 and R2 settings and replace the sink with a finite reversible receiver. [T06 result](../T06/T06_result.md)
