# G35 · Can local momentum exchange supply the radiating quadrupole?

**Research checkpoint · 7 December 2026.** Yes, for the leading long-wavelength source in the mechanical systems tested. Four eccentricity and mass configurations of a Newtonian binary, two extended self-gravitating dust clouds and two vibrating elastic bodies supplied local momentum-flow records. From those records an emitter reconstructed the changing mass quadrupole without reading a global mass moment. In the two dust clouds, omitting the gravitational field's momentum flux produced **84.1% and 92.7% errors**. Including it and the measured outer traction brought the errors below **2.03 × 10⁻⁹ relative RMS**.

G34 supplied the second time derivative of a mass moment at the boundary of a wave field. G35 calculates that input from constituent stresses. A counterexample gives the boundary of this advance. Two sources can have exactly the same simultaneous integrated stress, identically zero, and produce either a strong wave or no wave at a detector. Finite-wavelength prediction needs spatially and temporally resolved records. The experiment still assumes Newtonian time, spatial geometry, the binding law and a weak radiative propagation and detector law. No nonlinear Einstein dynamics were recovered.

## What was proved

In an inertial frame let ρ be mass density, j the mass current and momentum density, and T the symmetric flux of momentum. Use local conservation of mass and momentum. For the trace-free mass moment Q of a fixed volume V, with outward normal n, two integrations by parts give
$$
\ddot Q=\mathrm{STF}\!\left[
 2\int_V T\,dV
 -\oint_{\partial V}\big(x\otimes Tn+Tn\otimes x\big)\,dA
 -\frac{d}{dt}\oint_{\partial V}(x\otimes x)(j\cdot n)\,dA
\right].
$$
STF removes the trace from a symmetric tensor. The volume term adds kinetic momentum transport and binding stress. The first surface term accounts for forces across the measurement surface. The final term accounts for the changing second mass moment carried across it. In a fixed box crossed by an exact manufactured mass flow, omitting traction or the mass-transport derivative produced errors **12.90 or 5.41 times** the actual tensor norm at one frozen time. Changing the local stresses by a symmetric divergence-free contribution can change the volume integral without changing the corrected result. The full formula fixes a source moment, while leaving some microscopic stress distributions observationally equivalent for that measurement.

