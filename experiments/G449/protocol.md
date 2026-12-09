# G449 · A finite-baseline gradiometer distinguishes acceleration from curvature

Take three local weighing records around a known height. Estimate relative tidal curvature from the support-acceleration gradient, with its quadratic correction.

## Registered tests

The correction converts a gradient of static proper acceleration into N-double-prime/N. The competing rule is specified as follows. A gradient of scale weights is already the signed tidal coefficient. Both receive the control in case-0. Primary outcome is the signed reading in inverse marked length squared. The favored forecast fails on any readable held-out case exceeding 0.01 in absolute error. The same criterion scores the rival. A 0.01-unit shift is the minimum registered separation, well above the numerical precision. Report signed prediction minus observation and both forecasts on all cases. Calibration and symmetry cases are retained. With no measured data there are no laboratory error bars or estimated frequencies.

Independent marks set the gradiometer baseline. Three small-work local balances measure supports, and their central weight supplies the quadratic correction.

## Construction, benchmark and calibration

Local rays propagate at dx/dt=±N. Timelike phase transport uses supplied proper-time coupling. Static work compares neighboring redshifted energies. Curvature in this family affects finite optical paths even when two local center calibrations coincide.

Static optical path integral, proper time along a chosen worldline, and tidal coefficient N″/N. These are tests in a prescribed geometry; no Einstein field equation is inferred.

N(0)=1 and N′(0)=a for both theories. At a=b=0 ray speed and static normalized clock rate are one. Bench lengths use the spatial rail, time uses origin phase. The supplied transverse pulse is π/2. The design JSON supplies all launch settings and the forecast CSV gives genuinely held-out predictions before the independent evaluation. Every case is deterministic. The control uses the exact null, or a fixed baseline response where applicable. A signed reversal or changed preparation and a positive response are included as applicable.

The simulator is given a static 1+1 chart ds²=−N²dt²+dx² with c=1, chart time fixed at the origin, and N=1+a x+b x². Lapse, spatial slicing, marked length, propagation, static supports and the trajectory are inputs, independent of any Einstein source. G is unused. The spin gate and atomic frequency are externally imposed (phase in radians); ℏ is absorbed in the input angular frequency. Curvature convention R=−2N″/N. Boundary clocks and the phase-link synchronization are supplied.

## Issuance and missing records

The communication link consumes one route hop per readout update. Return routes, per-run deadlines and finite record capacity are prescribed independently of the value to be read. Two records are required to store the result. The last two issued cases exercise missed return and capacity exhaustion. These are constructed detection controls and do not estimate a physical loss probability. The simulator maintains all eight issued rows and the two numeric predictions even when the reader lacks an outcome.

## Selection and falsification

B143 showed equal echo delays could stand for spans 1.1 and 1.3982031 marks. The present follow-up asks whether even a calibrated central acceleration suffices by crossing from an affine lapse to calibrated-identical quadratic backgrounds. All B143 parameters remain available in their own archives.

All independent evaluator code was frozen here alongside numeric forecasts, prior to any call to its measurement branch. To overturn the candidate transfer within this model, reproduce an above-threshold readable case using the registered transducer and calibration. Moving to physical clocks would also require independent verification of their microscopic coupling and the assumed propagation and scales.

## Replay

Run `sh replay.sh` from this directory. It recreates every file named in replay-targets.txt. See environment.txt.
