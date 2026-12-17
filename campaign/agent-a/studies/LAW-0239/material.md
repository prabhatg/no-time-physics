# Cold stress and thermal production

[Numbers](switch.log) · [Replay](switch.py) · [Nuclear inputs and derivation](../LAW-0238/nuclear/README.md) · [Stellar response](star/README.md) · [Coherent production](repairsky/README.md)

## Deuteron and neutron matter

Use the [prior low-transfer prescription](../LAW-0238/nuclear/README.md) and a common Q=1 MeV. The nonrelativistic extra binding from point poles of strength α_j is bounded in magnitude by 2G m_n m_p Q Σα_j/π for a normalized pair. Use m=m_s=20 meV and scalar strength 1/3 on the leaf, absent from the hub. With the [two tensor residues](lab/README.md), the ceilings in MeV are 4.64×10⁻³⁸ for leaf p=.1, 1.00×10⁻⁴³ for hub p=10⁻⁵ and 1.26×10⁻³⁹ for the single scalar repair. No wave function shape is needed for this bound. The point-source projection assumes weak metric perturbations and a vacuum propagator.

For each class of poles write H=2πG Σα_j/m_j². The massive spin-2 direct energy shift is −H E(E+3P). The conformal scalar instead couples to the trace and gives −H(E−3P)². Differentiate at fixed conserved number with dE/d ln n=E+P and c=dP/dE. The scalar pressure shift is

    −H(E−3P)[2(E+P)(1−3c)−(E−3P)].

At n₀=.16 fm⁻³ the two inherited neutron fits give fractional scalar shifts −3.39×10⁻¹⁸ and −1.35×10⁻¹⁸. At 2n₀ the stiffer UIX example changes sign to +1.58×10⁻¹⁹. For the leaf the corresponding spin-2 shifts remain negative, −1.37×10⁻¹⁶ to −6.64×10⁻¹⁷ over all four samples. These results assume slow gravitational variation on each matter cell and no ramp forces. A contact term C₀ n²/2 of either sign changes the pressure by the same amount. Nuclear input, exchange, strong interactions and short-distance matching are independent. No new nuclear spectrum follows.

## Odd pairs from a hot bath

The two-leaf action retains interchange parity for symmetric populations. An even source on the hub cannot create one odd graviton linearly. An odd pair has even parity. A populated single leaf also has single-mode couplings. The repaired action removes the odd species entirely.

To test the size needed for pairs use an explicit **benchmark cross section**, not a derived full spin-2 amplitude. Take two distinct massless Maxwell–Boltzmann bath species with one state each and σ(s)=C²s/(16πM⁴), counting final symmetry and helicities in C. This tests Planck-suppressed transverse scaling. For T≫m the two energies average separately to 3T, and the angular average of (1−cosθ)² is 4/3. Thus ⟨σv⟩=3C²T²/(2πM⁴). With n=T³/π² per species, entropy s_b=2π²gT³/45 and H=√(π²g/90)T²/M, the freeze-in estimate is

    Y = ∫₀^Tmax 2 n²⟨σv⟩/(s_b H T) dT ∝ C²(Tmax/M)³.

Use constant g=10.75 and Tmax=(m²M√p)^(1/3)/100, with the lower integration tail extrapolated through threshold to test the massless approximation. At p=.1 and 10⁻⁵, Tmax=.675 and .145 MeV giving Y/C²=1.36×10⁻⁶⁸ and 1.36×10⁻⁷⁰. Even the illustrative yield .02 would formally require C≈1.21×10³³ and 1.21×10³⁴. Such extrapolation violates the dilute assumptions. The chosen .02 is a benchmark, not the required relic yield. The [inherited equilibrium control](../LAW-0238/placement.md) also gives at most .0163 of the cold density at 20 meV with the specified temperature range, and fast motion at equality. Neither calculation bounds longitudinal production near the strong scale, reheating above it, arbitrary entropy release or a nonthermal state. The actual cubic and quartic amplitude with longitudinal cancellations remains open. The matter bath and expansion are prescribed here.
