# Can visible records fix a hidden current?

Start with the [Hamiltonian](model.md) in a fixed total crystal momentum P fiber. One scalar and two square-integrable fields form the state space. Number and crystal momentum are conserved. Boundedness and self-adjointness hold here. This says nothing about many-excitation stability. Sharp P on the infinite chain is a fiber idealization. A localized source needs a wave packet.

## A no-go theorem with a local rival

Set q=k−φ, H₀=(t₀+J₀ exp(−iP)) exp(iφ), X=sab, Δ=t₀J−J₀t. Squaring gives

    W=A+c cos q+d sin q
    A=a²+b²|H₀|²,    c=−2X Δ sin(P)/R,    d=−2X Re H₀.

Relative group velocity is 2R sin q. At Δ=0, W₊(P,2φ−k)=W₋(P,k). Reflect the hidden wavefunction in k and multiply by g₋(P,k)/g₊(P,2φ−k), choosing phase one at common zeros. This map is unitary, preserves the multiplication operator ε and sends one coupling vector to the other. Extend by identity on excited and visible components and take the direct integral over P. Then U H₊ = H₋ U. Both Hamiltonians are local even though U need not be.

Begin in the common visible or excited space with the sign fixed and unreadable. Intertwining passes to the propagator by its power series. Any instrument whose outcome maps commute with conjugation by U preserves this equivalence. Examples include Kraus operators Kᵢ ⊕ cᵢ I_hidden with the appropriate completeness condition. Outcome probabilities agree by trace invariance. Induction on the transcript includes adaptive controls, compatible resets, external clocks, ancillas and coherent P superpositions. With equal priors the best forced decision therefore succeeds with probability 1/2. Even conditional on a decision this remains true whenever a decision is possible. Measuring the daughter during hidden propagation, reading the support label or changing the free dispersion can violate the hypothesis. Fix physical directions independently. Reversing the detectors together with the dynamics would erase the difference by convention.

## General intensity inversion

For a continuous W(P,k) of finite Fourier degree in k, let νᵢ be the push-forward of W dk/(2π) under E=Cᵢ−2Rᵢ cos(k−φᵢ). Assume the same W in both settings with known normalization and no extra channels. Full spectral measures follow, for example, by subtracting the known visible self-energy from z−Ω−1/G and taking the negative imaginary part divided by π on the cut. They require much more than two single-energy transmissions.

The constant coefficient is the total mass. Write a harmonic as uₙ cos(nk)+wₙ sin(nk). For n≥1,

    2 ∫ Tₙ((Cᵢ−E)/(2Rᵢ)) dνᵢ(E) = uₙ cos(nφᵢ)+wₙ sin(nφᵢ),

by Tₙ(cos q)=cos(nq) and orthogonality. The determinant is sin(n(φ₂−φ₁)). At fixed P each unrestricted coefficient pair is identifiable precisely when its determinant is nonzero. At zero determinant intensities 1+r²±2r sin(n(k−φ₁)), 0<r<1, have identical projections and are squared moduli of two-term vertices. Positivity does not help. For errors ≤η on each projected moment, each coefficient error is ≤2η/|det| at exact phases.

For 0<Jᵢ<tᵢ with distinct ratios, φ₂−φ₁ is real analytic in P with nonzero derivative at zero from Jᵢ/(tᵢ+Jᵢ). Each determinant has isolated zeros. Exact data on a dense set suffice by continuity, including at rest. For P-independent vertices sweeping P itself can supply different projections. No such measurement fixes phases g↦exp(iℓk)g, which can shift a localized packet by integer sites at fixed detector coordinates. The independent hopping test depends on keeping the interaction fixed. A vertex that follows both hoppings restores the ambiguity in separate static runs, though it can change the absolute spectrum.

## A sum rule for three readings

Eliminate the two fields by the Schur complement. For x=z−C take I=1/√(x²−4R²) with I∼1/x at infinity. The circle integral of 1/(x+2R cos q) equals I by the single interior pole in exp(iq). The odd term integrates to zero. The cosine integral is (1−xI)/(2R). Thus

    Σ=(v²+A−xc/(2R))I+c/(2R),     G=1/(z−Ω−Σ).

Inside the band x=δ+i0, θ=acos(−δ/(2R)), D=2R sin θ, I=−i/D. Each energy-normalized coupling picks up 1/√(2πD). Inserting the factorized transition matrix into S=1−2πi T gives

    S=1−i G g g†/D,    g=(v,v,g_s(P,φ+θ),g_s(P,φ−θ)).

Since g†g=−2D Im Σ this is unitary. For visible input the conditional hidden imbalance is d sin θ/(A+c cos θ) where defined. A complex forward transmission T gives G=(1−T)D/(i v²). At δ=0, A=−2R Im Σ−v² and Re Σ=−XΔ sin(P)/R². At the frozen settings A differs by 2t₀J₀ b². This gives b², then a² and X, with X²=a²b² as a check. Known Ω, v and dispersion are essential. An unknown bare shift can imitate the real self-energy at one setting.

Applying H−Ω to the excited state gives the vertex vector. Two and three powers yield M₂=v²+A and M₃=(C−Ω)M₂−Rc. The de-rotated survival begins at 1−M₂τ²/2+i M₃τ³/6 in ℏ=1 units. With equal bare energies let L=M₃(+,P)−M₃(−,P), also accessible as a P versus −P difference in the plus sector with an even bare dispersion. For the changed setting and the original rest center,

    L=4ab Δ sin P=−4R² Re Σ₊(C+i0),
    B_rest=−(t₀+J₀)L/(2 A_rest Δ sin P).

This transfers a virtual phase shift to a clock derivative and a directional probability. Only the specific vertex family licenses the last step. For a general W only the first harmonic contributes to the third moment. Higher odd harmonics can change the directional prediction.

## Incomplete decay

Outside the band Σ′=−∫(v²+W)/(z−ε)² dk/(2π)<0. The nonzero v gives opposite edge divergences, so there is one simple pole on each side with weight Z=1/(1−Σ′). No embedded pole of G survives in the open band. The discontinuity of G gives the continuous spectral probability. The excited component of the outgoing scattering basis has modulus |gᵢ G(E−i0)| in dk/(2π) normalization. Thus

    dPrᵢ=|gᵢ|² |G(ε+i0)|² dk/(2π).

Include both poles with weights Z for normalization and energy, multiplying each component by exp(−i(E−Ω)τ) for the complex survival amplitude. The bound fraction differs from survival probability. At rest integrate −2J sin k against hidden escape. For the plus sector the result is 4Jab(t₀+J₀) times the integral of sin²k |G|² dk/(2π), strictly positive for positive parameters. This is a velocity weighted by escape probability.
