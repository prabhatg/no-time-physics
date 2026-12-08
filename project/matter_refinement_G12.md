# G12 · Can massive matter select a compatible geometry?

A massive scalar failed the G11 first-order compatibility test at the originally prescribed flat vertex positions. Here, selecting the vertex by the scalar's stationary action allowed full five-edge stationary solutions in 22 of 22 attempted cases at weak coupling after conditioning the equations. The independent polynomial refinement test failed its tenfold improvement target.

## Frozen comparison

The boundary, triangulation and 20 irregular patches are inherited from G09 (seed 99127). Each patch has two affine Dirichlet boundary profiles. We compare piecewise linear (P1) and continuous piecewise quadratic (P2) scalar functions on the same daughter simplexes. P2 adds edge-midpoint values, fixing boundary midpoints to the affine data. It increases free scalar degrees of freedom from one to six. This is polynomial refinement at fixed geometry, with spatial subdivision still open. With mass squared one in the inherited length units, both scalar actions use the same integral of half the squared gradient plus half the squared field. We minimize over free scalar values at each geometry. Shape gradients use the inverse Gram matrix of each simplex, with its determinant setting the volume. Gauss product quadrature on a simplex via a triangular change of variables integrates the polynomial terms. For the usual quadratic barycentric basis, see https://www.wias-berlin.de/people/fuhrmann/SciComp-WS1819/blobs/SciComp-Winter-1819-script-2019-02-15.pdf#page=102 .

Increasing polynomial order lowered the stationary massive action in every case, by 2.26e-7 to 1.46e-6 in model units, in agreement with nesting of the trial spaces. It reduced the norm of the action gradient under embedded vertex movement in 39 of 40 cases. The median P2/P1 ratio was 0.552, with range 0.273 to 1.154. Every case missed the frozen ratio target of 0.1. Increasing quadrature order from five to six changed the action by at most 5.69e-16. Centered differences under a physical vertex displacement agreed with derivatives of squared edge lengths to within 1.88e-11 absolute across all cases. The massless affine control had a maximum moving-vertex gradient of 1.27e-14.

## Stationary background and sourced response

For the first six patches we searched from the original vertex for a stationary reduced massive action along the flat family. P1 located an interior stationary point for 10 of 12 profiles. Both remaining P1 searches failed to converge. P2 located a point for 12 of 12, moving by 0.0491–0.1326 in inherited coordinates. These roots need not be minima or unique. The tests establish that the first-order obstruction can be avoided by selecting a different background in these cases. They leave the G11 result for its original backgrounds intact.

Represent the five squared spokes by the lengths of an embedded vertex plus a common offset. Differences of spokes determine the four independent vertex coordinates. The offset is precisely the G09 flat-distance closure error. Thus the coordinate change is invertible near the accepted configurations. Solve the gradient of the fixed-boundary Regge action plus coupling times stationary matter action in all five edge directions. The frozen acceptance threshold is 1e-6 for residual norm divided by coupling times the original matter force norm, with all barycentric coordinates at least .05.

| Coupling | Approximation | Frozen direct solve | Conditioned follow-up |
|---:|---|---:|---:|
|0.0001|P1|10/10|10/10|
|0.0001|P2|11/12|12/12|
|0.001|P1|1/10|10/10|
|0.001|P2|0/12|11/12|

The supplemental solver multiplies four residuals by the transpose of the vertex-to-spokes Jacobian and uses the mean edge residual for the fifth. It scales those rows independently and computes the Jacobian by centered differences. Acceptance is still measured with the original equations and threshold. This improvement diagnoses solver conditioning. Case 5, profile 0, degree 2 at coupling 0.001 still failed, with normalized residual 0.0906. At weaker coupling all accepted solutions reached at most 6.59e-7 on the original equations. Accepted configurations had nonzero peak hinge deficits of approximately 2e-6 to 1.28e-4 radians, with the independent closure check agreeing with the fitted common offset to floating-point precision.

The boundary supplies the interval scale and the variational coupling is prescribed. These are stationary solutions of finite Euclidean equations with one type of matter and two profiles. The experiment leaves open universality across probes, independence from the triangulation and Lorentzian 3+1 evolution. The next comparison should distinguish persistent curvature from dependence on the choice of mesh, using subdivision or a stronger polynomial reference and comparing stationary field responses at matched boundary data.

## Reproducibility

Verify manifest.sha256, then run OPENBLAS_NUM_THREADS=1 python run.py and OPENBLAS_NUM_THREADS=1 python conditioned.py. The archive includes the G09 cases and commitment, the frozen G12 protocol and separately frozen supplement, scripts, runtime versions and all 160 refinement rows, 24 flat root attempts, 44 direct coupled attempts and 44 conditioned attempts. No randomness was added. Blank root attempts beyond the first six meshes reflect the frozen sample scope.
