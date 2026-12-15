# Physical review · A positive transfer with a nonlocal generator

**Certified for the specified reductions.** The bare wire contributes electric inertia and no transverse magnetic stiffness. With an independently supplied Maxwell field, the quadratic backreaction splits one mode from its first shell by under one part in ten million. A neutral mass impulse violates strict signal delay at fixed pitch. The model can have a lower bound and still fail this locality test.

I received the proposed canonical Hamiltonian, previous axial dispersion and prior instability. I used no fitted moving levels or parent calculation of this determinant. [Primary design](plan.md), [additional mode test](photon-plan.md), [locality extension](local-plan.md), [Lean](Transfer.lean), [Z3 checks](controls.py), [direct derivative intervals](sea.log), [independent half-angle jets and poles](photon.log). Use `bash replay.sh`. The two additional designs follow the first run and precede their own evaluations.

## Physical reduction and scope of proof

Assume continuous Hamiltonian time, pitch a=2π/W, L periodic sites, one complex species of unit rest mass, and a real axial link phase entering the unitary shift T. Use real canonical pairs for the two components with φ=(q₁+iq₂)/√2. Write p for a dimensionless angle. The matter Hamiltonian in temporal gauge has kinetic energy Σ|Π|² and potential φ†Kφ, with K=w(T)² and

    w(p) = acosh[3(2+cosh a)/(2+cos p) − 2]/a .

Assume positive field energy and the Gauss constraint. Work before solving for the longitudinal field, or keep its full positive electrostatic square in a reduced representation. Do not add that square twice. Use the complete K, including all derivatives in the phases. Link rephasing by a lattice gradient conjugates T and K by the diagonal site rotation. Consequently the joint gauge transformation commutes with H. Differentiating this identity identifies the divergence of the full phase derivative with the local matter torque. The electric field takes the opposite torque under Hamilton's equations. Prescribing the link as an external drive instead supplies work and removes this closed balance.

**Analytical reduction, proved occupation bound.** For each link configuration all eigenphases have w≥1 from 2+cos p≤3. The complex oscillator spectrum at fixed links is Σ wᵢ(1+nᵢ⁺+nᵢ⁻). Hence H ≥ L as a quadratic form also after integrating over dynamical links and restricting to Gauss states. This uses a fixed subtraction convention with both zero-point halves retained. It rules out the negative quadratic runaway of the linearized bosonic extension. It gives no uniform bound on a dressed excitation after arbitrary mass counterterms. Lean checks the finite occupation inequality on common positive energy ticks. The spectral reduction is analytical. For the positive self-adjoint form realization, the time-reflected Euclidean kernel of the transfer has quadratic form ‖Σ exp(−tᵢH)ψᵢ‖² at tᵢ≥0. The same Gram argument works for the subtracted ground-state transfer when a ground state exists. Lean checks its two-mode real minor. This says nothing about reflection positivity of a different discrete gauged face action. Spatial locality does not follow from the Gram test.

## Static vacuum and the dynamical pair term

For fixed links the product around the wire is exp(iΦ). Conjugate all phases into a uniform Φ/L. The oscillator vacuum energy is

    E(Φ) = Σᵢ w(2πi/L + Φ/L) .

This is the zero-temperature matter determinant energy in a prescribed field. A constant subtraction at Φ=0 leaves its response unchanged. It is neither a loop-corrected ground energy of dynamical photons nor a cosmological prediction. Every static axial perturbation of zero mean is a pure gauge on this single ring. No dependence on the transverse extension of the field is available to this determinant.

Take a real axial link pattern of unit mean square, index q=0 or 1. Let D be the expected second derivative per site in the free vacuum. For an ordered particle-antiparticle transition define R=2|J|²/s where s is its pair energy and J its creation matrix element. With the average over incoming indices denoted by brackets, the response at Euclidean frequency ν is

    Π(ν) = a [ D − ⟨ R s²/(s²+ν²) ⟩ ] .

This divides out e² and converts the link phase to eaA per physical length. The sign and factor two follow from the two time orders of exp(−s|τ|). The seagull D is instantaneous. In phase units, primes indicating angular differentiation,

    q=0    s=2w,   R=w′²/w,   D=⟨w″+R⟩ .
    q=1    x=wᵢ, y=wᵢ₊₁, s=x+y, h=2 sin(π/L),
           R=(y²−x²)²/(2h²xy s),
           D=⟨(wᵢ₊₁² + wᵢ₋₁² − 2wᵢ²)/(2h²wᵢ)⟩ .

