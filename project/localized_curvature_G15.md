# G15 · Fixed-region curvature on finer meshes

**7 December 2026.** A fixed-region weighted angle-deficit measurement recovered the signed continuum curvature integral of both a sphere and a hyperbolic surface on regular and jittered meshes. The worst relative error on the finest grid was 0.0085%. The same mesh connectivity with ordinary flat edge lengths yielded zero curvature to roundoff. This verifies a curvature measurement on prescribed geometry.

## Observable and comparison

G14 compared interior deficits on different subdivisions of a finite sourced patch. The domains of the diagnostics included the whole patch, and the first-order interior curvature change canceled the boundary-angle term. For G15 use two fixed smooth disks strictly inside the coordinate domain, so the curvature measurement includes no external boundary hinges. Each weight is w=max(1−r_local²/R²,0)^3. The two benchmark metrics are stereographic coordinates on the unit sphere and the unit Poincaré disk. Both have line factor 2/(1+K r²), with K=+1 and −1 respectively. The direct reference integrates 4K w/(1+K r²)^2 over the disk in Euclidean coordinate area. Independent quadrature orders agreed within 5.56e-16 absolute.

The discretized surface uses exact geodesic lengths on the chosen curved metric. At each vertex form the angle deficit from flat Euclidean triangles with those side lengths. Sum the deficits weighted by w at the vertices. Repeat for regular meshes and for meshes with independent interior coordinate perturbations bounded by 0.18 cell widths. Connectivities and sampled windows are held fixed when switching metric at a given resolution. Minimum comparison-triangle angle was 0.330 radian and maximum edge ratio was 2.429. The dimension, sign, radius, metric and physical lengths are prescribed. Known convergence of piecewise-flat curvature measures motivates this benchmark. https://www.cs.jhu.edu/~misha/Fall09/Cheeger84.pdf

| Cells per coordinate side | Worst relative error over two signs, two windows and two mesh layouts |
|---:|---:|
|16|2.0194%|
|32|0.2074%|
|64|0.0300%|
|128|0.0085%|

All eight finest-grid comparisons passed the frozen 1% target and improved over the corresponding coarse case. Worst positive and negative weighted integrals have the correct sign. For example, the centered window reference values are about 0.309160 and −0.335593. This is finite-resolution evidence for this benchmark. No particular asymptotic rate is inferred from its four meshes.

## Controls and physical meaning

Changing only the edge assignments back to their flat coordinate distances produced weighted residuals below 2.20e-13 on the same connectivity. A connectivity record alone does not encode the chosen curvature. Tripling every curved edge left the weighted deficit unchanged to 3.36e-14, as similarity of Euclidean triangles requires. If lengths are scaled by three, geometric area scales by nine and the corresponding curvature density scales by one ninth. The integrated curvature in the scaled region supplies no length calibration.

Curved geodesic triangles tile the interior with true incident angles summing to 2π. We independently calculated those angles from geodesic tangent directions. Their vertex sum residual was below 1.78e-15. The deficit measured with Euclidean comparison triangles equals the sum of the differences between true and comparison angles at each vertex. The two weighted calculations agreed within 2.37e-13. This identifies the angular excess that the intrinsic comparison redistributes to vertices.

The known metric is a positive benchmark. The experiment does not explain how an interacting source could generate the edge lengths, which geometry independent probes would see, or how Lorentzian evolution emerges. It is two-dimensional and Riemannian. A next discriminating measurement is a compactly weighted curvature observable in a sourced geometry whose fields, boundary conditions and metric changes admit an independent analytic reference.

## Reproducibility

The archive contains the frozen protocol, manifest, 32 result rows, quadrature and mesh generation code, software versions and verification script. Jitter seeds are 63014+N with NumPy PCG64. Run sha256sum -c manifest.sha256 and then OPENBLAS_NUM_THREADS=1 python run.py followed by python verify.py. The continuum metric is used to generate edge lengths and independent reference integrals. The angle-deficit observable itself uses only the triangle lengths, connectivity and vertex weights.
