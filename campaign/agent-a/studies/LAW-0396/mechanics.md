# One local energy and two independent readouts

## Dynamics and calibration

Use the same N=34 hopping Hamiltonian as the clock. On each bond put two equal endpoint masses with a relative coordinate q_j and momentum p_j, a free center of mass X_j,P_j and an internal spring. The externally surveyed site spacing a does not stretch. Gauge a hop with a link phase if needed. The classical support evolves under the expectation of

    H = Σ_j [ P_j²/(4m) + p_j²/(2μ) + κ q_j²/2 − (J₀−g q_j) B_j ],    μ=m/2.

The fermions evolve under its quadratic quantum part. This is Ehrenfest dynamics, not a quantization of the springs. B_j has norm one, so completing the square bounds each bond energy below by −|J₀|−g²/(2κ). Hence momenta and strains remain bounded on finite rings with finite energy. Free centers can drift. Choose resting centers and uniform q,p. This sector is invariant because every occupied plane-wave projector commutes with the instantaneous Hamiltonian. The one-body modular calculation is conditional on this preparation.

Use units a=ℏ=J*=1. Supply g=1/4, κ=μ=1, with q measured in spacing units. Calibrate J* at the initial equilibrium from the first neutral transition ΔE₁=4J* sin(π/N). The measured equilibrium condition and hopping give q₀=−gb₀/κ, J₀=J*+gq₀, b₀=2Σ_occ cos k/N. Thus b₀=.6375265557, q₀=−.1593816389. Calibrate the modular slope separately on the first positive L=4 cost. Do not tune the spring to a modular energy. Site phases, mark zero, mechanical compliance, inertial mass and the hopping derivative must be known independently. Varying g and resetting J₀ gives the same equilibrium hopping and clock with different compliance response.

For h=1,3 exchange one fermion from π/2−hπ/N to π/2+hπ/N. The transition is a neutral particle-hole preparation. A translation-covariant momentum-selective drive with a lowering reservoir shift of energy ΔE_h and crystal momentum 2hπ/N can implement the exchange at clamped q₀ (the Hermitian sum of the forward and reverse resonant transfers swaps the two joint states). The prepared pump loses exactly those quantities. Momentum is modulo 2π in lattice units. The control is spectrally addressed over the ring and requires an external stop. This is not a point source or a derivation of continuous spatial momentum from the lattice. After release the local law alone propagates the state.

## Stress, flux, entropy

For q = x_right−x_left relative to a reference length, right force F=−κq−g b and left force −F. Tension is −F. There is zero net slider momentum and no hidden rigid recoil. The particle-hole step gives

    Δb = −4 sin(hπ/N)/N                 ΔE_h = −NJ* Δb
    Δq(t) = −g Δb [1−cos(ωt)]/κ         p(t) = −g Δb sin(ωt)/ω
    ω² = κ/μ                            work rate per bond = F q̇ + (κq+gb) q̇ = 0.

The uniform state carries a constant current. For general initial conditions let H_j be the jth energy summand. The explicit parameter derivative cancels the spring work and d⟨H_j⟩/dt is the difference of the adjacent energy fluxes i⟨[H_{j−1},H_j]⟩/ℏ and i⟨[H_j,H_{j+1}]⟩/ℏ. The number current is 2J_j Im⟨c†_j c_{j+1}⟩/ℏ at zero phase. A link transforming with phase χ_j−χ_{j+1} cancels site rephasings. The time-dependent case also requires a scalar connection. A cut losing charge sends exactly that charge through its boundary. The phase pulse in [check.log](check.log) has current −.254124 and the continuity equation closes. The mechanical sector is neutral. There is no autonomous Maxwell field. These conservation statements concern energy, number, endpoint forces and lattice translations. A relativistic conserved stress tensor for gravity has not been constructed.

|h|ΔE|ΔF at fixed ends|Peak right momentum|First turning displacement|Source recoil in crystal units|
|---:|---:|---:|---:|---:|---:|
|1|.369073438|.002713775|.002713775|.005427551|−.184799568|
|3|1.094651960|.008048911|.008048911|.016097823|−.554398704|

[Independent displacement calculation](check.py) diagonalizes the site Hamiltonian with both momentum degeneracies, replaces the plane wave, computes the force from the density matrix and integrates 68 endpoints through the first half cycle. The readout is the difference of position marks. At relative tolerance 10⁻⁶ the second work check fails 10⁻¹⁰. At 10⁻¹² both pass and reproduce the closed turning points. These are numerical measurements. No independent hardware strain data accompany the ion experiment. The internal displacement could change a surveyed area by a transverse width times Δq in a physical apparatus. Neither width nor area is defined through entropy.

For the excited Slater determinant replace the restricted C by C′=C+ΔC with ΔC the difference of outgoing and incoming plane-wave projectors. Entropy is the sum of Bernoulli entropies of the restricted eigenvalues. The derivative along an infinitesimal statistical mixture of ground and excited states is tr kΔC even though the mixture need not be Gaussian. For the full transfer ΔK−ΔS is relative entropy.

|h|L|ΔS full transfer|Derivative ΔK|2π ΔB|Calibrated L=4 gap slope × ΔB|
|---:|---:|---:|---:|---:|---:|
|1|4|.078967|.086166|.086092|.084940|
|1|8|.265633|.372238|.372051|.367075|
|3|4|.203618|.255788|.255343|.251928|
|3|8|.554533|1.106610|1.103484|1.088724|

Thus the second transfer at L=8 has D=.552077 nats. Even the linear response at that setting misses the exact geometric prediction by .003126. Fitting the first entropy transfer instead gives 6.288577, while the last requires 6.300986. An integrated success on one probe does not identify the operator.

## Rival with exactly the same sea

Write t=cos k, u=sin(π/N), F=t²(t²−u²)² and d=Σ_occ t³F/Σ_occ tF=.8895226615. Replace t throughout the uniform hopping dispersion by

    t′ = t [1 + λ F(t)(t²−d)],       λ=.9.

This is a range-nine hopping polynomial. For nonuniform supports use the average of the traversed slider coordinates on each hopping path, with a product of parallel transporters. Each term is finite range. Since 0≤F≤1, 0<d<1 and |λ|<1, the sea is identical. The correction vanishes to first order at the Fermi surface and vanishes at ±u. The occupied sum is unchanged by construction. Thus even vacuum tomography of all regions, speed, ground energy, equilibrium tension, first gap and first displacement cannot choose the law. The second gap becomes 1.094387135 and the turning displacement .0160939285. The split is 242 ppm. Aim below 48 ppm combined one-sigma ratio error for five nominal standard deviations, including dispersion and g drift. The whole equal-time vacuum is insensitive to this change. An independently prescribed microscopic energy density inserted into a weighted boost could distinguish it.

**Distance and hidden stress.** Pulling back exterior modular maps along the equal exterior-state wirings of 0395 gives identical observable flows, while internal distances remain two and four hops. Physical access to interior stresses or a calibrated propagation speed adds data. On the ring, single-site occupations remain 1/2, so onsite number probes miss 100% of each ΔE above. Bond measurements recover it. This is an operational missing-energy control. There is no galactic abundance, lensing or equation-of-state prediction.

**Gravity.** Holding the entire initial sea fixed while varying g changes the observed strain by a free factor. For a stationary area law δS_geom=δA/(4G), even an exact δS_matter=2πδB requires a separate area dynamics or equilibrium postulate and a stress normalization to relate them. The network has neither a dynamical Lorentzian metric nor spin-two modes. It predicts no new merger area, Newton coefficient or Einstein equation. A count cannot fix G twice in this apparatus.
