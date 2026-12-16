# Coulombic threshold and competing channels

Agent B's review #451 item 1 is a separate massless-photon branch. It keeps the massive two-mode failure intact. The input is a unit-charge **Dirac** pair with a massless transverse pole and low-energy residue q=4πα, α=1/137.036. These are conditional leading-order results, with neither a measured electron mass nor a microscopic flavor assignment predicted. Time and length enter through a background Hamiltonian and momentum, and conversion uses the supplied units. A fundamental metric remains allowed.

## Threshold calculation

**Analytical derivation with certified algebra.** Reduced mass m/2 gives Coulomb 1S energy −mα²/4, radius 2/(mα) and ψ² at the origin m³α³/(8π). Annihilation at leading order uses Γ=ψ²∫dΦₙ |M|²/(4m² n!) for n photons. Use transverse polarizations and xᵢ=Eᵢ/m at rest. The two- and three-body measures integrated over overall rotations are 1/(8π) and m² dx₁ dx₂/(32π³) on 0<xᵢ<1, Σxᵢ=2. The latter follows by factoring through the recoiling two-body invariant and converting its decay angle into x₂.

Set m=1 inside the spin matrices. Write Aᵢ=σ·εᵢ and Bᵢ=σ·nᵢ with photon direction nᵢ. Each ordered open fermion line between rest spinors uses the top and bottom Dirac blocks, spinor product normalization 2, transverse vertex blocks ±A, and denominators −2x of the first and last emitted photon for three-body decay. For instance the first numerator blocks are (2−x, xB, −xB, x) in row order and the last are (x, −xB, xB, 2−x). Ignoring an overall phase the two-photon line summed over orders is A₂ B₁ A₁−A₁ B₁ A₂. The singlet projection is trace/√2. Summing two transverse polarizations per photon gives 16q². The decay yields two monoenergetic photons at x=1.

For three photons the ordered matrix is (Aₖ Aⱼ Aᵢ + Cₖ Aⱼ Cᵢ)/2, C=σ·(ε×n), using A B=i C. Choose the event normal z and hᵢ=z×nᵢ for each polarization pair. Then C exchanges z and h with a relative minus. The vector part of three Pauli matrices is (a·b)c+(b·c)a−(a·c)b. Sum the six orders coherently, square the vector part with factor 2/3 for the unpolarized triplet, then sum all eight polarizations. The Gram entries are hᵢ·hⱼ=1−2(1−xₖ)/(xᵢ xⱼ). The result including the restored coupling and dimensions is

    Σ|M|² = 64 q³ Y/(3m²)
    Y = Σ_cyclic (1−xᵢ)²/(xⱼ xₖ)²
    dΓ₃/(dx₁ dx₂) = 2 m α⁶ Y/(9π).

For one summand let a=1−x₁. Integration in x₂ from a to 1 gives J(a)=2a(1−a)/(1+a)²−4a² log(a)/(1+a)³. The primitive check in check.py reduces ∫J to −3−4∫₀¹ log(a)/(1+a) da = π²/3−3 by the alternating inverse-square sum. Thus ∫Y=π²−9. This free threshold spectrum neglects bound-state effects in the very soft tail.

**Certified, conditional.** Spin.lean proves threshold inequalities on integer units. Z3 checks real threshold and spin-factor inequalities. SymPy exactly checks polarization identities, phase integrals and the conversion primitive. Arb evaluates rates and independent phase normalizations in rates.log. No claim of a mechanized QED derivation. At the external 510998.95 eV scale, using ħ=6.582119569×10⁻¹⁶ eV s,

| leading prediction | value | width/gap |
|---|---:|---:|
| binding | 6.80284647 eV | |
| Γ₂/m=α⁵/2 | τ=124.494201 ps | 7.77187802×10⁻⁷ |
| Γ₃/m=2(π²−9)α⁶/(9π) | τ=138.673813 ns | 6.97719146×10⁻¹⁰ |

These are tree-level partial widths. Percent-level comparison with data requires radiative and bound-state corrections. Running cannot be folded in by replacing every coupling with one Planck-scale value.

## A charged-threshold test

**Certified conditional alternatives.** At the inherited diluted mass 2.81239693613×10⁻²⁴ unreduced Planck units, all the equal-mass free pair thresholds are closed since M<2m. With the approximate external conversion 4.185×10⁻²³ for the electron this is a 34.34 keV particle. Its unmixed partial lifetimes become 1852.54 ps and 2063.54 ns. With three exactly degenerate lepton species and flavor-symmetric interactions even this simple lifetime interpretation needs care. Shared photon final states give a width matrix proportional to the all-ones matrix in the three neutral diagonal flavors. Its bright eigenvalue is three times the diagonal entry and two traceless combinations have zero width into these photons at this order. Flavor splitting and other interactions can change this.

Conversely an external electron above these light thresholds permits one virtual photon from the triplet. The rest spatial current is 2m times a Pauli matrix, hence its averaged triplet square is 8m² δᵢⱼ/3. The summed spatial final Dirac trace is 8m²(δᵢⱼ−v² nᵢ nⱼ). With a photon denominator 4m² and two-body phase space v/(8π), the new partial width is

    Γ_pair/m = W α⁵ v (1+k/2)/6,   k=(m_light/m)²,   v=√(1−k).

Here W sums open multiplicity times charge squared. For the singlet, one photon can internally convert, with y the virtual mass squared divided by 4m². The two photon orders give a form factor 1/(1−y) from the intermediate fermion denominator. The transverse antisymmetric tensor contributes (1−y)² to the square and phase space another (1−y). Including both conversions, the integrated extra fraction is

    Γ(γ f f̄)/Γ₂ = 2Wα/(3π) ∫ₖ¹ (1−y)(1+k/(2y)) √(1−k/y) dy/y.

The vector trace above fixes the virtual-photon pair factor. rates.py evaluates its primitive at v, checked by differentiation. Free Dirac alternatives give

| open content | W | Γ_pair/Γ₃ | Γ(γ f f̄)/Γ₂ |
|---|---:|---:|---:|
| one light unit charge | 1 | 371.296 | 0.6390% |
| two if one inherited mass replaced | 2 | 742.593 | 1.2780% |
| all three light leptons | 3 | 1113.889 | 1.9170% |
| three plus free colored species | 8 | 2970.371 | 5.1121% |

Even a single lighter unit Dirac species fails the triplet 1% transfer gate. Color confinement invalidates counting free quarks unless the continuum is explicitly free. The assumed spectral weights alone do not specify physical asymptotic particles or their spin. The W=2 replacement also changes the original induction problem and is only a sensitivity test. These are separate positive channels, with virtual corrections and alternate decays omitted. No total-width prediction for an unspecified completion follows.
