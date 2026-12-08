# G27 · Which part of a material’s stress do clocks measure?

**7 December 2026.** A complete record of the forces exchanged by the bonds of a stationary material determines a stress distributed along those bonds. G27 tested whether those flat-space forces and local momentum conservation also fix the stress that sources gravity. They leave a measurable ambiguity in the class of static material models tested here. Two gravitational couplings give identical flat mechanics and the same total mass, yet a clock in the material core has different predicted readings.

G26 assigned its source stress and showed that it mattered to clocks. G27 obtains the bond stress from two explicit binding potentials. The new test also asks what changes once a single measurement of the material in imposed spatial curvature is available. Every clock reading below is a computed weak-field prediction. No physical clock or curvature measurement was made. [G26 report](tensor_bound_matter_G26.md).

## What a flat observer could measure

Five nodes exchange pairwise forces along ten straight bonds. Four nodes form a tetrahedron and one sits inside it. Each spring has potential $V(z)=kz^2/2+\beta z^4/4$, where $z$ is its extension from its own rest length. We used a regular and a distorted tetrahedron, harmonic and quartic binding, and negative, zero and positive internal load. Choosing rest lengths from the affine dependence of the five vertices makes every node force-balanced without supports. The two binding laws were matched in equilibrium force and differ under finite strain. The 12 configurations have six distinct geometry/load combinations. They are deterministic cases, not independent experimental replicates.

The largest residual force was $1.74\times10^{-16}$. Every source had six rigid modes and nine positive elastic modes. The smallest nonrigid Hessian eigenvalue was 0.239 in reference units. The four outer nodes each carry energy 0.2. The central node carries another 0.2 distributed uniformly over a sphere of radius $b=1.15$. Positive binding energy is included and the constituent rest energies are adjusted explicitly to hold the mass distribution fixed as load and binding law change. A stationary, comoving, transparent material core and ideal clock supports allow readings in its interior.

Let $\ell_e$, $t_e$, $\mathbf n_e$ and $\mathbf x_e$ be the length, tension, direction and starting position of a bond. The minimal stress spreads each force transfer along its path,

$$
S^{(0)}_{ij}(\mathbf x)
=-\sum_e t_e\ell_e n_{ei}n_{ej}
 \int_0^1\delta^3(\mathbf x-\mathbf x_e-u\ell_e\mathbf n_e)\,du .
$$

