# Can stimulation remove the massive population?

**An isolated σ↔aa kinetic model cannot explain both counts inferred from the wave records.** The number of mapped radial quanta falls, and so does the number of mapped angular quanta. The inverse reaction cancels most of the stimulated loss in an isotropic continuum projection. Even changing that projection arbitrarily cannot repair the weighted number identity while retaining these particles and just this reaction.

[Design](design.md) · [Collision calculation](balance.py) · [Fluxes](balance.log) · [Controls](controls.py) · [Arb records and Z3](controls.log) · [Second channel](pair.py) · [Threshold](pair.log). Run bash replay.sh in this directory. Input copies are byte-identical to the [parent spectra](../../LAW-0270/waves/README.md). The count comparison and second-channel calculation extend the initial design after inspecting the collision residuals.

## A calibration that one channel cannot pass

Use the [transport assignment](../../LAW-0270/transport/README.md) including both the radial zero mode and reassignment of the angular zero bin to radial rest energy. This exceeds the conservative radial count used for the parent lower bound. For normalized energy fractions R and A in shells k=p/m, set E=√(1+k²), J=ΣR/E, Y=ΣA/k and W=2J+Y. A forward reaction decreases J by one count unit and increases Y by two. Thus W is invariant at fixed energy. In an expanding box the invariant is the corresponding comoving count a³ρW/m. Redshift over the whole field interval is order 10⁻⁷, far below the percent changes. The [field energy changes](../../LAW-0270/waves/README.md) are also small relative to them. Resetting each slice to the same energy makes this a test of the mapped records.

| Input | J | Y | W | Radial energy fraction |
|---|---:|---:|---:|---:|
| 32³ at 640 | .26697 | 1.28012 | 1.81406 | .38744 |
| 32³ at 1600 | .23812 | 1.23279 | 1.70903 | .39993 |
| 48³ at 640 | .28069 | 1.22702 | 1.78839 | .40882 |
| 48³ at 1600 | .24940 | 1.16835 | 1.66714 | .41486 |
| 48³ at 4800 | .22127 | 1.12622 | 1.56876 | .43961 |

The fine W loss is 6.78% by 1600 and **12.28%** by 4800. The coarse loss by 1600 is 5.79% but that slice exceeds the UV cut. [Arb](controls.log) bounds arithmetic on the stored decimal spectra. The spectra themselves are numerical. Changes of basis, redistribution into a condensate and interaction energy can all affect these apparent counts. This W is distinct from exact O(2) charge. The classical field has many interactions. The result rejects a particular kinetic reduction and leaves open the status of asymptotic particles.

## Bose factors and the inverse integral

Use m=1 units for energies, densities and rates, s=mt. Here f is the symmetry-breaking scale when writing Γ₀=m³/(32πf²). In the collision terms r denotes the radial occupation and u,v the two daughter occupations. The loss kernel is

    r(1+u)(1+v) − (1+r)uv = r(1+u+v) − uv.

At thermal equilibrium 1+n=exp(E/T)n and E=x+y, so the kernel is zero. The displayed split has already cancelled a common cubic term. Interpreting the first term alone as the gross forward event rate would overcount the net response. The two columns called direct and inverse below refer to this reduced split.

For isotropic incoherent on-shell distributions write dRₙ=k²r(k) dk/(2π²), dAₙ=x²u(x) dx/(2π²). Integrate the spontaneous rate Γ₀/E over a uniform daughter energy x between x₋=(E−k)/2 and x₊=(E+k)/2. The second daughter has energy E−x. With C(z)=∫₀ᶻ dAₙ(x)/x² the positive contribution in units Γ₀ to number loss per volume is

    D = ∫ dRₙ/E [1 + 4π² (C(x₊)−C(x₋))/k].

At k=0 the divided difference tends to u(1/2)/(2π²) for continuous occupations. For the negative term use k dk/E=dE, y=E−x and the kinematic cut xy≥1/4 to obtain

    I = 2π² ∫∫ 1[xy≥1/4] dAₙ(x) dAₙ(y) / (x² y²).

