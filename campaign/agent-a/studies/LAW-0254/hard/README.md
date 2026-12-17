# Three-dimensional gauge attack after B #545

[Design](plan.md) · [Generator](model.py) · [Coupled evolution](evolve.cpp) · [Scores](models.log) · [Paths](samples.log) · [Spectra](spectra.log) · [Checks](score.log)

**Transverse gauge modes do not rescue early heating in the sampled bands.** Soft scalar modes still acquire a large field dispersion. The harder box behaves differently and misses this effect entirely by the last observation. The hard and soft volumes and cutoffs change together. Neither box resolves the full required dynamic range.

## Backreaction and constraints

Extend the [line calculation](../gauge/README.md) to a periodic cube, with the same coupling and all three components of both D and B. Denote the centered curl by C, U=c y⁴/4, E=D−UB. In units z=mI t, spatial coordinates mI x and densities G⁴ use

    y'=p,   p'=Δy+y³(1−y⁴)/4+c y³ E·B−3h p
    B'=C E,    D'=C(U E−B)
    h=G²/(√3 M mI).

The time origin is the outer turn of an unperturbed e=1 separatrix. The Laplacian is second-order and the curl is centered with symbol iK×, Kᵢ=sin(kᵢ dx)/dx. Summation by parts and the same local work identity hold as in the line study. Charge and magnetic constraints follow from K·(K×v)=0. Centered derivative doublers and lattice dispersion remain. Add the positive integral of 96h〈p²〉 to monitor energy closure. Positions and physical momenta are held in a flat box. Retaining the scalar friction alone is an approximation on this short interval, with hΔz below 2×10⁻¹¹. No thermal width, charged currents, metric perturbations or bath. The model tests the reciprocal gauge force with externally supplied duration and length units. Neither emerges.

Copy the early scalar covariance prescription of [the parent solver](../run.py), using second-order lattice frequencies. Start at mean y=.1 on the incoming separatrix corrected for leading scalar friction. With u=k(−√8/.1), use F=(1−3i/u−3/u²)exp(−iu) and its derivative for the phase-correlated scalar fluctuations. Both the real and imaginary parts multiply independent Hermitian Gaussian coordinates normalized by (mI/v₀)/√(2k V), V=(2π/k₀)³. This uses the shoulder approximation at launch. The half-energy Floquet state is not assumed to exist here. Keep Fourier indices 0<|j|≤4. For independent transverse E₀,B draws project Gaussian components perpendicular to K and scale by (mI/v₀)√(|K|/(2V)). Set D=E₀+Π(UB), Π the same transverse projection, identity at zero symbol. This supplies the longitudinal correction to E needed for div D=0. It is a finite classical realization with vacuum-sized covariance. The initial energy is explicitly subtracted when interpreting gains. No interacting vacuum subtraction or particle ensemble is claimed.

## Numerical tests and limits

Use the twelve-stage DOP853 explicit tableau with hand-limited step. The largest combined rms constraint error dx√〈(div B)²+(div D)²〉/√〈B²+D²〉 is below 2.8×10⁻¹⁵. The earlier prototype reversed the axis order of the lattice and FFT and failed the initial Gauss test at order one. That version is rejected. Final peak absolute energy residual across runs is below 8×10⁻¹⁵. This is much larger than the soft gauge signal so total balance alone cannot validate it. The direct gauge histories and c=0 control are critical.

| n³ sites | k₀ | Seed | First 25% relative dispersion | Peak gauge / initial | Final trace |
|---|---:|---:|---:|---:|---:|
| 12³ | .005 | 254 | 242.81 | 1.1332 | 3.999999727 |
| 12³ | .005 | 255 | 236.82 | 1.1118 | 3.999999623 |
| 12³ | .005 | 256 | 232.81 | 1.0954 | 3.999999639 |
| 16³ | .005 | 254 | 245.81 | 1.1338 | 3.999999758 |
| 12³ | .2 | 254 | absent | 1.2557 | 3.999999936 |

These rows end at z=330. The longer hard run and matched c=0 controls are exploratory. Times are first sampled hits, not interpolated. Step halving moves the first soft hit by .51. At that hit for the three 12³ seeds the centered field and momentum correlations are .896,.920,.925. The fraction of nonzero field power beyond the launch sphere is .16–.19%, rising to about .69–.75% at 330. The finer mesh gives .38% at 330 for seed 254, so this small tail is unresolved. The soft dispersion hit is unchanged at printed precision with c=0. It is not proof of a backreaction time, equipartition, decoherence or an oscillon gas.

Initial soft gauge energy is at most 4.16×10⁻¹⁸ in plateau units. The hard comparison to z=8 gives gauge ratios 1.248 and 1.210 on 12³ and 16³, starting from 9.42×10⁻¹² and 1.064×10⁻¹¹. Even converting all the sampled gauge energy to heat leaves a large shortfall against .00569. The final signed circular energy fraction at z=8 changes from −.00184 to +.04655 on refinement. Thus no robust sign prediction. In the hard band at 330 the mean y differs by about 1.88×10⁻⁷ between c=1 and 0. No extrapolation to a later thermal trace, asymmetry or relic is warranted.

Paths give run, z, field mean, rms dispersion, potential, kinetic, gradient, gauge, total, cumulative scalar loss, trace 4V−2K+2G_grad, peak gauge energy, maximum constraint and ledger errors, hit or −999 and step count. Spectra use stage −1 at launch, 0 at first dispersion hit if present and 1 at the end. Each shell ceil(|j|) gives sums of field and momentum powers, real covariance, two circular energies using (Π±iK̂×)/2, residual energy outside those projections, then total gauge power. Zero symbols have no circular label. [Score code](score.py) excludes the mean from scalar correlations. No new Lean proofs here. The [paired line analysis](../gauge/README.md) checks the algebra and a different, lower-dimensional enclosure. These trajectories are numerical. Both bash replay.sh and bash replay.sh --skip-lean regenerate and compare the outputs.
