# A circular analyzer for the three-axis state

**The center ray selects (−,+), conditional on emission.** A 10° cone gives 99.206% in the ideal local photon model. A 20° cone fails the 99% criterion. In a periodic cube the exact center ray at the required energy is absent. Even perfect knowledge of the incident axis counts, radial null and unpolarized angular distribution does not identify the circular outcome.

[Protocol](protocol.md) · [Independent evaluator](aperture.py) · [Outputs](aperture.log). Run `./replay.sh` with the parent requirements. The parent supplied the target and the previous [linear polarization result](../../LAW-0268/visible/README.md). The evaluator builds separate three-vector currents. The integer shell and mixed-state tests extend the protocol after identifying apparatus and identifiability problems. No detector was operated.

## Center ray and conventions

Take one normalized incoming pair, in a coherent superposition of opposite momenta along j = x, y, z with coefficients c = (1,ω,ω²)/√3. Each energy is E = m/2, m = 9059.32 GeV. Use the physical transverse ket ε_h(n) = (X + i h Y)/√2, Y = n × X, so i n × ε_h = h ε_h. The second detector at −n uses X and −Y. Amplitudes use conjugate outgoing polarizations. The detector on the positive diagonal is first.

The rotation x → y → z advances the azimuth by 120° and acts on c by ω². At n₀ = (1,1,1)/√3 it acts on an outgoing two-photon ket by exp[−2πi(h₁−h₂)/3]. Only (−,+) matches. Thus the selection, including radial darkness for a scalar at rest, follows from cyclic symmetry whenever no other degree of freedom changes its rotation eigenvalue. It survives more general invariant interactions if there is any two-photon signal. The amplitude could vanish. Off-axis yields and absolute rates require dynamical assumptions. The selected pair has **opposite helicities** and spin projections adding along one common axis. There is no net excess of one helicity counting both photons.

For a separate check use −d a F F̃/4 and only photon exchange at tree level. Set outgoing unit vector n, incoming axis p and transverse bra vectors u,v. The temporal vertex current in units E² is (u × n)·p, its spatial part is proportional to u × (p−n). At the second vertex the temporal factor has the same sign and the spatial factor reverses. Contracting with the propagator, the dimensionless amplitude in units d² E² up to overall sign is

    −Σ_{r=p,−p} [((u × n)·r)((v × n)·r) + (u × (r−n))·(v × (r−n))] / |r−n|² .

For incident azimuth φ the entries in order (−,+), (+,−), (+,+), (−,−) are exp(2iφ), exp(−2iφ), −2, −2. On the diagonal choose X along projected x, giving φ = 0, 2π/3, 4π/3. Summing amplitudes with c gives intensity (3,0,0,0). Conjugating c reverses the output. Equal phases give (0,0,12,12). A single incoming axis gives (1,1,4,4). This assumes all branches have common total four-momentum and a common residual apparatus state. Additional particles, unresolved recoil or energy labels can reveal the branch.

## An exact adversary

For equal number probabilities 1/3 and radial darkness the entire one-pair density matrix is determined **up to one real number**. Positivity and zero overlap with the uniform state imply zero row sums. Multiply the density by six. The diagonals are 2 and the cyclic entries xy, yz, zx must all be −1 + i u with |u| ≤ √3. Z3 checks the row constraints and principal-minor exclusion over the reals. Sufficiency follows by writing this family as the convex mixture of c and c* projectors, with c weight (1 − u/√3)/2. Both endpoints and the midpoint are realizable.

For the stated tree amplitude the currents for all real linear analyzer settings are real. Conjugating the initial coefficients complex-conjugates each such amplitude. **Every linear-polarization pair probability and every angle-resolved intensity therefore agrees throughout this family.** The signed circular polarization of one oriented arm distinguishes the endpoints. Measuring just that the two helicities differ leaves the ambiguity intact. This degeneracy could fail with other absorptive phases.

For a different rival, replacing a fraction 1−λ with an incoherent axis mixture leaves the number records intact but lifts the radial null. At the center the target coincidence fraction becomes (1+2λ)/(10−7λ). Even λ = .99 gives .97068. Exceeding .99 requires λ > 890/893. Gaussian frequency detuning or arrival offsets require an actual packet overlap model. Orthogonal unrecorded energy tags set the interference to zero regardless of the nominal detector energy bin.

