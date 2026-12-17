# The half-mass line on the first return

**New 3D ensemble following B #562.** [Vacuum-band seeds and topological checks](ensemble.md) show that loss of alignment and nonzero winding can coexist with strong memory of the initial axis. The trace tilt is included whenever a thermal bath is present.

**Conditional result.** In the homogeneous, rotationally symmetric large-field truncation, one pass gives a free-reference transverse energy gain below 6.629 for every incoming phase near half the cold radial mass. For a specified vacuum this caps the excess energy in that shell at 9.25×10⁻¹⁴ of the initial reservoir. In a separate nonlinear test, initially small inhomogeneities break phase alignment even with both Cartesian fields active and almost exactly zero total charge. Neither result predicts the later temperature or selects a carrier representation.

[Original design](plan.md) · [Nonlinear cases](cases.sh) · [Two-field solver](pair.cpp) · [Histories](pair.log) · [Follow-up](bound.md) · [Transfer matrix](line.py) · [Modes](line.log) · [Lean](Line.lean) · [Lean log](Line.log) · [Z3 and Arb](bound.py) · [Certificates](bound.log)

## Field test

Take [the preceding study's return](../../LAW-0261/turn.md) as calibration. Use G=1555850 GeV, f²=.938272 × 2.435×10¹⁸ GeV² and W=G²/f≈1601.48 GeV. In units of f for the Cartesian pair U=(X,Y), W for wave numbers and W⁻¹ for time, define r=U·U and V=(1−r²)². In a spatially flat FLRW background with scale b, proper time τ/W, signature (−+++) and three-dimensional periodic or plane-symmetric data,

    U″ + 3h U′ − b⁻² ΔU = 8r(1−r²) U,
    E = ⟨ |U′|²/2 + |∇U|²/(2b²) + V ⟩,
    h = b′/b = f√(E/3) / M,   M = 2.435×10¹⁸ GeV.

Only the averaged source gravitates here. Local metric perturbations, matter currents, small rotational symmetry breaking and damping by a plasma are omitted. The diagnostic pressure is P=⟨|U′|²/2−|∇U|²/(6b²)−V⟩. A plane wave carries anisotropic stress. The trace average need not describe a perfect fluid.

Use periodic nearest-neighbor differences, summing positive links once in gradient energy. The energy loss is 3h(E+P). Central forces have zero torque. Link torques cancel in pairs, so b³⟨X Y′−Y X′⟩ is constant. The tests independently integrate the work and measure the global charge. The maximum sampled absolute residuals across runs are <2×10⁻¹³ and <2×10⁻¹⁹ respectively. The signed comoving charge is specific to this isolated field model. No gauge or baryon charge is identified with it.

At τ=0 take b=1, X=.001, X′=.000002. Add one travelling mode of k=.021 per active axis, divided by the square root of the number of axes. The reference rms per component over all axes is Wk/(2πf). For phase u along an axis use X ∝ cos u and Y ∝ sin u, differentiating with u′=−k. Axis offsets are 0, .3 and .6 radians. Subtract one uniform transverse velocity to cancel net charge. Mesh period is 2π/k unless doubled. The doubled case repeats the initial pattern and tests replication only, leaving longer wavelengths unexcited. A modified midpoint integrator extrapolates through order ten. We refine the time step in the 512-site run and compare with the earlier independent one-component solver. Sampling every .25, measure phase alignment C=|⟨U/|U|⟩|. Nominal first outer turn is τ=499.75.

| Nonlinear preparation | First negative X, offset | C at offset 121 | Fraction with X<0 at offset 121 |
|---|---:|---:|---:|
| Homogeneous, pure transverse wave or .1 radial plus unit transverse | none | >.9999999 | 0 |
| Unit radial and transverse, plane 256 | 79 | .328 | .336 |
| Same, plane 512 | 79 | .328 | .336 |
| Same, three axes 12³ | 67.5 | .273 | .363 |
| Same, three axes 16³ | 67.5 | .245 | .377 |

The signed projection still flips. At the first sampled negative site on 512 points the transverse value is −8.54×10⁻⁷ and local angular momentum ≈−2.01×10⁻¹⁰. A site with nonzero instantaneous angular momentum cannot sit at the origin. Sampling cannot rule out zeros between frames or elsewhere. No defect density follows. The 128-site final alignment is only .219. Three-dimensional runs resolve the long mode but underresolve steep fronts and the half-mass line. The measured onset changes with the number and phases of prepared modes. These are controlled classical counterexamples, with no continuum prediction of fragmentation or late pressure.

## Why the perturbative line cannot be assumed

The [narrow-line estimate](../../LAW-0261/turn.md) uses a coherent, nearly harmonic reservoir with daughter frequency m/2, m=√32 W. Here the first roll explores a nonharmonic potential. On a homogeneous real background the linear transverse equation is

    y″ + 3h y′ + (k²/b² − F) y = 0,   F=8X²(1−X⁴).

On the first monotone ascent and descent to the inner turn, energy decreases from 1+10⁻²⁴. Thus X⁴≤L=1+√(1+10⁻²⁴), −B≤F≤A with B=8√L(L−1), A=16/(3√3). The upper inequality follows by factoring r³−r+2a/3=(r−a)²(r+2a), a=1/√3. For 2.8≤k≤2.86, ω²=k²−F>4.76, strictly positive even as much softer modes grow.

Set p=ω y, v=y′, I=(p²+v²)/(2ω), d=k²(1−b⁻²)/ω and s=ω′/ω. Direct differentiation gives

    2ω I′ = s(p²−v²) + 2d p v − 6h v² ≤ (|s|+d)(p²+v²).

For the action in a fixed reference frequency k instead of ω, the ratio in either direction is bounded by exp(|ln(ω/k)|). Include both endpoint factors by extending the total variation of ln ω to start and end at ln k. On the first excursion the extended frequency follows successive monotone arcs from k down to at least √(k²−A), up to at most √(k²+B), down again and back to k. Truncating the path and returning directly to k can only reduce the bound. Up to the inner turn or τ=621, whichever comes first, ∫d dτ≤h₀ τ² k²/√(k²−A) because h≤h₀, b≤exp(h₀τ). Consequently the power gain in k²y²+y′² is at most

    k² (k²+B) / (k²−A)² × exp(h₀ τ² k²/√(k²−A)).

The first factor decreases with k²>A. Enclose the second using upper k² and lower denominator. This yields 6.628792 on the band and 6.384119 at the exact center. The inequality does not extend through repeated turns or nonlinear mode coupling. Lean verifies the algebraic maximum, gap, local action-rate inequality and torque statements. The variation and integration argument is analytical. Z3 checks the monotonic comparison and finite rivals. Arb encloses the constants at 175 bits.

## Vacuum, travelling probe and pair statistic

Define a reference oscillator in the coordinates (k y,y′). Its real linear transfer matrix T has det T=b⁻³ by the friction law. The final scaled coordinates b^(3/2)(k y,y′) use canonically reciprocal units for y and its momentum b³y′. For the initial free oscillator vacuum, let r,s be the squared singular values of b^(3/2)T. Then rs=1. The reference number and magnitude of the opposite-momentum anomalous covariance are

    n=(r+s−2)/4,     |⟨a_k a_−k⟩|=|r−s|/4=√[n(n+1)].

The initial vacuum term is subtracted. The largest r is below 6.628796 including volume growth. Thus n<1.195 and the *reference* free comoving energy integral in this shell, normalized to G⁴, is bounded by

    (W/f)² (2.86⁴−2.8⁴) max n / (8π²) < 9.25×10⁻¹⁴.

This uses the reference frequency k, one real polarization and a finite shell. It is not a covariantly renormalized stress tensor, a particle count after thermalization or an upper bound on energy in other momenta. The endpoint basis is declared because no asymptotic detector has been evolved. A different incoming state or instantaneous basis changes the number.

An independent DOP853 background and two quadratures yield the homogeneous inner turn at τ≈620.31. At k=√8, the two extrema of unscaled free energy gain over incoming phase are .28535 and 3.50444. A travelling wave has mean gain 1.89490. The vacuum diagnostic gives n=.44745 and pair magnitude .80477. The coarse and fine runs shift the turn by .013. An initial raw phase comparison at the two different stopping times failed a .01 test. Comparing instead at the same τ and comparing the turning singular values changes entries by <10⁻⁶. Only the latter observables have this precision.

In the nonlinear plane solver add a single travelling transverse probe with label 135 and comoving k=2.835. Use the same rms prescription as for the soft wave, a deterministic test rather than an extra vacuum population. For discrete spacing Δ use k_eff=2 sin(kΔ/2)/Δ, both in the initial velocity and free energy. Project onto this Fourier label and normalize its energy by the initial one. The directional contrast is 2k_eff |Im(y* y′)|/(k_eff²|y|²+|y′|²). Unity means a pure travelling wave at the reference frequency. At offset 100 the 1024 and 2048 runs yield gains 1.98365 and 1.91033 versus the linear predictions 1.98377 and 1.91065 at their actual lattice frequencies 2.75464 and 2.81478. Only the finer point lies in the stated narrow band. Its contrast falls to .523. By offset 121 the nonlinear gains differ substantially and the 1024-site peak depends on probe phase. Spectral contamination and rescattering remain unresolved. The large line gain estimate for a subsequent long-lived reservoir cannot be used to initialize this roll.

## Scope and reproduction

All clocks use background evolution and conversion by W. All lengths use calibrated momenta or lattice spacing. Dimensionless phases and charges do not prevent an identical-record metric rival. No carrier representation enters these isolated equations, so attributing thermal success to a gauge multiplet requires a separate physical transition from this state.

Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment. Nine Lean statements, six Z3 exclusions and two satisfiable witnesses. The field evolution and transfer matrices are numerical. The quoted interval constants are conditional on the stated analytical hypotheses.