For q=1 write the imposed phase as a site gradient with Fourier amplitudes of magnitude 1/(√2 h). Differentiate the conjugation twice. The contact is the vacuum expectation of −[X,[X,K]] for this site phase X. Pair creation in the first derivative brings the factor 1/(2√xy) on top of the commutator. Combining the two orientations gives the displayed R. Reindex D to combine both ends of each edge. The numerator of the difference vanishes by the [Lean cancellation](Transfer.lean), also checked over the reals in Z3. Thus Π(0)=0 at q=1. At q=0 the remainder is a L E″(0), a holonomy response. Omitting the contact alone gives a negative response of order unity in link units. Omitting the pair alone gives a positive one.

**Certified.** The electric slope Z=∂Π/∂(ν²) at zero equals a⟨R/s²⟩>0. Both the q=1 and uniform slopes are positive in every run. At ν=1 the uniform increment is between .02054 and .02316. For static Aₓ with any transverse wave number and fixed value on the wire the energy is identical. The coefficient of transverse wave number squared is therefore exactly zero. No positive field renormalization recovers a .99 to 1.01 transverse speed from those two coefficients alone. This is a dimensional obstruction on a wire. A material field sampling closed loops in transverse directions evades it. An independently supplied bulk Maxwell term also evades it.

## Backreaction with the supplied Maxwell field

**Certified for the quadratic effective action.** At zero axial index the full temporal charge is conserved and annihilates the vacuum. Restrict to Aₓ polarization. Use the LAW-0197 transverse Fourier oscillators with unit kinetic terms, removing the zero mode. For indices k=(j,l) their squared frequencies are Ωₖ²=ωⱼ²+ωₗ² with ω the massless dispersion obtained by replacing 2+cosh a by 3 above. All modes have equal amplitude at a wire placed at the transverse origin. With full complex Fourier multiplicities the conserved reality condition is equivalent to a real sine and cosine basis with its usual weights.

At real frequency squared X below pair production, put B(X)=Π(i√X) at q=0 and α=e²/(aL)² with e²=1/8. The quadratic kernel is diag(Ωₖ²−X)+α B(X)11†. Its nontrivial secular equation below the first shell is

    1 + α B(X) Σₖ 1/(Ωₖ²−X) = 0 .

The four lowest modes have three independent combinations zero at the wire. They remain exactly at Ω₁. The fourth mixes with every higher shell. With α=0 all four are degenerate. Below Ω₁² the sum is positive increasing. B starts positive and decreases strictly. A root requires B<0, where the secular function decreases strictly. Arb encloses opposite signs around the unique root. The no-contact static secular factors remain positive (.936 to .967), so this particular small-oscillation test does **not** reveal an instability despite its failed gauge cancellation.

| W,L | E(π)−E(0) | E″(0) | Z at q=0 | 10⁸(1−√X/Ω₁) |
|---|---:|---:|---:|---:|
|8,384|9.6214×10⁻¹³³|4.8107×10⁻¹³³|.0228331|6.269 to 6.283|
|8,512|1.8222×10⁻¹⁷⁶|9.1109×10⁻¹⁷⁷|.0228331|3.526 to 3.534|
|8,768|7.1175×10⁻²⁶⁴|3.5587×10⁻²⁶⁴|.0228331|1.567 to 1.571|
|16,768|9.6303×10⁻¹³³|4.8152×10⁻¹³³|.0254729|6.994 to 7.009|

The first three numeric columns are rounded. [Direct intervals](sea.log) use 1536-bit arithmetic. [Independent evaluator](photon.py) changes variables to sinh²(aw/2)=3[sinh²(a/2)+sin²(p/2)]/[3−2 sin²(p/2)], differentiates by truncated series, then sums all transverse modes with reflected multiplicities. This is a small shift of a **supplied** photon. Nonlinear photon fluctuations, repeated matter species, neutral pole mixing and boundaries outside this periodic model have no certified error bound here.

## Can a neutral disturbance arrive strictly inside a unit-speed cone only?

**Certified failure in the free vacuum.** Use a local perturbation +λδ(t) O₀ with O=φ†φ and observe O_d at positive time t. For a free complex scalar, Wick contraction gives the retarded derivative −i⟨[O_d(t),O₀]⟩=4 Re G Im G with

    G = Σᵢ cos(2πid/L) exp(−iwᵢt)/(2Lwᵢ) .

It vanishes at t=0 or off site with dispersion constant, the latter by the exact sum over roots of unity. At t=a/2 and d=8, separation is sixteen times the available light travel distance. The derivative is nevertheless between 6.957 and 6.958 times 10⁻¹¹ at W=8 in every box and between 5.611 and 5.612 times 10⁻¹⁰ at W=16. The one-pitch control is negative in all cases. The second evaluator expands the commutator into the full two-particle sine sum. Refinement here changes the physical separation of the eight-pitch probe. No inference about a continuum causal violation is justified.