## Finite angular resolution

Integrate intensity over the first arm's cone and its exactly antipodal partner. A rotationally symmetric aperture measures a ratio of integrated intensities. Gauss–Legendre quadrature in cos θ and periodic trapezoidal azimuthal sums at 12 × 48 and 24 × 96 agree to 10⁻⁸ absolute in the mean intensities. This numerical comparison provides no rigorous quadrature bound.

| Half-angle | P(−,+ given accepted photon pair) | 99% criterion | Cone cross section in fb at cold d |
|---:|---:|---|---:|
| 1° | .999924 | Pass | 9.85 × 10⁻³⁷ |
| 5° | .998076 | Pass | 2.46 × 10⁻³⁵ |
| 10° | .992058 | Pass | 9.76 × 10⁻³⁵ |
| 20° | .964467 | Fail | 3.80 × 10⁻³⁴ |
| 30° | .907351 | Fail | 8.21 × 10⁻³⁴ |

The cubic box imposes another constraint. With input axis index J and diagonal output (l,l,l), energy matching requires J² = 3l², impossible away from zero by irrationality of √3. At J = 1 only axial directions exist on shell and the collinear exchange limit needs separate regulation. Enumerating 1 ≤ J ≤ 100, the first positive-octant match within 5° is J = 11 with (6,6,7), 4.257° and fraction .997641 on this ray. At J = 41 the ray (23,24,24) gives 1.141° and .999793. The continuum aperture requires open space, controlled outcoupling or a sufficiently populated set of modes. Enlarging the box at fixed energy changes the interaction normalization. Near-resonance in a finite time gate also requires specifying that gate.

## From a coincidence to a rate

Assume identical counterpropagating packet overlap and incident flux for each branch, equal efficiencies and a dilute free-space scattering description. Put s = 4E² and I = Σ|Σ c_j A_j|², summing over helicities. With one photon directed into a selected cone and the second automatically opposite,

    dσ_pair/dΩ = d⁴ s I / (1024 π²).

The two permutations of the disjoint detector arms cancel the usual 1/2 for identical photons. Use 1/2 when integrating the full sphere. A single incident axis yields σ = 5 d⁴ s/(256π), one eighth the color result with the same d. There is no extra factor for identical incoming particles in a specified opposite-mode pair. A photon count over both arms is twice the event count.

The table uses [the cold stress](../../LAW-0267/photon/README.md) d = 5.74 × 10⁻¹³ GeV⁻¹ and [PDG conversion](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-phys-constants.pdf) 1 GeV⁻² ≈ 3.89379 × 10¹¹ fb. The all-sky single-axis value is 2.16 × 10⁻³² fb. An alternative local coefficient (8/3)α/(2πf) at α = 1/128 and f² = .938272 × 2.435 × 10¹⁸ GeV² gives 4.60 × 10⁻³⁰ fb. Neither benchmark supplies the actual TeV amplitude. The charged L mass 1.1 TeV lies below the pair energy, so charged loops, form factors, weak exchange and open channels require matching. A plasma adds further propagation and damping. The thermal visible fraction cannot be inferred from this measurement.

In a dilute exposure, expected detected coincidences are L_eff σ_pair η₁η₂ with supplied effective integrated luminosity and independent efficiencies. At 10° the cold benchmark requires roughly 1.02 × 10³⁴ fb⁻¹ per expected ideal coincidence. For one prepared packet with tiny probability P of pair emission into the cone the two-arm, one-arm and no-click probabilities are Pη₁η₂, P[η₁(1−η₂)+η₂(1−η₁)] and 1−P(η₁+η₂−η₁η₂). These ignore backgrounds. A symmetric sign error r in the first arm changes the target single-arm frequency F to r+(1−2r)F. For r = .01 and F = .992058 it falls to .982217. The [NA59 crystal experiment](https://arxiv.org/abs/hep-ex/0306041) provides a multi-GeV polarization-conversion precedent. It supplies no efficiency or signed circular calibration at 4.53 TeV. Such calibration and background subtraction remain open.

The directional analyzer requires a handed spatial frame, aperture and momentum standard. Time requires phase-stable arrivals, an exposure and coincidence gate. No duration or length in laboratory units emerges from these pair counts. A fundamental metric with identical records remains allowed.
