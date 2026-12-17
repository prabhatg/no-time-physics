# A cold degeneracy broken by one return

[Design](transfer.md) · [Dirac solver](pulse.cpp) · [Band integrals](pulse.log) · [Pair amplitudes](pairs.log) · [Changes](figure.log)

![Pulse yield and refinement](return.svg)

The left panel uses a limiting homogeneous solution. The right uses the separate [3D experiment](return/README.md). Neither initializes the other.

In the outgoing flat-space limit use x=X/f, Y=0, W=G²/f and τ=Wt. At energy G⁴ the pulse satisfies x′²=4x⁴−2x⁸. Integrate r=1/x with r″=4/r⁵ from r(0)=2^(−1/4), r′(0)=0 and reflect. This removes the long approach to x=0. Evolve each Dirac helicity in the equivalent real two-state basis with Hamiltonian k σ₃+(m/W)F(x) σ₁, k in W units. Start on the lower eigenstate at −T, propagate by unitary midpoint exponentials with the RK4 background, and project onto the upper eigenstate at +T. Both time and momentum use supplied scales. The background is a work reservoir. Expansion during 160/W is small for the cold H but missing spatial perturbations need not be small.

For outgoing amplitudes u,v in the upper and lower basis, n=|u|² and pair coherence u v* has modulus squared n(1−n). Its phase uses the stated real eigenbasis at the endpoint. Reversal transposes the half evolution because each step is symmetric. For half-transition probability P, complete dephasing at the turn gives 2P(1−P). The coherent result lies between zero and 4P(1−P). Pauli blocking is included for this isolated vacuum evolution. No thermal population is assumed. With two Dirac components, particles and antiparticles and two spins each, integrate 4(W/G)⁴ ∫ k²ω_out n dk/π². This is a finite-band excess over the instantaneous vacuum.

| Real profile F | Shell 2.6–3 | Dephased shell | Wider .1–10 |
|---|---:|---:|---:|
| constant 1 | <10⁻³⁸ | <10⁻³⁸ | <10⁻³⁸ |
| x | 1.9022×10⁻¹⁴ | 9.8000×10⁻¹⁵ | 1.9282×10⁻¹³ |
| x³ | 1.9251×10⁻¹³ | 9.9661×10⁻¹⁴ | 2.1670×10⁻¹² |
| x S₁ | 2.5777×10⁻¹⁴ | 2.9043×10⁻¹⁴ | 4.6664×10⁻¹³ |
| x S₂ | 2.1398×10⁻¹⁴ | 1.0169×10⁻¹³ | 4.0173×10⁻¹² |

The cold half-mass is √8 W. At T=80, 200 steps per unit and 320 midpoints per band the held-out S₁ change is +35.51%. Independent refinements from T=20 to 40 to 80, 100 to 200 steps per unit and 160 to 320 nodes change each nonconstant shell integral by <.03% relative to the last result. These checks are numerical. They do not enclose omitted momenta. The extra p=3 run uses x[1−(1−x²)³], distinct from S₂, coded as p=4. The [figure](figure.py) uses the last shell rows and the .29 time-step setting at offsets 121,241 in the independent 3D records.

A local discriminator is available without relying on the pulse cosmology. At x=1+ε cos ϕ the coefficient of cos 2ϕ in F is F″(1) ε²/4 to second order, giving 0, −2ε², −6ε² for linear, S₁ and S₂. This is a mass modulation or two-radial contact prediction conditional on a calibrated drive. There is no known source here that could drive the radial field at a measurable amplitude. A nonlinear drive or readout can mimic the harmonic. A higher polynomial can hide even the contact, as the Z3 witness shows. The nonzero band energy by itself establishes neither irreversible heating nor the first bath time.
