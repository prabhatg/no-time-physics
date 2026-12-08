# G36 · Can the interaction that emits a wave also change its source?

**7 December 2026 · Physics without fundamental time**

A single local interaction produced interference, changed the emitters’ angular momenta and balanced the energy and axial angular momentum crossing two screens. That result holds for interacting rotors and a two-component wave on a line. Two tests exposed the limits of using this as a gravitational source. Material orientation alone failed to predict the changing mass quadrupole on held-out source motions. In a separate weak-gravity benchmark, full cancellation at both axial detectors coexisted with substantial emission elsewhere. Measuring energy loss in three dimensions requires more information than these two screens provide.

## The reciprocal interaction

G35 recovered a leading long-wavelength mass-quadrupole source from specified local stresses. Its source trajectories did not respond to radiation. G36 assigns two mobile *orientations* to supported positions on a chain. Their centers stay fixed. Each rotor has angle θ, inertia I and angular momentum p. A two-component elastic displacement u transforms by twice the physical rotation angle around the chain axis. Its local weighted value at rotor i is Uᵢ. The source orientation qᵢ=(cos 2θᵢ,sin 2θᵢ) couples through one potential,
$$
H_{\rm int}=-g\sum_i U_i\mathbin{\cdot}q_i .
$$
The field receives a force along qᵢ. The same potential torques the rotor by twice g times the component of Uᵢ perpendicular to qᵢ. The complete Hamiltonian contains the rotor kinetic, field kinetic, spring and contact energies. Its continuous axial rotation symmetry gives
$$
J_z=\sum_i p_i+2\sum_j (u_{jx}\pi_{jy}-u_{jy}\pi_{jx}).
$$
Here π is field momentum. The factor of two follows from the supplied double-angle transformation. The derivation scores field and matter separately, including the signed flux through both boundaries. When a boundary cuts a distributed source it also intercepts a contact transfer. Exact finite-volume experiments recovered both balances, and suppressing the reaction torque broke them.

The primary simulation compared a signed component of **field velocity** at each screen with the independently delayed contributions of the two rotors. This measurable quantity in the mechanical model has its own units. The GR strain and energy flux used below belong to a separate benchmark.

## Emission, recoil and finite-volume accounting

Two weakly coupled sources started with opposite local source vectors. At half a wavelength of separation their signals reinforced at the right-hand screen; its late carrier magnitude was **1.00117** in units of the predicted constructive amplitude. At one wavelength it fell to **0.000541**. The finite run also contains startup waves. A model that keeps only the instantaneous sum of the source vectors loses this separation dependence.

In the constructive run the emitters lost 0.00123735 energy units and 0.00315724 angular-momentum units. Of that, 0.00096998 energy and 0.00247604 angular momentum had crossed the screens by the end of the run. The rest was in the field and its contact with the emitters. Across the trajectory the largest residuals were **1.98 × 10⁻⁷** and **8.63 × 10⁻⁹** of the respective peak outward transfers. Removing feedback kept the material motion unchanged while waves escaped. The residuals then exceeded the respective exported amounts. Increasing the coupling tenfold also caused a counterexample to the weak-source approximation. Keeping the free source phases predicted the wrong signed waveform by 1.637 times the constructive amplitude on the right, even though the reciprocal model continued to balance.

A separately frozen follow-up gave a predictor only the measured local rotor angles. Using their actual histories in the continuum retarded wave law reduced the strong-coupling right-screen error from 1.637 to 0.00222. A Green function computed independently for the actual lattice reduced it to 1.63 × 10⁻⁶. Most of the original discrepancy came from holding the emitting matter on its free trajectory.

An independent incoming-pulse calculation used two other rotors and three spatial resolutions. In the held-out arrangement at separation 4.25, the pulse changed their angular momenta by **+0.00299994 and −0.00077552**. Integrating the free-wave torque in advance predicted **+0.00300000 and −0.00077646**. With feedback disabled the pulse still reached both rotors, but both impulses vanished. The zero response before arrival here is a property of the specified finite-stencil update with one site traversed per time step. It is not evidence for an independently recovered light cone.

The signs cannot generally be guessed by allocating outgoing power among the sources. In a separate harmonic solution at quarter-wavelength separation, the weaker rotor gained angular momentum at a rate of +0.15935 while the stronger rotor lost it at −0.95608. Their sum balanced the outgoing flux. These are reaction torques on maintained harmonic trajectories; the nonlinear emitting-rotor and incoming-pulse runs above evolved the matter itself.

## Where the proposed source fails the gravity comparison

**Frequency and torque.** Two internally coupled rigid rotors carrying four point masses provided an independent source reference. Their mass positions determine a projected quadrupole Q proportional to the inertia-weighted sum of exp(2iθ). Its second derivative per rotor includes both −4ω² and 2i times the angular acceleration. A once-calibrated orientation amplitude therefore missed the changing quadrupole by **126.6%** in an internally torqued case. At one instant the complete orientation sum vanished while the reference had |Q̈|=6.12 in model units. No fixed source gain can repair this case. G35's stress reconstruction and G36's orientation contact perform different operations. A frequency-dependent transfer or a source built from conserved matter remains possible.

