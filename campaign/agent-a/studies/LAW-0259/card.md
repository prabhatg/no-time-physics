# Can the same microscopic threshold also reheat the universe?

[One-field construction and primordial solver](one/README.md) · [Reheating challenge](exit.md) · [Calculations](ledger.py) · [Results](ledger.log)

## Follow the colored mass into the radiation budget

One candidate is a Cartesian inflaton whose phase has unit color anomaly in each aligned sector. The radial expectation is f=√(M mₚ). The test replaces an explicit linear inflaton slope with the vacuum response to m_Q=y Φ(η+|Φ/f|²). Its phase winds once and the scalar threshold derivative p=(3+η)/(1+η) is nearly three. A single unit-winding linear mass has p=1. This is an observable distinction even at equal cold anomaly strength. The new coefficient η≈9.91×10⁻¹⁰ was fixed by the primordial slope, and is sensitive to shorter distances. The smooth condensate model is an ansatz. A calculation of the crossover through the additional light flavor and the corrections to the radial potential is missing.

Write σ=r−f. For one heavy Dirac fundamental, use the leading [heavy threshold theorem](https://arxiv.org/abs/hep-ph/9708255), α_s p σ GᵃGᵃ/(12π f), evaluated near the vacuum. With eight colors, identical final-state factors and the kinetic coupling σ(∂a_axion)²/f,

    Γ_a=mI³/(32π f²),   Γ_g/Γ_a=4 α_s² p²/(9π²)=z   per sector.
    Γ_visible_extra/Γ_a=c²/2,   B=c²/(2+4z+c²).

The last channel is the parent abelian coupling, written only for the visible sector. At mI=9020 GeV, Γ_a=3.196×10⁻⁹ GeV and z≈.00146–.00406 over α_s=.06–.10, nine times larger than for p=1. These are vacuum estimates. In a plasma hotter than the vacuum decay products they can fail. The extra abelian interaction still needs an electroweak completion.

**A bound independent of the detailed symmetric redistribution.** Let B be the directly visible fraction of all comoving relativistic energy and at most half of the rest ultimately enter the visible sector. This holds for exact symmetric processing with any surviving free fraction. It need not hold in a bath already prepared asymmetrically. With c≤1 in magnitude, B≤1/3. The visible fraction V≤(1+B)/2≤2/3. For invisible radiation redshifting freely after release or receiving positive entropy heating, no extra visible injection and visible degrees 106.75, the [entropy conversion](../LAW-0258/radiation.md) gives

    ΔN_eff ≥ (43/7)(10.75/106.75)^(1/3) (1−V)/V ≥ 1.42896.

[Lean](Phase.lean) proves the share inequality and ratio implication. [Arb](ledger.log) bounds the coefficients. This fails the .3 screen, even before any thermal correction from additional species. In this channel budget |c| above about 2.93 is necessary to clear the floor. At c=5 the floor is .110, which supplies no upper bound. A complete SM mirror with the usual internal temperature ratios instead contributes about [8/7 × (11/4)^(4/3) + 3.044] ξ⁴ = 7.45 ξ⁴, with ξ the final mirror to visible photon temperature ratio. It needs ξ<.4481 for .3. A truly empty duplicate adds zero. A pure confining copy can leave heavy matter, with a different test. Equal vacuum susceptibilities do not determine ξ.

For c=1, the total width over initial H is .0084. An illustrative matter-like interval until H=Γ followed by sudden fully visible radiation shifts the required pivot count by ln(Γ/H_initial)/6≈−.796. Even this artificial visible-only control exceeds the .1 tolerance. The 33.0182 fit used instantaneous release. It is **not** a joint solution of reheating and inflation. Inverse reactions, broad production, the visible share and entropy can all change this conclusion. [Momentum-resolved exchange](rates/README.md) on the earlier low-scale branch gives different radiation at matched initial count, energy and pressure. The earlier two crossings and entropy ratios in [LAW-0258](../LAW-0258/dynamics.md) remain bounded scenarios on that branch. They cannot be transplanted onto the PeV branch.

## Cold matter and the scale problem

In a radiation bath with initially frozen angle, neglect the trace torque as a control. At 3H=m_i take the action density to be m_i f² θ_i²/2 and redshift it with conserved visible entropy. The [usual onset approximation](https://doi.org/10.1103/PhysRevD.105.123517) gives Ω h²≈.12 m₀ m_i f² θ_i²/(2s_i × .4374643 eV). Using the same susceptibility interpolation gives the following estimates. The equally hot calculation doubles radiation in H².

| Copy | Onset GeV | Ω h² per θ_i² | Trace torque scale divided by susceptibility at this putative onset |
|---|---:|---:|---:|
|Absent|2.91|4.33×10⁻⁵|7.47×10⁶|
|Cold|950|1.60×10⁻⁷|9.07×10⁴|
|Equally hot|2.91|8.66×10⁻⁵|7.47×10⁶|

The last column invalidates treating this as ordinary frozen misalignment in the proposed full theory. The cold-copy onset also exceeds the parent fluid peak. At 8 GeV a residual small oscillation about the moving minimum with amplitude δ would give about 2.88 δ² of the cold target if comoving action were conserved thereafter. Its initial action is missing. The parent had unstable high-temperature cases. No string spectrum, wall annihilation history or dark-matter abundance has been derived. No new baryon-number source appears. A zero initial asymmetry remains zero in these reactions.

The axial anomaly can quantize winding. It does not fix the coefficient of a symmetry-invariant kinetic operator. Even matching the two susceptibilities still allows rescaling f² by four, halving the pole and axial couplings while retaining β by altering ε. Only the ratio m²_two/m²_one=2 at the same f and aligned equal χ is fixed here. The equality f²=M mₚ is an independent hypothesis. A CP-invariant vacuum with a pseudoscalar would also forbid the linear scalar readout. No protection of the necessary vacuum subtraction, CP alignment or this ratio has been demonstrated. The numerical proximity of m⁴ and vacuum energy has no evidential weight.

## Accounting

The [parent ledger](../LAW-0258/card.md) counts six continuous inputs G,a,b,C,c,d for the paired-harmonic model with imposed f, β, copy and alignment. L and s are discrete tests here. Freeing the vacuum tilt and two trace coefficients adds three, a constant response adds one more. An arbitrary transport function costs more. On the one-angle condensate branch count G,b,η,y,Σ,c, or six before imposing the three pivot calibrations, with C fixed by the root and no independent linear term. Matching the scalar data fixes a product of parameters. Separate y and Σ are supplied. Free f, β, susceptibility ratio or relative angle each adds one. Hidden contents, temperature history, quantum state and ordinary SM inputs are additional. Crossing times conditional on prepared seeds are not independent observations. The independent tests after the pivot fit include running, the radial mass and color threshold, the cold pole and residue, axial spin and photon responses given current matching, and a conditional radiation bound. No fitted advantage over an established cosmology follows.