**Certified conditional extension to nonzero coupling.** At flat links the eighth matrix element of K exceeds .0000546 in each box. A nearest-neighbor potential would have zero there. To test strict delay on *all* physical states, allow initially correlated gauge-invariant packets. In temporal gauge the pulse at j leaves q unchanged and shifts πⱼ by −λqⱼ, preserving local charge. At i≠j both q̈ᵢ=−(Kq)ᵢ and the instantaneous link velocities stay fixed. In the third derivative the term −(Kπ)ᵢ changes by λKᵢⱼqⱼ, while −(K̇q)ᵢ stays fixed. Therefore the first changing derivative of Oᵢ is

    Δ Oᵢ''' = λ qᵢ · (Kᵢⱼ qⱼ) ,

where a complex entry acts as a two-component rotation and scaling. The same difference follows on the smooth quantum domain by conjugating momenta with the pulse. Symmetrization leaves the new coordinate-only term unchanged. [Z3](controls.log) checks the jet polynomial with arbitrary gauge velocities, the aligned witness, and a vanishing rival for orthogonal initial vectors.

Take flat links and nonzero aligned endpoint vectors. The resulting positive contraction persists on an open neighborhood, is invariant under local gauge changes and so remains positive after gauge projection of a nonnegative packet supported there. This argument uses the compact gauge group description, or a gauge-fixed physical packet on the quotient, and finite-energy smooth initial data admitting the stated derivatives. If exact delay held for every such state this derivative would vanish. The witness requires preparation resources, an impulsive local source and an independent distant readout. It does not demonstrate a detectable interacting-vacuum signal. For an approximate cone one must bound leakage at fixed physical separation and detector resolution. A genuine finite-range spatial difference would remove this particular third-derivative witness, while longer paths could still violate a strict delay in continuous time.

**Emergence and unresolved test.** The transfer uses an imposed time coordinate and lattice distance. Neither is recovered from counts in this module. A fundamental metric with the same records is allowed. The strongest challenge is to obtain the photon stiffness and approximately causal neutral propagation from dynamical charged matter sampling transverse as well as axial paths, while preserving a localized moving pair at the measured charge.

## Supplement · Does the free tail survive a fixed-distance refinement?

[New protocol after detecting the tail](limit-plan.md) · [Arb results](limit.log)

**Certified samples.** Keep physical separation 2π, elapsed time π/8, circumference 96π and unit mass. For W=8,16,32,64 the absolute free response is respectively below 7×10⁻¹¹, 6.35×10⁻¹⁶, 3.12×10⁻²⁵ and 3.61×10⁻⁴³. Every enclosure excludes zero. The sign reverses after the first pitch. A strict finite-grid failure need not be a macroscopic signal.

**Analytic bound with certified constants.** Let M=3(2+cosh a), C(z)=M/(2+cos z)−2. In the strip |Im z|≤1 the denominator has real part >.45 and |C|<25 for W≥8. Whenever C is real the denominator is real and positive, at most 2+cosh 1, hence C>−1. Thus the squared principal acosh is analytic there, with the removable square-root singularity at 1 removed by squaring. For u+iv=acosh C, sinh²u≤|C|² gives |u|<4 and |v|≤π. Consequently |aw|<6. The function f(z)=sin(tw(z))/w(z) is entire in w² and bounded in this strip by t exp(6t/a) by integrating cosine. Shifting the Fourier contour in the decaying direction bounds coefficient n by t exp(6t/a−|n|). The finite average at index d=W includes every alias d+kL. Their geometric tails sum to at most 2 exp(−W)/(1−exp(−L)) before multiplying by t exp(6t/a). Since |Re G|≤1/2 and Im G uses half that average, this gives

    |4 Re G Im G| ≤ 2t exp(−5W/8)/(1−exp(−L)) .

This establishes suppression for this ray using an analytical contour argument. Arb checks the constants and finite cases, not the integral theorem.

**Exploratory analytical extension, with Z3-certified slope inequality.** For x=cos p the squared physical group velocity is

    M²(1−x²) / [(2+x)² ((M−2(2+x))²−(2+x)²)] .

Z3 excludes a ratio ≥1 for M≥9 outside the removable massless origin. At M=9 the cleared remainder reduces after scaling to (1−x)³. On the real line the signed massless angular frequency can be continued through zero using

    2 asinh[√3 sin(p/2)/√(3−2 sin²(p/2))] .

Its derivative has magnitude ≤1, so on a sufficiently thin fixed strip |Im z|≤s its imaginary part has magnitude at most (1+ε)s by continuity on a compact period. The magnitude of the imaginary part of acosh C is continuous across the sign change on (−1,1). It therefore converges uniformly to this massless magnitude as a→0 on that strip. At fixed small s the bound becomes (1+2ε)s for sufficiently fine pitch. For shortest physical separation D>t choose ε with D>(1+2ε)t. Repeating the alias estimate with this s gives exponential suppression in 1/a at fixed D,t. This reasoning uses the free scalar dispersion and neutral pulse only. The analytic continuation and convergence steps have not been machine formalized.
