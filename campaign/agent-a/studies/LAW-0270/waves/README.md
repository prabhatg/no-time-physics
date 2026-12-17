# Which scale is moving?

A median can advance rapidly while the energy per quantum hardly rises. The latter is the more directly relevant variable for the proposed 907-fold change in quanta at equal energy. The data disfavor replacing the entire field by a one-scale spectrum. They do not demonstrate a sustained inverse flux.

[Summary and Fourier controls](../summary.log) · [Primary fits](fine.fit) · [Larger volume](larger.fit) · [Coarse tail](base.fit) · [Arb count threshold](../barrier.md)

## Experimental record

Continue the [parent](../../LAW-0269/work/README.md) half-density experiment with the same leading complex field u=x+iy, r=|u|, V/G⁴=(1−r⁴)², kinetic and gradient coefficients 16 in units s=mt and m times physical length. Initialize the positive outer turn with Gaussian oscillator noise truncated at .9m and subtract the mean charge. This is a classical initial-value problem with a supplied seed and metric. It does not simulate the first descent from the top, quantum vacuum evolution, dynamical gauge fields or plasma feedback.

[Seed](seed.py) · [Integrator](fields.cpp) · [Run matrix](run.py) · [Shell extraction](analysis.py) · [Statistics](cascade.py) · [Timelike source](source.py) · [Count alternatives](count.py)

Use periodic cubes. base and other are 32³ with mL=32 and seeds 268 and 269, box is 48³ with mL=48, fine is 48³ with mL=32 and larger is 56³ with mL=40. The latter three use 268. The fourth-order Hamiltonian split uses 12 steps per mass unit on unit spacing and 16 otherwise. Redshift and Hubble damping are split around it, updating H every .25. The energy change including expansion is below 3.7×10⁻⁵. Fields sampled every 40 start at 480. The primary fine run ends at 2400. An exploratory [restart](extend.py) from its last record restores log a to printed precision and evolves another 2400 to test the proposed count bound. It duplicates the join for a consistency check.

Decompose velocities along radius and angle. Each spatial link gives a radial difference and a signed angular part 2√(r r′) sin(Δθ/2). Fourier transform these and r⁴−1. Parseval then reproduces all the lattice energy, checked per primary snapshot. Assignment of the nonlinear energy to momenta is ambiguous. The [.dat example](fine640.dat) gives lattice p/m, angular and radial fractions and degeneracy. The [.num records](fine.num) compare the rest fraction from those bins to a free radial assignment replacing (r⁴−1)² by 16(r−1)², with both denominators fixed to measured total energy. The remainder is interaction energy. Columns give both choices with and without zero momentum. A negative remainder warns against describing the free projection as a positive dust mixture. UV is the share of all energy with any component above two thirds of Nyquist.

## Scaling test

Use n(k,s)=s^(−α)F(k s^(−β)) for an isotropic massless field, following the scaling question of [Micha and Tkachev](https://arxiv.org/abs/hep-ph/0403101). For finite nonzero number and energy moments, integrals over d³k and k d³k scale as s^(3β−α) and s^(4β−α). Simultaneous conservation forces α=β=0 (Lean and Z3 algebra). The angular sector exchanges energy and has no exact particle-number conservation law here. The measured net O(2) charge is distinct from this occupation count.

[.evo rows](fine.evo) give s, total energy, angular share, UV, radius range, preceding 40-unit average w, angular p50 and p90, geometric mean, local occupation proxy, harmonic mean and two alignment scores and maximum absolute angle. Ignore k=0 in inverse and log moments. Use midpoint CDF interpolation and estimate occupancy from the shell |ln(k/p50)|≤.25 via dρ/dln k=k⁴n/(2π²). The proxy is 2.77×10¹⁰ at 480 and 1.28×10⁹ at 2400 on fine. This is still highly occupied.

Fit log slopes with equal time-sample weights. Each fit line gives tag, limits, max UV, mean angular fraction, last p50 and p90, β50, β90, βgeo, −slope of shell occupancy, β50 using s−300, β of the harmonic mean, pooled intensity, phase-only score and mean w. These are correlated diagnostics. No independent error bars are implied.

| 800–1600 | β50 | β90 | βgeo | α proxy | β of energy per quantum | Max UV |
|---|---:|---:|---:|---:|---:|---:|
| base | .671 | .281 | .188 | 1.887 | .009 | 7.53% |
| fine | .544 | .315 | .180 | 1.784 | .034 | .14% |
| box | .699 | .269 | .180 | 1.971 | .009 | 7.27% |
| larger | .684 | .307 | .171 | 2.222 | −.011 | .49% |
| other | .504 | .264 | .162 | 1.588 | −.017 | 8.25% |

Fine β50 changes from .263 to .544 to .485 across successive windows. Shifting the origin reduces .544 to .399. The primary refinement changes .671 by .126, above the frozen .05 allowance. Coarse UV reaches 24.1% at 4800. The power law fails the plateau, resolution and joint UV controls. Even in low-UV runs the two moments disagree.

Treat 453.5m as a diagnostic target from the equal-energy thermal number ratio. It is not a sharp threshold for scattering. Holding the fit fixed and ignoring expansion gives Hᵢt_hit=(Hᵢ/m)1600(453.5/k₁₆₀₀)^(1/β). Fine needs β50≥.380 to hit within Hᵢ⁻¹. Its median gives log₁₀(Hᵢt_hit)=−2.16, geometric mean +8.46 and harmonic mean about +81. These absurdly different extrapolations invalidate a predicted thermal handoff. No grid reaches the target. Instead [transport](../transport/README.md) uses the measured spectra at 640 and 1600 and keeps the unresolved conversion explicit.

## Pair preparation and seeds

Enumerate orthogonal equal-lattice-frequency triples of integer axes, sign identified, .36≤k≤.64. There are six triples per grid, with shared modes. For each axis form uᵢ=k z(k)z(−k), z=FFT(θ)+i FFT(θ′)/k. Score Σ|Σᵢuᵢ|²/ΣΣᵢ|uᵢ|² pooled across triples and times. The reference values are 0 cancelling, 1 incoherent and 3 equal aligned. Phase-only replaces each uᵢ by its unit phase. This projection assumes free massless modes, neglects minute redshift in selecting triples and can alias fast phases. It is a classical diagnostic.

In 800–1600 fine gives 1.850 and 1.370 phase-only, larger .934 and .880, box .729 and 1.023. No stable cancellation or alignment. The [angular identity](../average.md) implies an intensity ratio .27726+.72274 times the score, for this selected channel only.

The separate source runs sample every .5 over 480–640. See [derivation and tests](../seed/README.md). Each [.born record](fine.born) uses a sin² taper on either end, with width and frequency variations. Gauge columns are total, radial, angular, helicity asymmetry, helicity weighted by 2/ω, mean frequency. L and partner totals refer to the last cutoff of each group. The untapered periodic control in [summary.py](../summary.py) gives normalized weights .25, 0, 0, .5 for cos t, a null traveling wave, a standing wave and its square. Thus even the linear standing wave is null on this cut. Nonlinearity supplies timelike support. The finite window and loop model preclude interpreting the tiny fractions as a universal lower bound.