**Angular coverage.** We used prescribed compact circular emitters as sources of a leading, linear, far-zone weak-GR benchmark, retaining the translation phase of each emitter. For opposite source vectors the relative intensity along a ray with μ=cos(inclination) is sin²(πμd/λ). The angular power is the average of this factor weighted by 1+6μ²+μ⁴. A separate calculation projected both tensor polarizations on a grid of directions and integrated their flux. The full angular radiation law here is an established-physics input. [Thorne, *Multipole expansions of gravitational radiation* (1980)](https://doi.org/10.1103/RevModPhys.52.299).

| Separation | Axial extrapolation, as a fraction of four isolated-emitter powers | Integrated weak-GR power in the same units |
|---|---:|---:|
| Half a wavelength | 1 | 0.71481 |
| One wavelength | 0 | 0.43908 |
| Two wavelengths | 0 | 0.48432 |

At one and two wavelengths both signed axial records vanish in the monochromatic benchmark. The total powers are respectively **1.7563 and 1.9373 times a single emitter's power**. Even the complete pair of axial histories cannot determine total power throughout this source family. The one-dimensional nonlinear rotor run has small finite-time leakage; the exact axial null refers to the separate analytic family. A second construction used finite-duration bursts whose beginnings and ends also cancel on both axes. The four-source configurations emitted about **3.9800 and 3.9898** times the isolated-burst energy. The larger spacing missed the preregistered coarse-to-fine convergence target for both handednesses: **0.1281%** change against a **0.0001%** limit. The independent frequency-domain evaluation agreed with the original fine grid to 4.93 × 10⁻⁸ in the recorded relative comparison. A subsequent finer grid is reported separately from the frozen results. Signed net axial angular momentum reversed with source handedness.

**Static stability.** Conservation alone does not ensure that this interaction describes stable isolated matter. A constant shift of a massless field with free boundaries costs no gradient energy, and lowers the linear contact energy without bound for a nonzero net source. With pinned ends and one centered rotor, a chain of 2K links with stiffness κ has minimum potential −g²K/(4κ). It is bounded at fixed length, and decreases without bound as the ends recede at fixed spacing. This obstruction applies to the original linear contact in one dimension.

A bounded alternative also proved experimentally distinguishable. Completing the contact to a positive square, κ|u−(g/κ)q|²/2, introduces a physical local stiffness κ. It preserves simultaneous axial rotations of the field and rotor. Linear scattering around equilibrium splits into radial and tangential incident polarizations. At angular frequency 0.01, they transmitted **0.2494% and 99.9844%** of incident energy. At 0.40 the freely rotating tangent channel reached an antiresonance with essentially zero transmission. The radial and angle-clamped tangent controls both transmitted about 80.0%. The change stabilizes the potential at the cost of an observable constitutive response. It leaves open the existence of a shift-neutral, universal matter coupling.

## What the reacting clock measures

Using one rotor’s angle as the integration variable reproduced the other rotor's angle and momentum and two field components at 37 readings, to **8.40 × 10⁻¹³** in normalized units. In a pulse that reversed the first rotor, its angle of 0.0035 occurred twice. The second rotor read **0.35814** radians on the advancing crossing and **0.63567** radians on the returning crossing. A passing angle reading therefore needs direction or another clock to identify the event here.

The computation used the Hamiltonian and a common lattice slice to compare remote readings. It is a change of clock in specified dynamics. A similarity transformation increased the assigned site spacing by 80% and the assigned time scale by 40%, with corresponding changes of inertia and coupling. All the sampled dimensionless clock and field records persisted. A physical time or length scale, an operational rule for comparing separated clocks and universal coupling to multiple probes still require independent evidence. [Bojowald, Höhn and Tsobanjan, *An effective approach to the problem of time* (2011)](https://doi.org/10.1088/0264-9381/28/3/035006).

## Next physical question

**G37. Can a bounded reciprocal interaction built from conserved material stress reproduce the signed weak-field signal off the source axis after a single calibration?** Test held-out rotation rates, a torque reversal and a separation that is dark on the axis but bright elsewhere. Check the source's energy and angular momentum against angularly resolved radiation and field storage. Include a shift-neutral coupling and the G36 orientation-only contact as controls; determine what changes at low frequency and whether extra physical scales enter. Nonlinear 3+1 Einstein dynamics, universal coupling, independent interval scales and an empirical prediction remain open.

The archive's README maps every claim to frozen protocols, signed predictions, independent comparison data and executable checks. Across ten score tables, 538 of 540 frozen decisions passed. The two misses concern quadrature refinement in the compact-burst comparator. The later refinement is preserved separately. The archive documents each parameter choice and negative control. All observations in this checkpoint are synthetic.
