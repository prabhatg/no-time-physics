# T384 · Two centered optical species with different physical extents

Center a full and a half-length cavity on the atomic reference. Match both at zero acceleration. Record the signed rate difference after support acceleration is applied.

## Registered tests

The first odd term cancels by symmetry but a size-dependent even term survives. The competing rule is specified as follows. The two centered, calibrated optical clocks agree at every acceleration. Both receive the control in case-0. Primary outcome is the signed reading in difference of normalized optical rates. The favored forecast fails on any readable held-out case exceeding 0.01 in absolute error. The same criterion scores the rival. A 0.01-unit shift is the minimum registered separation, well above the numerical precision. Report signed prediction minus observation and both forecasts on all cases. Calibration and symmetry cases are retained. With no measured data there are no laboratory error bars or estimated frequencies.

Independent mirror pairs give return periods; an independent stationary bench preserves each separation on the chosen static slice.

## Construction, benchmark and calibration

Optical events propagate by dx/dt=±N and reflect at stationary boundaries. Static point probes use local clock or local work. No clock signal is used to set independent marks on the rail.

Coordinate-null quadrature and exact affine optical-coordinate inverse provide the comparison to independently time-evolved rays. For supports the reference is the gradient of the static Killing energy.

At zero acceleration a length 1.1 cavity round trip is 2.2 coordinate units, point clock rate one, spring compliance 1/3.2 marks per force, and load-free transverse bar length 1.1 marks. Central accelerometer fixes a. The design JSON supplies all launch settings and the forecast CSV gives genuinely held-out predictions before the independent evaluation. Every case is deterministic. The control uses the exact null, or a fixed baseline response where applicable. A signed reversal or changed preparation and a positive response are included as applicable.

The simulator is given a static supported 1+1 chart ds²=−N(x)²dt²+dx², c=1, G unused, N=1+a x positive along all paths. The chart is Rindler-flat. Static coordinate time equals central clock time, x is proper distance on this slicing, and the origin lapse is one. Mirror locations, spring compliances, stationary support, radiation pressure law P=u/3, ideal pulleys and clock frequencies are imposed where used. No absolute ℏ enters the classical ray; the atom has a supplied phase frequency.

## Issuance and missing records

The communication link consumes one route hop per readout update. Return routes, per-run deadlines and finite record capacity are prescribed independently of the value to be read. Two records are required to store the result. The last two issued cases exercise missed return and capacity exhaustion. These are constructed detection controls and do not estimate a physical loss probability. The simulator maintains all eight issued rows and the two numeric predictions even when the reader lacks an outcome.

## Selection and falsification

B142 measured 0.107400 of a finite packet inside its aperture where its launch-density counterpart gave 0.970501. Spatial extent is observable independently. This block tests optical-clock extent using an explicit accelerating material frame and independent local support measurements, with no transport coefficients borrowed from the lattice walk.

All independent evaluator code was frozen here alongside numeric forecasts, prior to any call to its measurement branch. To overturn the candidate transfer within this model, reproduce an above-threshold readable case using the registered transducer and calibration. Moving to physical clocks would also require independent verification of their microscopic coupling and the assumed propagation and scales.

## Replay

Run `sh replay.sh` from this directory. It recreates every file named in replay-targets.txt. See environment.txt.
