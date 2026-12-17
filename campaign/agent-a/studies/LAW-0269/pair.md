# A radial null state still emits through the gauge anomaly

[Prepared states](coherence/README.md) · [Finite acceptance](polar/README.md) · [Angular quadrature](sky.py) · [Checks](sky.log) · [Lean](Selection.lean)

## One collision, two projections

The angular derivative term (1+σ/f)²(∂a)²/2 generates both σ→aa and resonant recapture. In the rest frame with identical massless daughters, the vertex gives Γ₀=m³/(32π f²)=.0056401 H₀. Recapture of opposite pairs at p=m/2 tests their **sum of complex amplitudes**. Take three perpendicular axes and pair weights u=(1,ω,ω²), where ω is a primitive cube root of unity. For the [multinomial family](coherence/README.md), annihilating a pair on axis i gives the same normalized residual state times n√(Zₙ₋₁/Zₙ)uᵢ. Clearing factorials leaves the lowering identity checked componentwise in Lean. The phase sum vanishes, so the entire resonant Hermitian interaction annihilates the incoming state with zero radial occupation. The aligned state has the identical joint count distribution and the same isotropic one-particle stress. It undergoes substantial conversion. The many-body argument is analytical. Lean checks the lowering algebra, not a Hilbert-space construction.

Does gauge conversion also vanish? Select outgoing back-to-back transverse vectors, thus total momentum zero. Non-opposite incident pairs access other momentum sectors. In the local two-anomaly-vertex approximation use the [checked amplitudes](../LAW-0268/visible/README.md) in units d²E², for a fixed allowed color or for photons. With P the transverse projector for outgoing direction n, and eᵢ the normalized projection onto its plane of incident axis i, the matrix is

    Mᵢ = 2 eᵢ eᵢᵀ − 3 P = Qᵢ − 2P,       tr Qᵢ=0.

Each norm squared is 10. Every common scalar s-channel shift bP drops out of the null combination, including a complex radial line shape. The quadrupole survives. On a body diagonal the projected axes are separated by 120°. The outgoing pair has definite opposite helicities with sign selected by conjugating the input. The centre-ray selection follows from threefold rotation for any symmetry-preserving amplitude with nonzero output. The rate, unlike the selection rule, can be changed or cancelled by other tensor operators. In the fundamental discrete shell the exact diagonal is unavailable. Use a continuum output, finite bandwidth, or a near-diagonal higher shell. [Independent aperture tests](polar/README.md) give .99206 selected fraction in a 10° cone in the pure tree model. This assumes a prepared input and appropriate polarization analysis.

## Integrated conversion identity

For i≠j let z be the remaining component of n. The squared cosine of the projected angle is nᵢ²nⱼ²/(z²+nᵢ²nⱼ²). At fixed |z| its azimuthal mean is 1−2|z|/(1+z²). This follows by writing nᵢ²nⱼ²=(1−z²)² sin²(2φ)/4 and averaging the reciprocal denominator by tangent substitution. The remaining spherical average is 1−ln 2. Collinear points are measure zero. Thus the Gram matrix of the maps Mᵢ has diagonal 10 and off-diagonal 10−4 ln 2. With equal solid-angle weight,

    ⟨‖Σ uᵢ Mᵢ‖²⟩ = 4 ln 2 Σ |uᵢ|² + (10−4 ln 2) |Σ uᵢ|².

Every nonzero vector in the radial kernel is therefore bright in this restricted gauge channel. The dark, aligned and dephased intensities for three unit inputs are 8.31777, 73.36447 and 30. In particular the null state retains **27.73%** of the incoherent reference. This last ratio survives a common change of normalization, but the denominator here assumes pure exchange. The ratio to an incoherent reference with an additional scalar amplitude changes. Lean checks the Gram reduction and positivity. Arb checks the elementary constants. Independent spherical quadrature projects all three axes at each direction and checks the result. The projection integrals are analytical.

## Scope

This is a rate **ratio** for an exclusive momentum channel, not a macroscopic heating fraction. The coherent prepared state does not follow from a measured angular energy density. Joint occupation measurement before the collision would erase the needed phase. The scalar dark state need not survive dephasing, other momenta, charged thresholds or a perturbed dispersion relation. The gauge helicity at vanishing abundance supplies no practical cosmic detector. The useful implication is that tracing out phase correlations can miss two different transfer laws even with identical input counts.
