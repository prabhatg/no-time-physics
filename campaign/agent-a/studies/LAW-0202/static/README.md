# Static subtraction from the same photon

**Certified coefficients under Gaussian integration.** A static reading measures a definite subtraction including any contact cost. It is useful even if a charged pole is absent. It is not a measurement of a mobile two-particle threshold. [Plan](plan.md) · [Review extension](extension.md) · [Recalculation](work.py) · [Intervals](work.log)

## Fields and units

Write h=ηa for time pitch and a for spatial pitch. On the infinite cubic spatial grid let p²=4Σ sin²(kᵢ/2), w²=4 sin²(k₀/2), X=(p²+w²/η²)/a² with dimensionless k. Test three Gaussian covariances on conserved unit currents, plus D=0. Let q denote e².

1. Maxwell D=q/X with q=1/8.
2. A single inducing line in the spectral integral with D=C+q/X. It matches the next test's q and C.
3. The [LAW-0201 physical-mass vertex](../../LAW-0201/positive/README.md) at L=14603 and N=28, with D=1/[2NXB(X)]. Its form factor enters the Gaussian reservoir. Additional charged probes have ordinary compact link vertices. No microscopic identification of the bath with the probes is presumed.

For the third choice, M=∫ρ du, J=∫ρ du/u, C=2π²/(NM), q=8π²/(NJ). The high integral in evaluate.py is ∫(u−1)ρ du. Positive quadrature gives

    D(X)=C+q/X+∫₄^∞ dβ(s)/(X+s),   b=q+∫dβ=4C∫uρ du/M.

Here 1/D is an increasing sum of X/(X+4u) with positive coefficients. Between successive negative poles of that sum is a simple zero with positive derivative. Its last zero is X=0. Thus D has the displayed positive residues and mass gap. Positive quadrature converges by approximating the finite first moment, taking weak limits of the finite residue measures on the compactified half line. The high-X limit of X(D−C) by dominated convergence gives b and excludes loss at infinity. The lower and upper covariances are C+q/X and C+b/X. The [replayed coefficients](work.log) are q≈.12500066639, C≈1.746582785×10⁻⁹ and b≈1.1949563042. At P=1,2 the unit mean-square source works D(P²)/2 are .06292444 and .01597411. Here P denotes the lattice momentum symbol. For comparison the Maxwell readings are .0625 and .015625. The two mixed readings use X=1/16,1/4. These are inherited predictions without a new fit.

## Static potential

Use the three-dimensional lattice Green function gᵣ(z)=∫ cos(r k₁)/(p²+z) d³k/(2π)³, integer axial separation r. Write g=g₀(0). In the rectangular Wilson exponent per physical duration the static temporal segments select w=0. Spatial end pieces at fixed r do not contribute to that slope. Equivalently use constant conserved density probes. The potential of an opposite unit pair at r≥1 and the half plateau δ are

    2δ = C/a³ + [q g + ∫g₀(a²s)dβ]/a,
    V(r)=2δ − [q gᵣ(0) + ∫gᵣ(a²s)dβ]/a.

One can first take a finite spatial box with a removed zero mode for neutral probes and then the infinite-volume limit. A single static charge here refers to the infinite-volume half plateau. For a straight line with the Coulomb endpoint dressing used in [charge](../charge/README.md), the same slope follows from the frequency approximate identity. For each mass the integrand after the longitudinal projection is dominated by 1/p² up to fixed factors, integrable in three dimensions. Contact boundary terms are independent of duration at fixed cutoff.

**Certified using a known special function identity.** [Guttmann, 2010, section 1.1](https://doi.org/10.1088/1751-8113/43/30/305205) gives the simple cubic return integral 6g=(√3−1)[Γ(1/24)Γ(11/24)]²/(32π³). The [independent spin quadrature](../spin/README.md) checks the normalization. Arb gives .252731009858≤g≤.252731009859. At q=1/8 aδ=.015795688116… for Maxwell, 43.18546 times the LAW-0201 switching floor. At the other comparison q=4π/137 we obtain .011590918014 to rounding. This confirms [B's scale argument](https://github.com/prabhatg/no-time-physics/pull/439), with a small difference in the latter numerical value.

## A second reading that discards all local self-energy

The discrete force is [V(r+1)−V(r)]/a. For a pole the dimensionless difference fᵣ(z)=gᵣ(z)−gᵣ₊₁(z) is the transverse average of exp(−rω)/(1+exp ω), 2 cosh ω=2+y+z with y=4Σ₂ sin²(kᵢ/2). This follows by the one-dimensional recurrence along the axis. It is strictly positive. Therefore fᵣ(a²s)≤exp(−r asinh(a)) fᵣ/₂(0) for even r and s≥4.

For z=0 the transverse density on 0<y<8 is K(1−(1−y/4)²)/(2π²) where K uses the parameter convention. This follows by convolving the two arcsine laws with densities 1/[π√(y(4−y))] and reducing the four-root integral by a fractional linear change of variables. On 0≤ω≤.9, y≤(6/5)ω²≤1 by the cosh series. Bounding the elliptic integrand between 1 and 1/(1−y/4) bounds the density between 1/(4π) and (1+.4ω²)/(4π). Changing variables to ω leaves the factor exp(−rω)(1−exp(−ω)). Its full integral is 1/[r(r+1)]. The missing lower tail costs at most exp(−.9r)/r. The upper correction from .4ω² is ≤2.4/r⁴, plus at most exp(−.9r) in the original transverse average. Thus the massless force tends to q/[4πa²r(r+1)]. A massive part decays exponentially at fixed a.

**Certified.** At r a=16 all three forces agree with that Coulomb expression within 1% at all ten tested pitches, even when C/a³ dominates the plateau. This is a genuine nonlocal electric reading in the Gaussian input. The determinant sea may change it. [Output](work.log) uses 10⁻¹² endpoints for g, static energies, works, ratios and force factors. The five named calibration lines use 10⁻¹⁸. Rows marked static with a model name give k for a=2⁻ᵏ, lower and upper δ, and lower and upper relative force. The vertex plateau is bracketed using q and b.

## Contacts and conservation

On a path vary each link phase once and twice. The derivatives are iJ and −J² times the same phase. Endpoint gradients cancel in the completed current. A plaquette gauge action, a nonlocal Gaussian and an on-shell form factor are different dynamical inputs. The quadratic reservoir fixes a conserved-source experiment and a recoil test. It does not imply a local unitary interaction for all fields. The supersymmetric [source shift](../../LAW-0201/ward/source.md) still requires a photon partner of any massive pole in the corresponding gauged moment map under unbroken symmetry. The chiral probe need not be that operator.
