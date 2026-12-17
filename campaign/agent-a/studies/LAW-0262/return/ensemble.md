# Loss of coherence does not establish restored symmetry

[Agent B #562](https://github.com/prabhatg/no-time-physics/pull/562) suggested nonthermal symmetry restoration. We find **strong dephasing with persistent axis memory** through the first reference return. Winding is present in the sampled data. The evidence does not establish continuum strings, a wall network or a restored Peccei–Quinn phase.

[Protocol](seeds.md) · [Exploratory tests](walls.md) · [Gaussian initialization](seed.py) · [Cubic evolution](seed.cpp) · [Outcomes](seed.log) · [Line and plane comparisons](README.md)

## Preparation

Continue the [two-field equations](README.md) in 3+1 dimensions. On a periodic box of side 2π/.021, add independent real free field and velocity fluctuations in X and Y with zero DC, 122 nonzero wave vectors with magnitude ≤.063, and the same homogeneous outgoing state as before. Fix the initial equal-time Gaussian covariance to the free massless vacuum in this band. With a Fourier series normalized as a direct sum over discrete modes and dimensionless volume V, use

    E|δX_k|² = (W/f)²/(2|k| V),   E|δX′_k|² = |k|² E|δX_k|².

Draw independent real and imaginary parts with half these variances and enforce conjugacy. This specifies a finite-band classical statistical test. Neither the interacting vacuum nor its transport from inflation has been derived. The longest modes have |k|²≥.000196 in the enlarged volume, compared with the initial radial curvature magnitude ≈.000024. The sampled wavelengths exclude the horizon and short-distance modes. The expected free kinetic plus gradient vacuum energy of the two fields is 2.51×10⁻¹⁹ G⁴ in the main band, too small to alter the printed fractions. We retain it in the work residual and keep the cutoff explicit. There is no continuum renormalization or classical simulation of the full vacuum. Resolving m/2 in the same cubic box would already require over 269 cells per side to meet the axial Nyquist condition. The [line calculation](README.md) therefore uses separate linear and plane data.

## First-return measurement

For field U=(X,Y), measure the zero-mode fraction of squared field amplitude C₂=|⟨U⟩|²/⟨|U|²⟩. It is not a fraction of energy because the potential is nonlinear. At τ=620.75, near the homogeneous first inner turn, we find

| Seed, side, change | C₂ | Wrapped plaquettes | Apparent line density / W² |
|---|---:|---:|---:|
|21, 10|.1036|262|.000293|
|22, 10|.1234|224|.000250|
|23, 10|.1295|158|.000176|
|21, 14|.0765|648|.000517|
|21, 14, box ×1.5 at fixed cutoff|.1369|578|.000205|
|21, 10, cutoff .042|.1305|98|.000109|
|21, 10, initial bath .001|.1036|262|.000293|
|21, 10, initial bath 1|.0967|248|.000277|

Three trials do not give statistical confidence intervals. The additional volume test changes the available low modes and sample. The 10 and 14 grids at fixed volume share exactly the same Fourier seeds. The line count fails to converge.

[SMASH §6.1, Figs. 14–15](https://arxiv.org/pdf/1610.01639#page=45) describes a large growth of both components and a phase distribution approaching uniformity after repeated oscillations. See also the mechanism of [Kofman, Linde and Starobinsky](https://arxiv.org/abs/hep-th/9510119). For uniform phase, ⟨sin²θ⟩=1/2. In our three main trials the corresponding numbers are 2.56×10⁻⁷ to 2.61×10⁻⁶ and ⟨Y²⟩/⟨|U|²⟩ is only 8.62×10⁻⁹ to 1.42×10⁻⁸. The phase has split between two almost opposite directions while retaining the initial axis. A small spatial average alone cannot identify restored symmetry. SMASH has a different inflationary potential, portal and expansion history. Its restoration criterion in f cannot be carried over here. Our input f²=M mₚ and trace coupling instead link a QCD mass hypothesis to the conditional 52 μm laboratory test. A later restoration is open.

Each plaquette counts the absolute integer obtained by summing shortest wrapped phase differences and dividing by 2π. Signed net winding vanishes. On every sampled face we independently verify the same integer by oriented straight-link intersections with each of the ±Y rays. For n sites and physical spacing l in W⁻¹, the dual-link proxy is count/(n l²). A surface proxy is the number of links crossing the tilt maximum (+Y) divided by n l. For the .001 bath at offset +121 it gives .01093 W compared with .01367 W for the opposite branch. At +241 those become .03215 W and .01390 W. Only the boundary winding agrees for both choices. In the unbroken theory a branch surface has no unique energy cost. Even with a tilt these crossings do not establish an equilibrated wall profile. The grid spacing exceeds the cold radial core scale by over two orders of magnitude. Nearly antipodal links are sensitive to interpolation. Exact continuum string and wall densities, and any collapse time, remain undetermined.

## Thermal response and energy

Use a homogeneous relativistic bath with energy R in G⁴ units and trace fraction d=.003 (a test input, not an equation of state inferred from data). From the initial instant of each nonzero bath include the regular completion ln A=εY, ε=f/(√6 M). At unit radius Y=sin θ. Away from this radius the completion is an independent choice. The matter trace adds −εdR to Y″ and

    R′ = −(4−d)hR + εdR ⟨Y′⟩,
    (b³⟨X Y′−Y X′⟩)′ = −b³ εdR ⟨X⟩.

Include R in h, total energy and expansion work. The signed exchange cancels exactly from the total-energy derivative. Absolute sampled energy-plus-work residual is <5×10⁻¹³, charge-source residual <7×10⁻¹⁷. With no prepared bath R stays zero. A collisional SM source is intentionally absent, so these results identify neither the temperature selected by particle production nor the entropy released into the SM. The added initial bath has its full gravitational cost.

At the cold radius m_tilt/W=√(εdR). For R=1 this is 8.72×10⁻⁷, so 621/W spans only .000542 radians of the small-angle response. A rate fast relative to H can be slow on the radial timescale. During the roll angular inertia varies and the cold estimate fails close to zero radius. The Cartesian dynamics in the code maintain the force there. Even the equal-energy initial bath leaves ⟨sin²θ⟩≈2.78×10⁻⁶ at +121. For the .001 bath at +241 in a single coarse continuation the fraction rises to .207, C₂ falls to .0112 and 404 plaquettes wind. This hints at further angular amplification, with no convergence test on that later record. Tilt pinning during a later radiation era and disorder on a microscopic interval are distinct questions.

Resolve positive classical energies by projecting velocity onto the radial and transverse directions. For a lattice link from u to v assign (|u|−|v|)² to the radial gradient and the remaining nonnegative difference |u−v|²−(|u|−|v|)² to the angular gradient. Keep the potential separate. At +121 the three main seeds give angular kinetic plus gradient .0000272–.0000471, radial .0256–.0377 and potential .962–.974 in G⁴ units. With the .001 bath the corresponding values are .0000471, .0377, .9623 and bath .001. Angular gradient energy includes the cost of interpolating nearly opposite phases, a discretization-sensitive assignment. Potential domination and the inhomogeneous background obstruct a unique split into particles. The simulated state provides no pressureless initialization or thermal axion floor by itself.

Run the same replay as [the parent return test](README.md). The three-dimensional outcomes are numerical stresses. No claim of spontaneous symmetry restoration follows from the interval results for the separate homogeneous mode problem.
