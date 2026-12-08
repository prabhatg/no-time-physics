# Independent continuum check of the two-mode material clock

The T121 evaluator diagonalizes a finite-volume matrix and its forecaster truncates a sine expansion. This supplement solves the continuum Dirichlet boundary-value problem by propagation of a continuous phase. It leaves the primary forecasts and finite-mesh observations fixed.

On each side of a source sheet the dimensionless field h has constant slope. The jump at sheet s is −4ka, and the two ends have h=0. The shooting method constructs h from the cumulative jumps and end conditions. Put p=N/B, q=m²NB, w=B/N, and let the state of the scalar mode be (u,p u′/π)=R(sin θ,cos θ). On each smooth segment its phase obeys θ′=(π/p)cos²θ+(ω²w−q)sin²θ/π. Dirichlet boundary conditions give θ(0)=0 and θ(1)=jπ for modes j=1,2. Their angular-frequency gap divided by the exact zero-source gap is the clock-ratio observable. The units, source, metric or prescribed material law and boundary conditions remain T121 inputs.

For every case in both worlds, use the short-calibration count to infer k and independently locate the first two roots. Compare the resulting eight-cycle fringe with the registered matched-world forecast and the finite-volume evaluator at each recorded grid. A finest-grid or sine-basis discrepancy exceeding T121's registered refinement limit (0.0005 in complex fringe) fails the numerical cross-check. Small differences also contain the finite resolution of the calibration count. Independent half-count variations in k bound the leading calibration uncertainty. This supplemental protocol and implementation were prepared before the T121 forecasts were released.

From the T121 experiment root, after the primary replay, run:

```sh
OPENBLAS_NUM_THREADS=1 python3 shooting/shoot.py --experiment . --output shooting/check.csv
```