For Newtonian self-gravity the specified field stress is $(g_i g_j-\delta_{ij}|g|^2/2)/(4\pi G)$. Its divergence is $-\rho g_i$ when $\nabla\cdot g=-4\pi G\rho$ and $\nabla\times g=0$. Adding it to the matter flux therefore restores the local momentum balance. This is a version of the tensor virial identity. Stress formulas for quadrupole wave extraction and conservative numerical formulations of Newtonian self-gravity already exist in established physics. The new project test concerns whether restricted local records suffice, and where they cease to suffice. [Blanchet, Damour and Schäfer (1990)](https://doi.org/10.1093/mnras/242.3.289) · [*Gravitational waves from 3D core-collapse supernova models*](https://academic.oup.com/mnras/article/486/2/2238/5435506) · [Mullen, Hanawa and Gammie, conservative self-gravitating hydrodynamics](https://arxiv.org/abs/2012.01340).

## Independent source comparisons

Errors are RMS Frobenius norms of the signed tensor discrepancies divided by the independent target's RMS. Nulls were scored on an absolute scale. Each branch's protocol and decision thresholds were recorded before its evaluation. No case-by-case normalization or phase shift was fitted.

| Source and independent target | Complete local tensor | Error using kinetic momentum alone | Boundary test |
|---|---:|---:|---|
| Four point-binary orbits, eccentricity 0–0.68. Global Kepler mass-moment acceleration | ≤1.62 × 10⁻¹⁵ relative | 55.3–57.7% | At sphere radius 1.60a, omitting surface stress gave 0.321–0.551% error. |
| Two positive-density triaxial dust bodies, evolved under their own Poisson field. Second differences of the material mass moments | ≤2.03 × 10⁻⁹ relative | 84.1% and 92.7% | Omitting the closer traction surface gave 37.1% and 47.7%. Enlarging it reduced the errors to 2.38% and 3.61%. |
| Two nonspherical materials with 54 central-force bonds. Second differences of the inertial point-mass records | ≤8.91 × 10⁻⁹ relative | 99.88% and 100.05% | A fixed plane cutting live bonds gave 26.80% error when traction was omitted and 5.09 × 10⁻⁹ when included. No mass crossed the plane in this control. |

The dust is a finite, pressureless affine ellipsoid measured before any axis collapses. Its full local gravitational and kinetic stresses are sampled independently of the mass moment. A separate direct integration of its density checked the local force at 27 points to within 2.26 × 10⁻¹⁴ relative. The energy drift was below 7.43 × 10⁻¹⁶ relative. An initially spherical collapsing body and a breathing elastic body supplied nontrivial trace dynamics with null trace-free source. In the elastic experiment, bond momentum was deposited along the physical segments crossing each cell. A clean estimator directory contained cell and face records without any positions or bond table.

The point-binary branch requires a qualification about self-force. Its primary calculation retained only the cross stress between the two constituent Newtonian fields. This implements the specified equations without point self-interaction. The synthetic field sampler knew both centers; the restricted emitter received only kinetic, integrated volume and surface records. The near-roundoff agreement is a consistency check of that specified model and quadrature. It is not an accuracy estimate for a measurement of a binary or a theorem about all self-field prescriptions.

In a separately frozen total-field control, excising spherical cores of size d/96, where d is the instantaneous separation, left 0.00965% error. Extrapolating the final two sizes reduced the relative error to 5.41 × 10⁻⁷. A 12% anisotropic deformation of the bare cutoff instead increased the error from 120% to 241% as the core size halved. This control deliberately omitted shape-dependent contact stresses. A physical core or a consistent self-field prescription is necessary for a universal point-particle extrapolation.

## From local source records to detector events

A second restricted calculation propagated the full signed tensors to two screens, along three fixed viewing directions. It compared the resulting weak transverse strains and tidal accelerations with independent derivatives of hidden mass trajectories. The largest relative tidal waveform error was 1.97 × 10⁻⁹ for the binaries and 1.83 × 10⁻⁶ for the active elastic sources. At 84 positive-going tidal crossings the worst timing discrepancy was 1.87 × 10⁻⁷ of the binary period or material time unit, respectively. The finite travel time, weak-field projection, inverse-distance response and calibrated detector clocks were all supplied.

**One frozen expectation failed.** We expected removing the binary surface term at 1.60a to produce more than 1% strain error in at least one eccentric projection. The largest observed error was **0.9038%**. The detector suite passed 88 of its 89 criteria. The surface term remains in the exact identity and was important for other geometries and for the cut elastic material.

A separate observer used only local stress labels and two tagged calibration flashes from each of two stationary source modules. With affine source clocks and identical delays for the calibration signal and modeled wave, the flashes determine which local label contributes to each receiver time. The predicted joint polarization waveform matched an independent mass-position calculation to 4.78 × 10⁻⁹ relative RMS. This procedure does not separately infer clock offset and one-way distance. A smoothly curved clock that agreed at both calibration marks produced 10.78% error; altering one wave's travel time by 0.12 time units without altering the flashes produced 28.98% error. The measured intervals and common propagation rule still require physical justification.

## Why the integrated record can disappear while a wave survives

Place two noninteracting circular spring-bound dimers in parallel planes a distance d apart. Rotate one by 90 degrees. The complete summed time-varying stress tensor cancels at every common source time. Along the viewing axis the two planes' signals arrive at different retarded times. In units of the maximum amplitude for two aligned dimers, the result has magnitude
$$
\left|\sin(\pi d/\lambda)\right|.
$$
At half a wavelength the detector sees the full amplitude. At one wavelength it sees zero. Retaining the individual delayed stresses predicted the independently calculated signed signals within 7.06 × 10⁻¹⁰ of the reference amplitude across 32 configurations. This excludes any universal mapping from the summed equal-time history alone to the finite-wavelength record in the stated linear far-zone model. A compact divergence-free stress perturbation gave a separate formal counterexample. Its material realizability would need an additional constitutive law.

## What is recovered, and what G36 must test

Local mechanical conservation provides the leading source tensor; the systems above show why binding and surface stresses matter. The inertial time parameter, Euclidean distance, constitutive laws, the instantaneous Poisson field or spring force and the outgoing wave law still enter. The measured sources here evolve conservatively without a self-consistent radiative reaction. Combining G34's outgoing radial model with the numbers in G35 would still require a physical rule coupling spatially distributed source events to a dynamical field.

**G36. Can the same spatially resolved local interaction emit a finite-wavelength signal and return its energy and angular momentum to the matter ledger?** Freeze a reciprocal extended matter–wave model and a held-out change of source separation. Keep local source phases through propagation; use an incoming pulse to test causal backreaction. Compare both outgoing detector timing and the mechanical change with local field storage and surface flux. Include a one-way source, a spherical or symmetry null, and a case whose equal-time integrated tensor cancels. The G35 identity supplies the long-wavelength benchmark. State how the clock scale, geometry and material coupling enter, and preserve any disagreement with leading weak gravity. The finite-radius surface identity applies to equal-time stresses. It does not supply the retarded phases of the binding field outside that surface. Nonlinear 3+1 Einstein dynamics and independent empirical validation remain open.

README.md maps each claim to its source records, frozen criteria and replay commands.