Its divergence is minus the sum of the endpoint forces as a distribution. Those forces cancel at each node in the equilibrium configurations. Concentrating the entire stress at each bond midpoint can preserve the integrated stress while failing the local identity. Work on microscopic Cauchy stress provides the context for the straight-bond construction and the dependence on what is assigned to each path. [Admal and Tadmor, *A Unified Interpretation of Stress in Molecular Systems*](https://arxiv.org/abs/1008.4819).

## Two gravitational couplings with the same flat dynamics

Give the core a possible response to the intrinsic curvature of its rest space. The fixed material profile is $F(r)=0.025(1-r^2/b^2)^4$ for $r<b$ and zero outside. With $\lambda=0$ or $1$, define

$$
S^{(\lambda)}_{ij}=S^{(0)}_{ij}
   +\frac{\lambda}{4\pi}(\partial_i\partial_j-\delta_{ij}\nabla^2)F .
$$

The added tensor has zero divergence by commutation of derivatives. Compact support makes its integral zero. It corresponds to adding $-\lambda\int F\sqrt g\,R^{(3)}\,d^3x/(8\pi)$ to the material energy in a prescribed static spatial metric. That energy term vanishes in flat space for every flat configuration. Consequently flat trajectories under the assigned matter Hamiltonian, all its binding energies, and every flat force measurement agree between the two choices. Their rest-frame mass densities also agree pointwise. The profile is attached to a material marker. Its size and possible curvature response enter as separate material properties.

For an independent check, we computed the derivative of the full binding and curvature energies in finite metric perturbations. Four wavevectors and four polarizations probe the trace, shear, diagonal anisotropy and longitudinal response. A uniform deformation gives a further null. The evaluator recalculates the proper lengths and spatial curvature without reading the candidate stress. The prescribed metric here is a synthetic measuring device. For the gravitational benchmark the separately supplied static linear spin-two equations give $\Phi(\mathbf x)=\int[\rho+\mathrm{tr}(S)](\mathbf y)/|\mathbf x-\mathbf y|\,d^3y$, with $\Phi$ positive for dust. Since $\nabla^2(1/r)=-4\pi\delta^3$, the potential difference between the two models is $2F(\mathbf x)$ pointwise. Stress improvements with unchanged integrated generators have a field-theory precedent. The numerical factor here belongs to this rest-frame coupling to *spatial* curvature. A spacetime-curvature term can also change the local energy density. [Carroll, *Lecture Notes on General Relativity*, chapter 6](https://sites.astro.caltech.edu/~george/ay21/readings/carroll-gr-textbook.pdf#page=154) · [Callan, Coleman and Jackiw, *A New Improved Energy–Momentum Tensor*](https://doi.org/10.1016/0003-4916(70)90394-5).

## Frozen comparisons

The observable is the slope, per unit source mass $M$, of the outer-to-inner supported-clock tick ratio at $M=0$. A positive slope means the inner clock ticks more slowly than the outer clock. The prediction uses one common dust normalization. We froze signed numerical predictions for every configuration and kept the contact geometry away from ideal line sources. The table gives the **change** in the slope between the curvature-coupled and minimal models, computed by independent integration over the density and true stress trace.

| Clock pair | Where it samples the material core | Change in clock-ratio slope per unit mass |
|---|---|---:|
| Core | Inner clock deep inside, outer clock outside | +0.0366630910 |
| Interior | Both clocks inside at different radii | +0.0148724342 |
| Boundary | Inner clock near the surface, outer clock outside | +0.0001658880 |
| Exterior | Both clocks outside the response region | 0 |

For the positively loaded distorted network with quartic binding, the core-pair slope was **0.467342** using mass density alone, **0.618224** including bond forces and **0.654887** including the core's curvature response. The first change comes from the measured equilibrium forces. The second survives with every one of those forces held fixed. The exterior null refers specifically to the curvature-coupling difference. The original network still has an exterior gravitational field.

Figure 1 compares absolute readings on one distorted network and the signed changes across the four clock pairs. The experiment archive also includes the figure and its plotting script. [Clock comparison](figure_g27.png).

| Test | Minimal coupling | Curvature coupling | Counterexample |
|---|---:|---:|---|
| Finite-wavevector stress conservation | 48/48 | 48/48 | Midpoint assignment 16/48, all at zero load |
| Independently varied material energy | 204/204 in its own completion | 204/204 in its own completion | Using the other completion gives 60/204 in either direction |
| Supported-clock slope | 48/48 in its own completion | 48/48 in its own completion | Using the other completion gives 12/48 in either direction, all exterior |
| Single curved-response datum with known profile | 48/48 transferred | 48/48 transferred | Flat information alone permits both |

The largest absolute conservation residual for either full source was $3.06\times10^{-16}$. The midpoint control reached 0.1293. The largest absolute discrepancy against direct material work was $1.58\times10^{-8}$ against a frozen tolerance of $2\times10^{-7}$. The signed clock predictions and independent integrals agreed within $1.12\times10^{-15}$ against a tolerance of $10^{-8}$. Changing quadrature order, halving the virtual-work step, measuring the far-zone mass, checking source-off and scanning three nonzero source masses are recorded in the archive. The finite-source lapse continuation checks the first derivative only.

## What one additional measurement can identify

With the radial profile and the allowed form of its coupling specified, a single spatially varying curvature perturbation at a separate wavevector can measure its coefficient. The perturbation used the unloaded regular harmonic material and did not use a gravitational clock reading. Finite energy differences inferred $\lambda=-0.000001136$ and $0.999998865$ in the two synthetic completions. Applying those values without refitting predicted the 96 clock slopes across both completions with maximum absolute error $4.17\times10^{-8}$. The readout explicitly applies a metric of known curvature.

A post-primary counterexample tests the assumption that the profile is known. We allowed one additional smooth core profile, keeping both the core radius and the mass density fixed. Its coefficient was set using only the calibration wavevector. The two profiles then agreed on the calibrated response to $8.7\times10^{-19}$ yet predicted core clock slopes differing by **+0.00161996 per unit mass**. Their exterior difference was zero. A second spatial wave number, $5/b$, separated their material responses by $0.00066742$. Both profiles remained nonnegative and their largest principal stresses were at most 0.876 of the core density. Thus a single curvature measurement identifies the coefficient of the specified profile. If the shape is also unknown, even this extra measurement leaves the interior clock prediction ambiguous.

## A check on the energy carried by the stressed bonds

The primary source locates the binding energy at endpoints, leaving ideal lines with stress and no resolved line-energy density. A supplemental calculation moved positive rest energy onto every bond in both models and debited it from the outer nodes. The total mass stayed one and the smallest remaining outer bare mass was 0.045668. Every line had energy per length at least as large as its tension magnitude in units $c=1$. The largest principal core stress was 0.767 of the local core energy density for the primary profile. Reassigning the energy shifted absolute slopes by as much as 0.480, a sizable change. It preserved every difference between the two primary gravitational couplings within $3.61\times10^{-16}$. This is a static component check. The source has no implemented relativistic law for transporting that energy.

## What this establishes, and the next test

In this family, flat local force exchange and conservation determine a working minimal stress and leave open whether the material also couples to curvature. An interior clock can distinguish the completions when its coupling and supports are held fixed. An exterior clock pair is insensitive to this particular compact contribution. A model allowing additional short-range clock–material interactions must account for them before assigning the interior shift uniquely to geometry.

The calculation supplies a Minkowski background, a unit of length, time translations, force laws, an embedding for the bonds, a source profile, the static linear gravitational propagator and the response of an ideal clock. It recovers neither an absolute interval scale nor a universal time or length from events alone. The source geometry is prescribed and its active stress is computed from the stated matter model and curvature completion. Clock universality is imposed here. The two distinct potentials test source materials. They do not represent two independently simulated clock species.

**G28 will test whether the interior difference remains observable in a spacetime-covariant source-and-detector model.** Freeze a scalar-curvature coupling that changes the allowed local energy density as well as stress. Compare both descriptions of the same exchange, including the direct clock–material interaction induced by a change of field variables. Use two probe couplings, disjoint versus overlapping sources, and an exterior null. The aim is to identify an invariant reading and which inputs fix it. Deriving the 3+1 nonlinear Einstein equations and extracting clock and distance units from event dynamics remain open.
