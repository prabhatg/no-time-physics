# G10 · Can stationary matter source curvature while preserving flat displacement directions?

On all 20 G09 Euclidean patches, each of two massless scalar boundary profiles produced a nonzero load along the curvature-sensitive edge direction. At most 4.20e-14 of the load norm projected onto the four flat vertex-displacement directions. Adding a consistent scalar mass term gave projection fractions of 1.57e-5 to 1.24e-3. Replacing the simplex action with inverse-length spoke springs gave 0.483 to 0.838. Both controls failed the frozen compatibility threshold in every case.

## Mechanism

On each daughter 4-simplex use the continuous piecewise linear scalar action, one half the integral of squared gradient plus mass squared times field squared. The gradient term uses the inverse spoke Gram matrix and the simplex volume. Fix the five boundary values and eliminate the interior scalar via the scalar stiffness equation. Differentiate this stationary action with respect to the squared spokes. The massless affine boundary profiles extend to globally affine harmonic fields. Moving the interior vertex then preserves the entire integrated action because the outer domain and constant gradient are fixed. Differentiating along those moves forces the four load projections to vanish, independently of the curvature computation. The massive continuum stationary field generally needs more than one piecewise linear interior degree of freedom. The measured defect concerns this discretization at this resolution. The two probes are different profiles of the same scalar.

## Response and checks

Use the G09 fixed-boundary Regge Hessian with one nonzero eigenvalue h and corresponding unit vector n. The stationary response for weak coupling epsilon has predicted displacement −epsilon (n·load)/h. Solve the full projected stationary equation along n with no refit. At epsilon=5e-6 the largest relative error was 7.98e-7 across 40 massless trials. This compares the linear prediction with a nonlinear one-direction solve. The other four equations at finite coupling and Lorentzian evolution remain open. Centered differences checked each computed normal matter load to the implementation check tolerance of 1e-7 absolute; massless interior field values agreed with the analytic affine values to 3.34e-16. Fixed outer edge lengths set the geometric scale, and epsilon sets matter coupling. These equilibrium results use prescribed Euclidean Regge and scalar actions.

## Reproduction

The archive includes the pre-score protocol, the committed G09 inputs and geometry routines, solver and 120 result rows. There is no new random draw. The inherited geometry seed was 99127. Blank response columns denote controls that fail the gauge threshold. Verify the manifest, then execute OPENBLAS_NUM_THREADS=1 python run.py. The underlying geometric comparison is G09.

Next compare the massive scalar projection defect under systematic matter-mesh refinement and test whether the coupled stationary equations close in all edge directions once the flat background curves.
