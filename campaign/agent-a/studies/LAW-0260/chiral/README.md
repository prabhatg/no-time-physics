# Extra flavor, vacuum alignment and a cold baryon test

**A cold pole and a small initial force can coexist, at the cost of an independent fit.** A copy with heavier hadrons needs much lighter quarks to preserve that pole. Its entropy can violate the dark matter budget even when all chemical reactions remain efficient. This is an independent physical challenge using the parent pivot and susceptibility inputs. All masses and temperatures below are in GeV unless specified.

[Protocol](plan.md) · [Model](model.md) · [Calculations](test.py) · [Log](test.log) · [B extension](mirror.md) · [Dark calculation](mirror.py) · [Log](mirror.log) · [Lean](Match.lean)

## A common free energy for radial and angular derivatives

Write yΦ(η+|Φ/f|²)=m exp(iθ), m≥0. Use two positive reference masses u=.00216, d=.00467 and one additional light phase with the singlet constraint imposed, following the [chiral mass source](https://arxiv.org/pdf/1511.02867). Use the following interpolation per sector, with θ shifted by that sector's bare angle.

    h=m√(1+m²/μ²),   S=S₀(1+m²/μ²)^(1/9)
    E=−S^(4/3)+S[m²/μ + min_{α,γ}{−u cos α−d cos γ−h cos(θ−α−γ)}].

At small m the light triplet enters as an analytic Cartesian source since h exp(iθ) is proportional to Φ with a regular factor. At large m its phase locks. The residual aligned m²/μ−h=−μm/(√(m²+μ²)+m) tends to −μ/2, so the dominant asymptotic term scales as m^(8/27). The exponent uses one heavy fundamental at fixed ultraviolet coupling, with the three-flavor one-loop β coefficient 9 and jump 2/3, hence Λ∝m^(2/27). See [heavy threshold matching](https://arxiv.org/abs/hep-ph/9708255). The two retained light phases approximate the low-energy sector with other thresholds absorbed. The coefficient of S^(4/3), the interpolation and matching scale μ are choices. A genuinely two-flavor running theory has coefficient 29/3 and would change the powers. This test leaves the third standard threshold implicit even when using a reduced two-flavor gas. It does not supply the UV completion.

For positive masses the quadratic minimizing angles are proportional to the inverse masses. The quartic term can be evaluated on those angles since variations of the stationary quadratic energy cancel at this order. With p=ud/(u+d),

    χ=E″(0)=S/(1/p+1/h),
    −E''''(0)/χ=(u⁻³+d⁻³+h⁻³)/(u⁻¹+d⁻¹+h⁻¹)³.

The cold quartic ratio tends to .35129 here, versus 1 in a matched cosine. This is a conditional discriminator accessible to a lattice calculation of the fourth cumulant. Ordinary QCD already favors the chiral shape, with b₂=−.029(2) or −12b₂=.348±.024 in [Grilli di Cortona et al.](https://arxiv.org/pdf/1511.02867). There is no corresponding measurement of the copy.

At the origin the Hessian of the two light phases is positive. Expanding the minimized energy through second order in Cartesian X,Y for two equal sectors gives

    E_X=−2S₀ yη,    E_Y=0,
    E_XX=2S₀(yη)²[2/μ−2(u+d+4 S₀^(1/3)/3)/(9μ²)],
    E_YY=E_XX−2S₀(yη)²/p.

The final term is relaxation of the two light phases. Calibrate χ(f)=(.0755)⁴ in each sector at f=1511519871, giving a shared small-angle pole of 5.33329 meV. With y=.001 the original η=9.906731731×10⁻¹⁰ fails the 1% slope screen in all four examples. Refit to 1.981346346×10⁻¹⁵ GeV³.

| μ | S₀ in GeV³ | Initial force / target | Refit η × 10⁹ |
|---:|---:|---:|---:|
|.05|.00047876|.479|2.06925|
|.10|.00055849|.558|1.77385|
|.20|.00065149|.651|1.52063|
|.40|.00075998|.760|1.30355|

The two new Hessian terms are below 6×10⁻¹⁰ of bG⁴/M² over the tested η boxes, so the local tilt correction is tiny. This does not establish mode propagation through the transition. If only this subtracted matter vacuum contribution scales as A⁴ with ln A=Y/(√6 M), its residual transverse slope at the origin is about 4.6–7.3 parts per million of the target. The subtraction uses the aligned vacuum at f. Additional vacuum terms and finite counterterms could dominate it.

### The negative axis is different

At θ=π let c=cos(α+γ). Minimizing at fixed c gives −√(u²+d²+2udc)+hc, with positive second derivative. The minimum moves into the interior for p<h<ud/(d−u). There are then two CP-conjugate extrema of equal lowest energy, at opposite sums of light angles. This is the [Dashen mechanism](https://arxiv.org/abs/1306.1245). For μ=.1 it occurs at m≈1.477–4.016 MeV, r≈1.499–2.093 million GeV in the original PeV-triplet trial. The small negative pre-pivot excursion is well inside the analytic region. A later trajectory near the opposite phase would require a kinetic treatment. At the same radii the frictionless radial fall in G⁴[1−(r/f)⁴]² from the plateau gives |d ln m/dt|≈9.48–13.24 GeV, already faster than hadronic response scales. Static branches cannot be counted as produced domains.

For relative bare phase δ and aligned minimum expanded to first order, θ_visible=−χ′δ/(χ+χ′). The 10⁻¹⁰ screen needs |δ|<2×10⁻¹⁰ at equal χ or <1.1×10⁻¹⁰ for χ′/χ=10. The [PSI neutron dipole limit](https://www.psi.ch/en/nedm) is 1.8×10⁻²⁶ e cm. Translating it to an exact angle requires a hadronic response and assumptions about cancellations. Equal susceptibilities do not enforce alignment.

## Can the copy be the dark matter?

Following [B #557](https://github.com/prabhatg/no-time-physics/pull/557), consider an isolated neutral confining sector with two light flavors, gapped hadrons, conserved net baryon number and no surviving photons or leptons. Heat leakage to the common axion is separately testable. The following bounds apply after the last significant entropy exchange. Compare [twin baryogenesis](https://arxiv.org/abs/1604.08211), which adds interactions to prepare the asymmetry.

Assume Λ′/Λ=m_N′/m_N=fπ′/fπ=C=5.4. At leading order S′/S≈C³, so χ′=χ requires p′/p≈C⁻³. Keeping the quark mass ratio fixed gives u′≈13.72 keV, d′≈29.66 keV. The pion relation mπ² fπ²≈(u+d)S gives **mπ′=mπ/C≈25 MeV** and m_N′≈5.067 GeV. Raising every mass by C instead gives χ′/χ≈C⁴. A changed quark ratio frees the pion mass again. These are scale hypotheses with quark, electromagnetic and binding corrections omitted.

After symmetric annihilation, the density ratio is C times the ratio of net comoving baryon numbers. Equal numbers would give 5.4. Equal yields per *own-sector* entropy would give 5.4 s′/s. No asymmetry is generated by the trial interaction from zero net charges. The [Planck cold and baryonic densities](https://arxiv.org/abs/1807.06209) set the target. C=3 with 1.8 times as many dark baryons also matches.

For triplet masses fixed at 6000 in both sectors take μ=.1 and μ′=Cμ. Choose y=6000/[f(1+η)] and match S₀ separately to the cold poles. At C=1 the original η yields .007575 of the target slope. Refit gives η=1.30788×10⁻⁷ and the inherited shell ratio 4(G/(4πf))²/η=.2043. At C=5.4 the original η yields .8713 of target. The required η is 1.13702×10⁻⁹, the shell ratio returns to 23.50, and the copy dominates the force. The reduced carrier mass does not by itself protect the slope.

### A freeze-out independent bound

Take a late, dilute ideal gas of at most 1000 internal states. Neutral states have mass ≥mπ′, baryons and antibaryons have unit absolute charge and mass ≥m_N′. Exclude bound multi-baryon states, matter with large negative binding energy, gravitational entropy and any lighter radiation. For arbitrary positive test temperature T and trial chemical potential ν below the lightest baryon mass, nonnegative relative entropy to the grand canonical ensemble gives

    s′ ≤ (ρ′−ν n_B′)/T + ln Z(T,ν)/V.

This uses no equilibrium assumption about the actual state. Set T=mπ′/112, ν=m_N′−mπ′. For momentum p≥0, l=.01, k=√(1−l²), every excitation obeys E−νB≥D+l p with D=mπ′−(1−k)m_N′. Using −ln(1−x)≤x/(1−x) to dominate both statistics and integrating d³p/(2π)³ gives

    ln Z/V ≤ 1000 (T/l)³ exp(−D/T) / [π²(1−exp(−D/T))].

Use visible entropy s=(2π²/45)3.91 Tγ³, Tγ=2.34865×10⁻¹³ today. The last term divided by s is below 10⁻¹². Let ρ′≤s×.4374643 eV and let F be the minimum fraction of this budget in net baryon rest mass. This bounds s′/s today and at earlier epochs if visible comoving entropy is conserved and the hidden entropy cannot decrease. As a separate conversion, for a relativistic gas with negligible chemical potentials and 37 versus 106.75 degrees of freedom, s′/s=(37/106.75)ξ³ and ρ′/ρ=(37/106.75)ξ⁴ at temperature ratio ξ.

| F | Upper s′/s | Upper thermal ξ | Upper thermal energy ratio |
|---:|---:|---:|---:|
|0|1.960×10⁻⁶|.01782|3.492×10⁻⁸|
|.99|2.918×10⁻⁸|.004383|1.279×10⁻¹⁰|
|1, formal endpoint|9.671×10⁻⁹|.003033|2.934×10⁻¹¹|

The last row leaves no kinetic budget. The near-saturation row is more physical. Even a small thermal branch above these limits **overcloses the isolated gas model**. Efficient number-changing reactions cannot erase the entropy. Lighter species, additional visible entropy, nonthermal preparation with low entropy, a different baryon spectrum or actual decays into the visible sector or axions require a new calculation. The thermal columns presume the stipulated degrees of freedom at a common comparison epoch. The 6 TeV triplets and any extra flavors must be counted if relativistic.

### Structure control

To isolate transport, stipulate an entropy sink and neutral baryons decoupling at T′=mπ′/20, ξ=.4, with no further collisions. This is outside the isolated thermal solution. With visible g_s=10.75 the release scale factor is 5.36×10⁻¹¹ and rms speed .0272. Assuming H≥100√(2.46×10⁻⁵) a⁻² km/s/Mpc through today gives an rms travel bound of 2.09×10⁻⁵ Mpc from integrating v_dec a_dec/(a³H). This passes the .1 Mpc test. The [5.7 keV thermal relic bound](https://arxiv.org/abs/2309.04533) relies on a different spectrum. No matter transfer function or acoustic damping test follows here.

For an illustrative distinguishable s-wave pair at threshold, 4π/(mπ′² m_N′) gives .867 cm²/g, within 15% of our 1 cm²/g test. [Cluster collision analyses](https://arxiv.org/abs/1503.07675) reach sub-unit values in specific models. A 10% increase of the assumed scattering length would exceed our screen. The scattering length, spin channels, velocity dependence and bound states remain unknown.

### Verification

[Lean](Match.lean) checks 19 algebraic steps, including the constrained minimum, susceptibility, residual CP and entropy implications. Z3 checks 10 exclusions and six witnesses. Arb at 160 and 256 bits bounds the endpoint arithmetic. The Gibbs principle, continuum integrals and chiral expansion are analytical inputs. The negative-axis crossings and free fall are numerical. The first η enclosure was too narrow, then widened and rerun. No fit likelihood is assigned. Mass, speed, time and length units are background inputs. Neither a dimensionless density ratio nor entropy per baryon determines an absolute scale. Run `bash chiral/replay.sh` or add `--skip-lean`.
