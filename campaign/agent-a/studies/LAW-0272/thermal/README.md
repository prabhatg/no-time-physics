# Equal vacuum masses still push the hot field

**In the paired ideal gas the thermal terms add.** At 537 TeV the fully populated trial spectrum gives a positive local radial curvature at the origin equivalent to a mass of 79.78 GeV. The free-energy gain from moving all the way to the origin is too small to overcome the leading radial potential. Neither result establishes that a plasma formed.

[Design](design.md) · [Higgs test](response.md) · [Calculation](gas.py) · [Results](gas.log). Run `bash replay.sh`. Arb encloses the reduced constants and inequalities. The finite-mass integrals and stationary points are numerical.

## Two derivatives of the same spectrum

In GeV units take z=|Φ|²/f², t=H†H, f²=.938272×2.435×10¹⁸ and U=G⁴(1−z²)² with G=1555848.307. Use the [aligned neutral extension](../../LAW-0271/doublet/README.md), m=1100, N=9059.320649, v=246, Yukawa norm y=√(|y₁|²+|y₂|²)=.02549897756, and [colored masses](../../LAW-0267/gauge/README.md). Treat the scalar mass matrix as M†M including its Higgs dependence. This is ideal-gas one-loop thermodynamics at zero chemical potentials. The [thermal integrals of Quirós, Eqs. 172–174 and 198–200](https://arxiv.org/pdf/hep-ph/9901312) follow from the Bose and Fermi partition functions.

For a physical degree of freedom of squared mass x, the thermal free energy is s T ∫d³p/(2π)³ ln(1−s exp(−E/T)), with s=1 for bosons and −1 for fermions, E²=p²+x. Both mass derivatives are positive. Write a=√x/T. Then

    ∂F/∂x = T²/(4π²) ∫[a,∞] √(u²−a²)/(exp u−s) du.

The derivative decreases with x. Its maximum at zero is T²/24 for a real boson or T²/48 for one fermionic degree. A Weyl fermion and its complex scalar therefore give T²/8 together. Vacuum determinant cancellation cannot remove this effect.

**Higgs response.** At the joint origin all masses in the aligned doublet and singlet block vanish. Its squared masses summed once per Weyl field have trace (4m²+N²)z+2y²t, counting the charged pair. The coefficient of t in the additional thermal potential of this block alone is

    Π_H = y²T²/4 = δ(N−m+δ) T²/(2v²).

The second equality uses the exact aligned neutral splitting δ at the cold vacuum. It predicts 4.6874×10⁷ GeV² at 537 TeV, or 5851.8 GeV² at 6 TeV. Keeping the fermions alone gives a third of the result. If the entire block is empty its ideal occupation contribution is zero. Selectively emptying the singlet in a mixing problem has no unique equilibrium prescription. Removing the singlet interaction altogether removes this Yukawa contribution. This curvature is at zero backgrounds, not a cold Higgs mass shift.

**Order-field response.** Set H=0. Each xᵢ=Mᵢ²z and the coefficient of z in the thermal free energy at zero is C T² with C=Σ Mᵢ²(n_f+2n_b)/48. Thus the canonical radial thermal mass squared there is 2CT²/f². The [parent gas](../../LAW-0270/decouple/README.md) motivates three population tests.

| Gas | Populated degrees (fermion, boson) | Local thermal mass at 537 TeV | First barrier radius / f | [F(1)−F(0)] / G⁴ |
|---|---|---:|---:|---:|
| L and N | L (8,8), N (2,2) | 1.656 GeV | .000366 | 5.31×10⁻⁷ |
| Gauge-charged hybrid | L (8,8), 30 TeV (48,0), 100 TeV (36,12) | 58.16 GeV | .012835 | .000627 |
| All, including sterile | L (8,8), N (2,2), 30 TeV (48,48), 100 TeV (36,36) | 79.78 GeV | .017595 | .001153 |

These are fixed-temperature responses. The 537 TeV stress does not satisfy the half-density energy budget with all species occupied. At 6 TeV the full gas gives .891 GeV at the origin, but [F(1)−F(0)]/G⁴ is only 3.71×10⁻⁹. Heavy states can become light close to the origin. Near z=1 their occupation is suppressed. The pressure quadrature agrees to relative 10⁻⁶ in the endpoint change with the separate sum over a² K₂(ja)/j² with alternating signs for fermions. For the derivative integral use p/T=a sinh h to resolve the low-momentum region.

## Global test and local barrier

Assume a common bath with at least 106.75 light degrees, positive energy in all other sectors, and ρ≤G⁴/2. Its temperature satisfies T≤537431.56 GeV even before charging for the massive species. Since ∂F/∂x decreases,

    0 ≤ F(1)−F(0) ≤ C T² ≤ .001243 G⁴.

Here F includes only the field-dependent thermal species above. Since U(0)−U(1)=G⁴, the origin cannot be the global minimum of U+F in this comparison. A necessary temperature for endpoint equality with the full spectrum exceeds 15.24 million GeV. The bound is conditional on the free energy and order potential. A separately supplied homogeneous field at the origin would already exceed the assumed energy budget. The endpoint and local tests diagnose the potential, not accessible initial conditions or nucleation.

For nonempty gas let z₀=C T²/(4G⁴). The derivative of U+F is positive at zero. It decreases up to z=1/√3, as both U′ and F′ decrease there. At z=1.01z₀ it is negative by F′≤C T². At .95z₀ it is positive. Indeed up to 1.01z₀, every a≤a_max=M_max√(1.01C)/(2G²). Relative to the massless integral, the missing area at a_max is bounded absolutely by a_max[1−ln(1−exp(−a_max))] using u−√(u²−a²)≤a and Bose occupation as an upper envelope. Dividing by the smaller massless area π²/12 gives a fractional loss below .027 in the full gas. This brackets the first maximum. At zero occupancy the leading potential instead decreases immediately away from the origin.

The radial truncation ignores the field-independent gas, interactions, screening, the order-field fluctuations themselves and gravity-induced phase dependence. A transverse source would move the stationary point. For scale only, inserting the [cold matching force](../../LAW-0266/matching.md) unchanged gives a linear displacement of about 3.15×10⁻¹⁹ GeV for the full 537 TeV stress. Its actual finite-temperature value is not supplied.

## An escape at fixed occupation

For a separate control prescribe bosons of mass M√z on one shell with physical momentum p, number conserved in a fixed volume and energy density G⁴/2 at z=0. The extra work to reach z=1 is G⁴[√(1+M²/p²)−1]/2. At p/M=1 it costs .2071 G⁴. At p/M=.25 it costs 1.5616 G⁴, reversing the endpoint ordering in the fixed-occupation energy. The two preparations have equal initial particle energy and different counts. They require energy for the initial order field as well. Large occupation, self-interactions and number loss can invalidate such a state. This control identifies which thermal assumption matters. It is not a proposed cosmological history.

Temperature, canonical masses, momentum and the metric phase-space measure are inputs. Occupation records by themselves fix neither elapsed time nor an absolute volume. An equivalent fundamental metric remains admissible.

## Does a field excursion change the electroweak phase?

[Review extension](ew.md) for B #583. Test the homogeneous local Higgs curvature, the coefficient of t. Subtract both endpoint matches of the [LAW-0271 mixed term](../../LAW-0271/portal.md). For the unpaired sector the remainder is −B z ln z with B=y²(m²+N²+mN)/(8π²). It vanishes at the core z=0 and exterior z=1 of a monotone string and peaks at z=1/e in the wall or during descent. Its maximum 282.484 GeV² includes the midpoint value 266.124 GeV² below it. On the larger interval reached by homogeneous oscillations with U≤G⁴, 0≤z≤√2, its minimum is −376.356 GeV². Its addition to a cold input −125²/2 GeV² cannot stabilize H=0. In the matched case the entire displayed vacuum correction cancels. Other finite matches remain independent inputs.

For aligned mixing at z>0 differentiate the two active neutral squared masses at t=0. The shifts per t are −4y²m/(N−m) and 4y²N/(N−m). The unmixed neutral and charged masses have zero derivative. With D the thermal derivative per Weyl species plus its complex partner, the paired curvature shift is

    4y² [N D(N²z) − m D(m²z)]/(N−m).

Use the continuous limit at zero. For fermions alone remove the scalar in D. The absolute value in either case is bounded by y²T²N/[4(N−m)] since 0≤D≤T²/8. The shift can become *negative* when the heavy state decouples first.

Choose the illustrative input −125²/2 + .4 T² and T=138.48518 GeV by placing its zero-background curvature halfway down the peak. This deliberately tuned sensitivity test is independent of any claimed electroweak crossover temperature. The unpaired net curvature (GeV²) is −140.20 at z=0, +141.23 at 1/e and −141.24 at z=1. A local change of sign is possible during descent, during an oscillation spanning those values or in an annulus around a string. With complete partners the thermal correction is smaller than 3.55 GeV² everywhere at that T, leaving H=0 locally unstable throughout. Neither a sign flip nor its absence settles phase conversion. One would need the actual bath, other masses and thermal self-energies, the full free energy and time evolution, or a coupled gradient solution in the string. This local test assumes the fields vary slowly on the relevant response scales.