The fractional number loss per s is Γ₀(D−I)/nσ in these units. The energy transfer uses E in the integrand of D and x+y in I, divided by the initial energy density instead. Each signed event gives equal and opposite sector energy changes. An angular pair has relative direction cosine 1−1/(2xy), so the same cut guarantees momentum conservation. The rate normalization already accounts for identical daughters. Vacuum direct rates recover the time-dilated width. [Z3](controls.log) checks 6 contradictions and 2 feasible rivals for the reduced algebra. The angle and phase space changes of variable are analytical.

Model each measured angular line as uniform **number** over x(1±b), preserving its energy and particle count. Radial lines enter directly. In the atomic limit the data have neither exact x=.5 nor xy=.25. The code splits every broadening edge and reflected edge .25/x before 4- and 8-point Gauss integration. The largest relative difference for inverse number or energy is below 10⁻¹². Two atomic cases also pass an independent dense pair sum at 10⁻¹¹ relative. This precision pertains only to quadrature. Angular directions, correlations, lattice dispersion and the particle interpretation are major systematics.

| Fine input, b=.05 | Direct /m | Inverse /m | Net number loss /m | Net energy loss /ρm |
|---|---:|---:|---:|---:|
| 640 | .038420 | .034237 | .004183 | .001545 |
| 1600 | .031126 | .031241 | −.000115 | −.000130 |
| 4800 | .031015 | .029884 | .001131 | .000566 |

At 4800 the inferred instantaneous loss is about 2.52×10⁷ Hᵢ, well above .0091 Hᵢ. The sign at 640 and 4800 survives all specified broadening tests. The 1600 sign flips by b=.25. The positive initial estimates would rapidly alter the input distributions. The actual radial energy share rises between the measured slices. The diagnostic challenges the rate ceiling under one alternative interpretation. It supplies neither a sustained rate nor proof of the observed energy transfer. Adding this collision term on top of the same lattice self-interaction would risk double counting.

## A phase rival and a second vertex

An isolated resonant triad with interaction g(b*cd+b c*d*) has d|b|²/ds=2g Im(b*cd) for radial b. The two daughter changes are each the negative. Opposite relative phases at fixed occupations can therefore reverse the initial flow, leaving W unchanged. The sign information discarded by the isotropic kernel matters, even though phase alone within this triad cannot account for the W loss.

Add σσ↔aa as a second candidate process. With F and G signed net event counts for one and two incoming radial particles, in units m/ρ, the drops obey ΔJ=F+2G, ΔY=−2F−2G. Hence G=ΔW/2 and F=ΔJ−ΔW. The fine 640 to 4800 comparison requires **F≈−.16021 and G≈.10981**. Two reactions fit two changes by construction. The count fit supplies no kinetics.

The leading action has the requisite contact and exchange vertices. In Cartesian fields h and π in units f, the potential in units m²f² is [((1+h)²+π²)²−1]²/32. Its derivatives at zero for hhh, hππ and hhππ are 9, 1 and 7 in dimensionless units. Using Mandelstam variables in units m², amplitudes in m²/f² and massless angular partners, tree-level Cartesian and polar expressions are

    −7 − 9/(s−1) − 1/t − 1/u
    −s − 9s/(s−1) − (1−t)²/t − (1−u)²/u.

[SymPy](pair.py) verifies equality using s+t+u=2 and obtains −8 at threshold. The rest-limit cross section times relative velocity for identical final scalars is m²/(π f⁴). Neglecting stimulation, inverse reactions and the actual incoming momenta, the last fine density would give nσ⟨σv⟩/m≈3.95×10⁻¹⁴. A threshold amplitude cannot determine the medium rate. A quantitative test needs pair coherences, a matched treatment of real intermediate states and unequal-time response. No new visible or gravitational channel has been assumed.
