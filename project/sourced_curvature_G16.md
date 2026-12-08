# G16 · Can a source predict curvature and distance?

**7 December 2026.** A local elliptic coupling converted three source profiles into edge lengths whose angle deficits matched the continuum curvature measure. A rule that responded only to the source at each site succeeded on its calibration mode and missed four other nonzero measurements. A boundary change left the continuum curvature measure invariant and altered a path-length ratio from 1 to 1.14335.

## Source rule and benchmark

Use the G15 square, triangulations and fixed interior windows. A prescribed scalar density rho loads the vertices through their coordinate volumes. The stationary field u solves a finite-element discretization of −Δu=rho with fixed boundary values. Equivalently, it makes the sum of a quadratic gradient cost and a linear source term stationary. The matrix couples only vertices sharing a triangle. A sparse direct solve imposes equilibrium throughout the mesh. No physical update ordering, signal speed or matter backreaction was supplied. The coordinate background sets the length unit and angles. The rule multiplies the background chord length of each edge by exp[(u_i+u_j)/2]. Triangle angle deficits are then computed from the resulting lengths.

In the continuum, the corresponding two-dimensional metric is exp(2u) times the flat metric. Gaussian curvature satisfies K exp(2u)=−Δu. Thus the continuum target is the window integral of rho in coordinate area. It is the signed curvature measure K dA in a specified chart. This formula and the source equation are chosen inputs. A reference integral uses the prescribed source directly, independently of finite elements and triangle angles. Mode amplitudes for u are also available analytically from the Dirichlet eigenvalues. The conformal curvature formulation is standard. https://www.kfki.hu/~iracz/sgimp/cikkek/KazdanWarner.pdf

## Frozen comparisons and symmetry check

Two single sine modes and a mixed signed source were tested at four resolutions on both regular and jittered meshes. At the finest resolution all ten nonzero transport comparisons passed the 2% relative threshold, with a maximum relative error of 0.001215%. The largest field error against the analytic solution was 9.94e-6. Interior linear-system residuals were at most 4.49e-16 on the finest grid. In curvature.csv the residual column describes the underlying transport solve, including for rows that reuse it to construct controls. Increasing continuum quadrature order changed reference values by at most 1.25e-16 across the finest comparisons.

The original protocol used a relative threshold across the positive, negative and null targets. For the (2,1) mode on the centered window, odd reflection parity gives an exact zero. The raw output divided by the small quadrature residue in this case and generated meaningless large relative errors. The original rows remain archived. A separately frozen absolute check used 1e-6 for this exact null and the zero-source controls. All six finest transport null rows passed, with maximum absolute value 8.88e-8.

The on-site control uses u=rho divided by the fixed eigenvalue of mode (1,1). It matches that mode by construction. For a (2,1) mode the continuum curvature is consequently overpredicted by the ratio of eigenvalues, 2.5. The mixed case changes differently across windows. The control failed four of ten nonzero checks and its largest relative error was 211.1%. The two centered symmetry checks still passed. These counts describe paired deterministic comparisons, not independent statistical evidence.

## Same curvature measure, different distance ratio

Add the harmonic field 0.3x to the first source solution by changing the boundary data. The continuum curvature measure K dA is unchanged because its Laplacian vanishes. Pointwise Gaussian curvature K and physical area generally change. The harmonic variant's four finest weighted deficits match the same continuum integrals within 0.001007% relative.

Compare two specified straight coordinate paths along y=0 extending from the origin to x=−.45 and x=.45. With zero harmonic boundary the length ratio right/left is 1 by symmetry. With the changed boundary it is 1.1433540 on the finest grid, versus 1.1433535 from independent continuum path integration. The change survives any common rescaling of length units. These are lengths of specified paths in the modeled metric rather than freely minimized geodesic distances. The curvature comparison holds with the same source profile and different boundary data. A source and its weighted curvature readouts alone therefore leave this length ratio undetermined without a boundary prescription.

## Reproducibility and next question

The archive preserves the original and supplemental protocols, manifest, 128 curvature rows, path tests and the explicit absolute-null rescore. G15 jitter seeds are 63014+N using NumPy PCG64. Run sha256sum -c manifest.sha256, then OPENBLAS_NUM_THREADS=1 python run.py and OPENBLAS_NUM_THREADS=1 python audit.py. The original table bytes replayed after adding the guarded entry point.

G16 supplies a two-dimensional static benchmark. Background spatial distances, boundary values and the conformal edge rule are supplied. A next test should withhold edge lengths and compare distance ratios inferred by two independent local probes after one shared calibration. The interval scale, physical sourcing by conserved matter, and nonlinear Lorentzian 3+1 Einstein dynamics remain open.
