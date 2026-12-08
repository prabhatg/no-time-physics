# G21 · Can a stressed material generate the missing gravitational delay?

**7 December 2026.** Adding a stress-bearing medium reversed G20’s incorrect sign for the radial echo. Its predicted shift then exceeded weak-field general relativity by a factor of 2.77–7.64. A signal guided around the shell shifted in the opposite direction from GR. Comparing the radial gap with the change of circumference radius exposed a limitation of the material rule that cannot be repaired by changing its stiffness alone.

## What was frozen

The shell occupies reference radii 12 to b, with b=72 or 96. The outer surface is held fixed. The inner surface is traction-free. A central source pulls inward with unit-density body force −M/r² to first order. The model uses the previously stipulated G01 clock rate A=exp(−M/r), unit reference bond length, c=G=1 and equilibrium on a flat three-dimensional material reference space. The gravitational source is external. The material does not act back on it. M=0 supplies the sole signal calibration. The known GR benchmark was available before the test. Neither material choice was fitted to it.

The reference bonds have the 12–6 potential U(x)=ε(x⁻¹²−2x⁻⁶), with x the separation in reference bond units. The elastic energy is the sum of the quadratic changes in energy along six unoriented bond axes of an icosahedron. An affine strain e along a direction n changes the fractional bond length by n·e·n. The energy density is K/2 times the directional average of its square. K=3 and 4.5 set the two material stiffnesses. The fourth angular moment gives Lamé moduli λ=μ=K/15. This is an affine continuum approximation to central bonds. It supplies microscopic motivations for the force and signal laws and assumes an embedding, atomic scale and continuum stress balance.

The signal uses the G20 ratio of available dissociation energy to local tangent stiffness on ideal test bonds that strain with the material. At x=1+e its proper travel cost relative to flat calibration is

$$s(x)=\sqrt{\frac{-U(x)/\epsilon}{U''(x)/U''(1)}}=1+\beta e+O(e^2),\qquad \beta=10.5.$$

The slope follows from U′(1)=0 and U‴(1)/U″(1)=−21. The gate acquires the local clock-rate factor A in coordinate time. Multiplying an entire potential by A changes its depth and tangent by the same factor. The spatial readout therefore comes from strain. We count the delay once per reference link in the long-wavelength limit. Adding the displacement of endpoints as a further path delay would double-count the material response. The signal, supported clocks and free massive probes have stipulated couplings. No equation of this model evolves the spacetime metric.

## Three observations at two supported rings

For each material and outer support, the emitter is at reference label R=20, 32 or 48 and the second ring at R+L with L=6 or 12. The primary observations are source-induced slopes per unit M at M=0. Coordinates used in the GR benchmark are isotropic. The first two observables compare supports identified by the same reference labels, which is part of the experiment. The third eliminates any smooth relabeling of radius at first order. Write v(r)=du(r)/dM at zero source and β=10.5.

| Observation | Material prediction per unit mass | Weak GR prediction per unit mass |
|---|---|---|
| Round trip along the radius, timed on the launch clock | 2[β(v(R+L)−v(R))+ln(1+L/R)−L/R] | 2[2 ln(1+L/R)−L/R] |
| Round trip along a supported circular arc, angle θ=0.2 | 2θβv(R) | 2θ |
| Lapse-corrected radial length less the change in signal-inferred circumference radius | 0 | ln(1+L/R) |

For the last measurement, infer each circumference radius from the guided path length per radian at that ring. Infer the radial length by correcting local propagation times for the known lapse. This compound observation uses distributed lapse or clock readings; it is not the raw delay on one launch clock. If the radial displacement is u, the radial and hoop strains are u′ and u/r. The first-order radial optical length accumulates β[u(R+L)−u(R)]. The difference of inferred circumference radii acquires exactly the same change. This follows from compatibility with a single displacement field for any constant β. In weak GR the local isotropic spatial scale is 1+M/r. Each circumference radius is r+M to first order, while the radial gap gains M ln(1+L/R). The cancellation in the shell is a statement about its effective spatial readout at leading order. It is independent of the choice of radial label and of the elastic boundary solution. [Spherical elasticity, Bower §4.1](https://solidmechanics.org/Text/Chapter4_1/Chapter4_1.php) · [Weak-field metric, Carroll §6](https://astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf#page=155)

## Results and controls

| Source-induced signal | Within 1% of GR | Material signal divided by GR signal |
|---|---:|---:|
| Radial round trip | 0/24 | +2.770 to +7.643 |
| Guided arc round trip | 0/24 | −7.997 to −2.019 |
| Radial gap less change of circumference radius | 0/24 | Magnitude below 5.7×10⁻¹⁵ |
| Supported-clock ratio | 18/18 | 1.000001 to 1.000075 |
| Relative acceleration on release | 18/18 | 0.999466 to 0.999986 |

The 24 spatial cases cover six measurement paths, two stiffnesses and two supports. The arc uses only the inner ring, so the two gap lengths repeat each of 12 distinct material–ring settings. The 18 clock and fall controls cover six paths and three nonzero source masses. Their input laws are inherited from G01 and are independent of stiffness and support. The comparison fails at the spatial readout. A rigid, lapse-only control gave negative radial echo slopes on all paths, as in G20. An imposed GR optical scale passed all three spatial comparisons on all 24 configurations. This control uses the GR spatial coefficient as input and checks the readout implementation.

The finite-source cross-check evaluates the nonlinear gate on the leading elastic displacement. For M=0.0005, 0.002 and 0.008, the largest absolute gap excess as a fraction of the leading GR effect was respectively 0.139%, 0.557% and 2.222%. The ratio shrinks toward zero as the source weakens. At zero source all return shifts and gap excesses vanish to numerical tolerance. The finite-mass results probe the gate expansion and omit second-order elastic and gravitational forces.

## Independent solution and reproducibility

The radial weak form minimizes the angular bond energy plus the work against the inward load. A piecewise-linear finite element solver assembles it directly from the six directions. In the independent continuum solution v(r)=Pr+Q/r²−C, where C=1/[2(λ+2μ)]. Outer clamping fixes Q=Cb²−Pb³. Zero inner radial stress gives P=C[4μb²/a³+2λ/a]/[3λ+2μ+4μb³/a³], a=12. The largest nodal error against this solution fell from 5.57×10⁻⁵ through 1.39×10⁻⁵ to 3.48×10⁻⁶ on 336, 672 and 1,344 elements. The largest discrete force residual was 2.0×10⁻¹¹. An independent numerical derivative of the gate gave 10.50000000019. All 81 components of the isotropic fourth angular moment were checked.

The archive contains the frozen protocol and pre-run hash, deterministic enumeration, solver, independent checks, environment, raw tables and replay commands. The result rules out a spatial signal proportional at first order to a single compatible strain with a common constant response in radial and hoop directions. Models with an independent internal field or locally changing natural bond lengths can evade that particular cancellation. Whether they produce the required amplitude, clock coupling and source dependence remains open. Recovery of the Lorentzian Einstein field equations in 3+1 dimensions is a further test.
