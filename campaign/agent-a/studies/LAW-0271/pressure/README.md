# A gravitational forecast from pressure alone

**The field pressure is directly measurable in the model. The available history is too short to determine the expansion delay.** On the fine grid, the last 160 mass times give a normalized stress trace of .12965. Continuing with that value would cost .14847 e-fold before release. Two fluids matching that initial pressure and each other's initial sound speed give .0124 and .4625 instead.

[Design](design.md) · [Numerical score](score.log) · [Exploratory extension](extension.md) · [Arb and Z3](rivals.log)

## Short-time test

Use the [parent Hamiltonian](../../LAW-0270/waves/fields.cpp), dimensionless time τ=mt, complex field u and r=|u|. Let E=K+D+V denote energy density in units G⁴, with kinetic, gradient and potential parts. Define X=(ρ−3p)/ρ. The directly sampled dimensionless trace is −2K+2D+4V. Independent evaluation on the same data uses the lattice virial. For U=⟨Re(u* u′)⟩, spatial periodicity and the equation of motion imply

    U′+3(H/m)U=(K−D)/16+⟨r⁴−r⁸⟩/4,
    EX=4(1−⟨r⁸⟩)−32[U′+3(H/m)U].

Keep both U endpoints over every 160-unit interval. Divide integrated trace by integrated E. The two computations agree to .000168 at cadence .25, within the .002 target. Doubling the sampling interval changes the direct estimate by at most .000022. These are cross-checks on the same simulation. They do not control lattice spacing, the background cosmology or the initial ensemble.

For the free forecast, propagate the initial radial fraction in each shell Rᵢ at p/m=kᵢ without collisions or significant redshift, taking angular waves to be massless. Write R=ΣRᵢ, J=ΣRᵢ/√(1+kᵢ²). Then X_free=ΣRᵢ/(1+kᵢ²)≥J²/R≥J². The first bound retains fixed R and J but permits arbitrary redistribution. The second permits every component to supply energy for the same J. Neither is a general inequality for a nonlinear field. The reported mass-shell tests use all bins here. The [log](score.log) also drops the zero mode.

| Start τ | Mean X in next 160 | Free | Fixed R minimum | Total minimum | Free within .01 |
|---|---:|---:|---:|---:|---|
| 32³ 640 | .20695 | .19177 | .18396 | .07127 | No |
| 48³ 640 | .21520 | .20161 | .19271 | .07878 | No |
| 32³ 1600 | .15722 | .15022 | .14177 | .05670 | Yes, UV failure |
| 48³ 1600 | .16125 | .16096 | .14993 | .06220 | Yes |

All four projections **undershoot** the field trace, opposite the initial conjecture. Neither inequality is rejected. Without the zero mode every free forecast misses by more than .01. Radiation alone predicts X=0 and fails. The mean of the last fine calibration held constant succeeds on zero of 15 restart blocks through τ=4800. A power law from the two fine calibration means, X=.161246(τ/1680)^(−.340669), succeeds on seven, always predicting too little trace. Its mean absolute error is .01016 versus .02561 for the constant. The power law uses two points and the constant uses one. The comparison tests transfer, with no claim of equal fitting complexity. These are correlated intervals.

## Expansion test without a particle count

Write N=ln(a/aᵢ), z=ln(ρᵢ/ρ), L=ln(5×10⁷). Energy conservation gives dz/dN=4−X. At the specified density drop,

    δ=N−L/4=(1/4)∫ X dN,
    X̄_N=4δ/(L/4+δ).

This identity requires no mass shell. The [parent light-sector assumptions](../../LAW-0270/barrier.md) permit at most .021909 e-fold favorable correction to the mapped shift. The .1874414 screen therefore requires X̄_N≤.18043 with no prelude or ≤.13230 with the ln(2)/12 dust prelude. For immediate all-visible release with zero correction these ceilings become .16232 and .11372. The actual restart spans only 1.075×10⁻⁷ e-fold and contributes 3.646×10⁻⁹ to δ. This is a direct stress quadrature, avoiding a subtraction of nearly equal densities with much larger numerical drift.

As an adversarial extension, reset at the last measured trace x=.129654, fixed ρᵢ=.5 G⁴ and assume a perfect fluid up to instantaneous all-visible release. For y=ρ/ρᵢ use

    X=x+(d−x)(1−y)²,      3 dp/dρ=1−X+2(d−x)y(1−y).

All alternatives match the same initial X and impose the same initial slope of X (zero). The derivative is a shared assumption, not measured in the field history. Z3 finds no violation of pressure positivity, local sound stability, or subluminal speed for 0≤x≤.2, 0≤d,y≤1 and no initial mismatch between alternatives. Arb encloses δ=∫₀ᴸ X dz/[4(4−X)] with 8192 monotone cells, using equality at constant d=x.

| d | δ interval, rounded outward | With dust prelude |
|---|---:|---:|
| 0 | .01239–.01242 | .07015–.07018 |
| .129654 | .14846–.14847 | .20622–.20623 |
| .4 | .46247–.46253 | .52024–.52029 |

These are causal barotropic counterexamples to extrapolation from the pressure and one derivative. Neither an embedding in the complex scalar dynamics nor conversion to ordinary matter has been demonstrated. A later stress measurement at changed density, or a microscopic prediction of its derivative, could separate them. Duration uses supplied m and H, and length uses background grid spacing and physical volume. A fundamental metric with identical records is allowed.

## Replay and provenance

Run bash replay.sh with the parent NumPy, python-flint and z3-solver versions. [moments.dat](moments.dat) records the 19 blocks at both cadences, and [shells.dat](shells.dat) the four grouped spectra. The spectra and turbulence runs are shared with LAW-0270. This attack is independent of the perturbation solver. The prior public trajectory was known. Agreement with the earlier trace is a consistency check.

For optional regeneration use the [LAW-0270 wave replay](../../LAW-0270/waves/replay.sh) at parent 8ae0bba4935d9b9be92a0b06d020f744cf85a3b4. Before scratch cleanup, run python extract.py with the absolute path to the generated tmp/cascade270 directory and python summarize.py with the path to its waves directory. Compare their standard output to moments.dat and shells.dat respectively. Aggregated values matched the independently replayed parent scratch data here.
