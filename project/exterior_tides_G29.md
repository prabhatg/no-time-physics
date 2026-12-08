# G29 · Can a clock in vacuum read a material’s tidal deformation?

**Research checkpoint, 7 December 2026.** Yes, in the leading weak-gravity model tested here. A trace-free tide stretched or sheared a self-bound spring network while its total mass stayed fixed. Starting with the masses, bonds and stiffnesses, we predicted how each mass would move and froze the predicted changes in exterior clock ratios and light echoes. All 240 signed predictions passed a separate calculation from finite deformations. A quadrupole captures the distant response. A nearby clock pair can resolve finer details of the mass distribution.

This answers a different question from G28. There, a compact change in a curvature coupling shifted a clock while it overlapped the source. Here, no clock or light path entered the source. The exterior field changed because mass moved. The gravity law and clock law were assumed in both calculations. The result establishes a transfer from binding forces to gravitational readings within that model. [G28 report](covariant_clocks_G28.md).

## What is supplied, and what is predicted?

The body consists of two concentric octahedral shells with six masses each, at rest radii 0.55 and 1. Their total masses are 0.36 and 0.64. All 54 initially unstressed central springs have energy $k(\ell-\ell_0)^2/2$ evaluated at their actual length. Materials A and B differ in their four classes of spring stiffness. Newtonian inertial masses, spring constants, rest lengths, Euclidean geometry, a mechanical time unit and a static applied acceleration $\epsilon T\mathbf x$ are given. The symmetric matrix $T$ has zero trace. Total mass and the unloaded outer radius are the mass and length units. The center and orientation are registered against the unloaded body.

At infinitesimal load, the Hessian of the sum of bond energies acting on the nodal displacement per unit tide gives the applied force $mT\mathbf x$. Each body has six rigid modes and 30 positive elastic modes. We solved for the nonrigid displacement first, with no gravitational readings. From it we computed the derivative of the mass quadrupole, using the convention

$$
Q_{ij}=\sum_a m_a\left(x_{ai}x_{aj}-\tfrac13|\mathbf x_a|^2\delta_{ij}\right).
$$

A prime denotes differentiation with respect to $\epsilon$ at zero. Cubic symmetry permits two quadrupolar susceptibilities, one for diagonal stretch and one for off-diagonal shear in the body axes. They are reported as the coefficients relating $Q'$ to $T$ in the corresponding sector, in the reference mass, length and tide units. A separate calculation that summed the spring energies by symmetry reproduced the full displacement solver's quadrupole components to $3.13\times10^{-17}$.

| Material | Diagonal stretch susceptibility | Shear susceptibility |
|---|---:|---:|
| A | 0.03340327 | 0.02709276 |
| B | 0.02982732 | 0.01600380 |

