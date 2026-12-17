# Two finite ranges in 285 measured torque amplitudes

[Plan](plan.md) · [Extension](extra.md) · [Input](runs.csv) · [Fit](torque.py) · [Results](torque.log) · [Planar contrast](layers.py) · [Checks](layers.log)

**Numerical finding.** Reconstructing the spatial response gives nearly parallel templates for the two massive modes. At fixed distant Newton gravity the 6.3 meV tree fits much worse than Newton. The 20 meV tree survives this test. At 13.4 meV conclusions depend on metrology. The pair is almost indistinguishable from an optimally chosen single interaction in this geometry.

## What data are available

[Lee et al., PRL 124, 101101](https://arxiv.org/pdf/2002.11761) report 95 science runs, 285 amplitudes and Newtonian χ²=275.0. Their reference 27 points to a supplement which I could not access. [John G. Lee's 2020 dissertation](https://digital.lib.washington.edu/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download#page=3) Appendix A.1, printed pages 146–150, gives the 95 calibrated in-phase torque triples and their errors. The CSV transcribes those numerical records with run identifiers, gaps in μm and torques and errors in fN m, including the interpolated-record runs marked kun. Systematics have already been subtracted. The two publications describe the same experiment and enter once. No cuts enter the primary calculation.

I did not recover the original numerical interpolation grids, run-by-run radial offsets, unprocessed waveform records or complete nuisance covariance. The published fit includes offsets, tilt, calibration and metrology that this independent reconstruction approximates. A discrepancy matters here. Appendix A.1 lists gaps as low as 46.2 μm, with nine rows below the 52 μm floor quoted in the abstract. I retain the printed s values and test the discrepancy separately. No claim to recalibrate the apparatus follows.

## Analytical response of extended matter

Use the [two linear pole residues](../../LAW-0237/lab/README.md) α=2(1,r)/(3p), r=1−2p, p=.0086543123993. Inverse ranges are μ=(1,1/√r)m/197.3269804593025 in μm⁻¹ for m in meV. For lateral separation R and vertical gap s, the three-dimensional Yukawa Green function decomposes as

    exp(−μ√(R²+s²))/√(R²+s²) = ∫ dk (k/z) J₀(kR) exp(−zs),    z=√(k²+μ²).

Take coaxial annular masks of equal inner and outer radii on each plate, with half-period open sectors. For n=120,18,54 take j=1,1,3 respectively, the last being the third harmonic of the 18-fold mask. The absolute angular Fourier coefficient is 1/(πj). The Bessel addition formula supplies both signed harmonics. Integrating both thicknesses and differentiating the energy in rotation angle gives the magnitude of the torque template per unit strength,

    T_n(μ,s) = 8 n G∞ Δρ²/j² ∫ dk k I_n(k)² exp(−zs) (1−exp(−zt_a))(1−exp(−zt_p))/z³,
    I_n = ∫[r_i,r_o] u J_n(ku) du.

The Newton template has μ=0. Use a common angular phase convention with positive in-phase Newton torque. Rounded radii from Table 4.3 and measured thicknesses from Table 11.3 give (r_i,r_o,t_a,t_p) in μm of (13004,22998,98.58,54.33) at 120 and (23505,25999,98.62,54.13) at 18 and 54. Reference density contrast is 20,000 kg/m³. Each harmonic has an independent fitted positive gain multiplying its entire response. This absorbs a constant amplitude error including mask duty, common contrast and calibration. It cannot correct a gap-dependent shape error. It also relaxes physical relations among harmonics.

Use the primitive x J_(n+1)(x)+n ∫₀ˣ J_(n+1)(u)du, with the last integral 1−J₀(x)−2Σ J_l(x) for even l from 2 through n. Numerical quadrature checks nine points to absolute 10⁻⁹. Two midpoint meshes with (step, endpoint)=(.00004,.40),(.00002,.50) in μm⁻¹ agree within 3×10⁻¹³ of each peak template at μ=0, 1/14 and 20/197.32698. This tests numerical convergence only.

## Conditional fits and Fisher information

The primary fit uses printed independent torque errors. For fixed total template F=T(0)+ΣαᵢT(μᵢ), whiten the observations and F by these errors and fit the three gains by independent projections. Profiled χ² is the squared residual norm. Newton gives 282.47 with 282 nominal degrees of freedom. At fixed gaps the Newton-fit strengths at 14 and 16 μm linearized around zero are 72.13±43.33 and 30.54±18.22. The held-out Table 11.4 values are 102±63 and 40.3±25.3. The widths are too small by 31% and 28%. This blocks an experimental limit from the simplified fit.

For the gap-error variant use the journal's denominator σ_N²+(σ_s ∂_s N_pred)² and optimize the three gains, retaining the same idealized geometry. Newton gives 278.93. Linearized local uncertainties from the full residual Jacobian are 46.16 and 19.43. The shortfall persists. The table displays χ²_tree−χ²_Newton. A +5.8 μm shift is only a stress test taking the minimum to 52. The model-dependent denominator is a residual score, without a normalized Gaussian likelihood.

| m, meV | Fixed gaps | Fixed gaps shifted −1 / +1 μm | Gap errors | Gap errors, s≥52 | Gap errors, +5.8 μm |
|---:|---:|---:|---:|---:|---:|
| 6.3 | 15607 | 16065 / 15158 | 10759 | 10573 | 9115 |
| 13.4 | 6.70 | 8.78 / 4.91 | 5.87 | 5.10 | −.50 |
| 20 | −.74 | −.80 / −.68 | −.68 | −.71 | −.42 |

The preselected 6.17 reference distinguishes the extreme masses under all variants. It is not a calibrated threshold for comparing these hypotheses. The 6.3 fit even allows the 120 gain to fall to .496 in the primary test. At 20 meV the small negative difference provides little discrimination against Newton.

For the fixed-error Gaussian model, project each whitened derivative of the fitted mean off the three gain directions. With columns for (ln m,α₁,α₂), the profiled Fisher matrix is JᵀJ. Centered derivatives at log steps 10⁻⁴ and 10⁻⁵ agree to relative matrix norm below 10⁻⁶. At 13.4 meV the upper triangle in order 11,12,13,22,23,33 is

    956.9522   −.976602   −.921926   .00100133   .000945529   .000892854.

The Jacobian singular values are 30.935, .003057 and 1.21×10⁻⁸. Projecting just the two strength templates off the Newton gains gives correlations .999994, .999992 and .999991 at the three masses. The reported geometry therefore strongly favors the aligned-response assumption within this approximation. The exact apparatus correlations and normalized evidence remain unknown.

A constructive rival has μ_eff=Σαᵢμᵢ/Σαᵢ with strength Σαᵢ. The first-order difference cancels in every differentiable kernel. With unit gains the norms of the predicted differences over the 285 readings, divided by the printed torque errors, are .0911, .00324 and .000233 at 6.3, 13.4 and 20 meV respectively. Fitting the rival directly to the noiseless tree prediction can only decrease these distances. This experiment can test the force well before it can resolve two poles.

## A different measurement and its cost

Consider two source layers each of thickness t with densities differing by Δρ. Swap their order behind an identical surface and subtract the pressures on a parallel receiver of thickness b and density ρ. The infinite-plane Newton response cancels because the column mass is constant. Integration of the same kernel at zero lateral wave number gives

    P(s)=2π G∞ ρ Δρ Σ αᵢ λᵢ² (1−exp(−t/λᵢ))² (1−exp(−b/λᵢ)) exp(−s/λᵢ).

At equally spaced gaps a pair has P_j=A xʲ+B yʲ with x,y exponential attenuations. SymPy and Z3 check P₀P₂−P₁²=AB(x−y)²>0. A single mode matching the first two values predicts exactly P₁²/P₀ for the third. Common gain and common gap translation preserve this null. A constant background can mimic positive curvature. Four readings permit the same test on consecutive differences, canceling that background. Even a positive result does not count poles. Z3 verifies a three-range rival at the first three readings.

Illustrative inputs are t=20 μm, b=50 μm, Δρ=15000 and ρ=19000 kg/m³. At 20 meV the 20,40,60 μm contrast pressures are 1.73×10⁻¹⁰, 2.26×10⁻¹¹ and 2.95×10⁻¹² Pa. The last exceeds the one-mode prediction by 78.9 ppm. Three equal independent fractional pressure errors need to be below 10.7 ppm each for a nominal three-sigma separation by linearized log contrast. A gap second difference of about .78 nm could mimic the entire signal. Edge gravity, surface potentials, thermal motion, Casimir backgrounds, shielding and plate deformation have no demonstrated suppression here. A finite mask has a continuum of lateral wave numbers even for one Yukawa, so this simple null cannot be applied directly to the torsion data.

**Emergence.** Rotation harmonics are records requiring timing calibration. Static gap dependence needs independent spatial metrology, and mapping it to mass uses supplied ℏc. Neither duration nor length follows from order counts. A fundamental metric giving identical records remains allowed.

Run bash replay.sh with the parent requirements. The replay uses the local transcription and requires no network.