For material B, inferring the shear response from diagonal stretch alone would overstate it by 86.4%. Stiffness and symmetry matter even before a clock is introduced. The comparison with tidal deformability in established physics is the relation between an applied quadrupolar tide and an induced mass moment. This discrete cubic material has no single isotropic stellar Love number. [Hinderer, *Tidal Love numbers of neutron stars*](https://arxiv.org/abs/0711.2420).

## Two independent ways to obtain the exterior readings

The prediction used the unloaded Hessian, then differentiated the potential of each mass. For a support at $\mathbf r$,
$$
U'(\mathbf r)=\sum_a m_a
\frac{(\mathbf r-\mathbf x_a)\cdot\mathbf x'_a}{|\mathbf r-\mathbf x_a|^3}.
$$

The evaluator independently solved for the finite equilibrium of the length-dependent springs at six signed loads. It then summed the potentials of the displaced masses at the supports and evaluated the closed optical path integral. Centered differences and step refinement estimated the zero-load limit. The maximum entry discrepancy for the eight induced quadrupole tensors was $7.41\times10^{-14}$. The observed contact forces balance on the allowed displacements. Holding an oblique orientation can require an applied torque at second order in the tide; the force checks retain that reaction.

For an emitter at $\mathbf a$ and reflector at $\mathbf b$, the clock observable is the frequency ratio at $\mathbf b$ relative to $\mathbf a$. The echo observable is the emitter’s proper round-trip time divided by its flat value. Their normalized induced slopes are
$$
C=U'(\mathbf a)-U'(\mathbf b),\qquad
E=\frac{2}{L}\int_{\mathbf a}^{\mathbf b} U'(\mathbf r)\,d\ell-U'(\mathbf a),
\qquad L=|\mathbf b-\mathbf a|.
$$
Multiply these slopes by $\epsilon\kappa$, with $\kappa=GM/(a_0c^2)$ for outer rest radius $a_0$, to obtain the leading dimensionless changes. No value in the table is a prediction in hertz or seconds. The $-U'(\mathbf a)$ term accounts for the emitter's ticking. The unperturbed ray suffices for the first-order fixed-endpoint travel time by stationarity. A separate numerical bent-ray solve tested that step. [Teyssandier and Le Poncin-Lafitte, *General post-Minkowskian expansion of time transfer functions*](https://arxiv.org/abs/0803.0277).

In both arms of the simulation we applied the same external tide. The control held the mass distribution rigid. Taking the difference removed the direct potential of the driver at the identical supports and isolated the response of the source. An explicit injected quadratic driving potential verified this subtraction. A mismatched control left a clock bias of 0.0162 in one finite-load example. The calculation retains leading weak gravity and leading slow-matter mass density. The driving apparatus, its compensating stresses, and stress as an active gravitational source at the next order in $1/c^2$ would be needed for a complete relativistic treatment.

## Results in vacuum

Two materials, two body orientations, two tidal patterns, three support-pair geometries and five distances gave 120 configurations, each measured with clocks and with a light echo. The two readouts share the same deformed material; the counts measure deterministic test coverage. The largest discrepancy of the complete mass-displacement prediction was $1.96\times10^{-10}$ after multiplication by $R^3$, below the frozen $2\times10^{-7}$ tolerance. All 230 resolved nonzero variations reversed sign with the tide. The rigid-only model failed those 230 comparisons. Omitting the emitter's ticking failed 110 of 120 echo comparisons.

**An example shows what the quadrupole misses.** Put material A along the applied diagonal tide, the emitter on the positive x-axis and the reflector on the positive y-axis, both at 1.65 outer radii. The complete source predicted $C=+0.0312473$ and $E=-0.0124379$. Keeping only its quadrupole predicted $+0.0178463$ and $-0.00223079$. Omitting the emitter-clock correction even reversed the sign of the echo prediction, to $+0.00709163$. At 16 radii the same quadrupole predicted a clock slope of $+1.95722\times10^{-5}$ against $+1.96293\times10^{-5}$ from the direct calculation.

The leading exterior potential derivative is $3\,\mathbf n^\mathsf T Q'\mathbf n/(2R^3)$. Inversion symmetry eliminates the odd multipoles. An additional calculation kept the degree-four moment. Each table entry is the root mean square over 48 clock and echo values at that radius, with each error divided by $\|Q'\|_F/R^3$. This common scale allows angular nulls to be included.

| Radius in outer-radius units | Quadrupole error | Error through degree four |
|---:|---:|---:|
| 1.65 | 0.497705 | 0.285492 |
| 2.25 | 0.206474 | 0.067700 |
| 4 | 0.059121 | 0.005774 |
| 8 | 0.014571 | 0.000347 |
| 16 | 0.003635 | 0.0000215 |

When distance doubled from 8 to 16 radii, the normalized quadrupole error fell by a factor of 0.24946. The frozen interval was 0.18–0.32, consistent with a leading $1/R^5$ residual on a $1/R^3$ quadrupole scale. The precision of a full-source computation therefore should not be attributed to its quadrupole truncation. [Exterior clock and echo figure](figure_g29.png).

## What could exterior clocks reconstruct?

A separate synthetic instrument used angular clock readings on a vacuum sphere and a common reference clock. Subtracting the angular mean eliminates that reference. Projection onto the five independent symmetric, trace-free angular components isolates $Q'$; higher angular orders integrate to zero even on a sphere just outside the body. The inference used only clock readings, directions, angular weights and the prescribed shell radius. It did not receive the spring solution or mass positions.

The full angular array recovered all four aligned material/load tensors at three radii (12 reconstructions), with maximum relative error $1.97\times10^{-11}$. Using the reconstructed tensor from 1.65 radii to predict previously unused directions at 16 radii gave a maximum group RMS error of 0.243% relative to the group signal. A six-axis clock array provided only two independent diagonal combinations. In the shear cases its largest angular signal was $4.71\times10^{-14}$ even though the full array recovered nonzero shear. The method assumes known clock positions and a common radial unit; it does not reconstruct an absolute distance scale.

## Controls, convergence and scope

- **Source and orientation.** Mass and center remained fixed. Rotating the source, tide and supports together changed the differential readings by at most $3.34\times10^{-16}$. Rotating the crystal alone changes how the occupied sectors of its susceptibility respond. The G28 contact control gave a nonzero interior field of 0.0125 and an exterior magnitude below $3.42\times10^{-19}$ along the tested paths.
- **Optical propagation.** In the independent optical suite, six absolute bent-ray coefficients agreed with the frozen straight-path formula within $4.48\times10^{-9}$, and three signed shape differences within $1.56\times10^{-11}$. The finite-field continuation checks differentiation and optical stationarity. No nonlinear Einstein solution was used.
- **Continuous source.** Giving a uniform sphere a prescribed infinitesimal volume-preserving affine strain generates a pure quadrupole exterior tangent. Direct volume integration passed 36/36 comparisons, including an observer at 1.08 radii, with maximum slope error $4.40\times10^{-10}$. Coarser integration missed that accuracy. At finite strain 0.04, higher multipoles reappeared. This separates a genuine lattice near-field effect from a numerical failure of the multipole formula.
- **Resolution and failures.** On the coarse angular clock grid, the maximum relative tensor error was 1.776%. Near-source quadrupole-only predictions, the sparse shear array, the rigid-only model, and the omitted emitter correction are retained in the archive alongside the successful comparisons.

## Can local updates reach the same equilibrium?

A supplemental test replaced the global linear solve with one local operation: choose a node and minimize the spring energy with its immediate neighbors held fixed. In 12 runs across two materials, two loads and three schedules, every schedule that repeatedly visited all nodes recovered the reference quadrupole to within $3.01\times10^{-17}$ after 3,072 node updates. Reversing node order or drawing a new permutation each sweep changed the path to equilibrium. All four schedules that permanently skipped the inner shell failed, as did every run stopped after only 12 updates. Because the reference body is centered and has isotropic second mass moment, a small unregistered rigid displacement or rotation leaves its first-order quadrupole unchanged.

This makes a limited statement relevant to the project's time question: the static quadrupole can be computed from local changes without assigning a duration to each update. The number of updates is a solver count. The check supplies the bond geometry, external forces, energy-minimization rule and choice of which node to update. It does not predict how fast a real material relaxes or how a physical clock ticks.

The field is the established leading gravitational field of moving mass in a sequence of static equilibria. Solving for the elastic response required physical masses, distances and stiffnesses. Reading the field required the weak Einstein metric, ideal supported clocks, a propagation speed and prescribed support locations. This is a numerical physics comparison, with no claim of an observed laboratory signal or of deriving the Einstein equations, time, or distance from events.

## Next question

**G30 should replace the prescribed trace-free tide with a finite gravitating companion.** Vary its mass, separation and direction. Subtract the common acceleration of the primary's center and compare its differential force at each mass with the uniform-gradient tidal approximation. Freeze predictions for the source distortion and vacuum clock/echo changes before scoring. Use the same companion field in rigid and deformable controls, retain fixed-reference and locally measured readings, and test the range over which the induced quadrupole scales with companion mass divided by separation cubed. This would test a specific link from one body's mass to another body's deformation. The gravitational exchange law would still be an input.
