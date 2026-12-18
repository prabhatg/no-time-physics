# Can a positive continuum make cold dark matter?

**Conditional control.** For production at scale factor 10⁻¹², parent energy E and Eℓ=10⁻⁵, the model can be very cold at recombination. It gives only .007976 times the baryon density when the decay radiation is fixed to our reference budget. Moving production earlier can fit 5.4. The assumed nonlocal scale alone does not select the abundance. The parent order operator fails the positive-spectrum gate elsewhere in this study, so no number here is its particle yield.

[Pre-score design](design.md) · [Additional radiation audit](budget.md) · [Lean](Flow.lean) · [Axioms](Flow.log) · [Arb and solver](checks.py) · [Outputs](checks.log)

## What is assumed

[Saravani and Aslanbeigi](https://arxiv.org/abs/1502.01655) proposed massive continuum modes emitted by ordinary interactions and effectively decoupled thereafter. Use the separate calculation of [Saravani and Afshordi, Eqs. 2.8 and 2.11](https://arxiv.org/pdf/1604.02448#page=5) as a counterfactual positive model. Assume rare two-body decays of parents at rest into a light massless daughter and one continuum quantum. Supply their continuum scale Λ=1/ℓ for this test only. Their leading partial-width ratio to ordinary decays is B=(Eℓ)²/(4π), and x=m/E in (0,1) has density 4x(1−x²). These are production assumptions, including the low-energy normalization of the cut. The supplied E and cosmic scale factor are physical calibrations. They do not follow from the order. No two-continuum channel or backreaction on the decay rate is modeled.

Let N be the number of ordinary decays per present comoving volume in an instantaneous burst at a*, with a=1 today. The number of dark quanta born is NB, so the parents supply NE(1+B) altogether. In units of E each exotic decay has light recoil momentum u=(1−x²)/2 and dark energy 1−u. Exact integration gives mean recoil 1/3, mean dark energy 2/3, mean rest mass 8/15. Momenta cancel event by event. The material heating, dilution, baryogenesis and distribution of decay times remain external. Positivity of a vacuum two-point function alone would not fix an occupied state.

## Coldness and an independent early-energy check

In isotropic collisionless FLRW evolution at a≥a*, let A=a*/a and e=√(x²+A²u²). The dark sector obeys

    ρ = NEB a⁻³ ⟨e⟩,    P = NEB a⁻³ ⟨A²u²/(3e)⟩ .

Differentiating e gives dρ/d ln a=−3(ρ+P). The mass spectrum reaches zero, so a uniform small-velocity approximation would fail. Instead 0≤e−x≤A²u²/(2x). The finite exact moment ⟨u²/x⟩=16/35 then gives

    (ρ−ρrest)/ρrest ≤ (3/7) A²,    P/ρ ≤ (2/7) A² .

Thus w at 1/1091 is below 3.401×10⁻¹⁹ for the frozen early burst. By contrast, production at recombination gives w≥1/16 at birth since e≤1 and ⟨u²⟩=1/8. This falsifies a universal coldness prediction. Small pressure alone is insufficient for structure formation. The full free-streaming history and perturbations still matter.

Use ρb0/ργ0=900 and one post-annihilation neutrino density fν times the photon density, fν=(7/8)(4/11)^(4/3). At dark rest ratio 5.4 the kinetic excess relative to cold matter in these neutrino units is bounded by 900×5.4×a(3/7)A²/fν. At a=10⁻⁸ the bound is 9.18×10⁻¹³. This is an expansion diagnostic. A radiation-like phase with the same final rest density and abrupt switch to dust at a_t would instead contribute 900×5.4×a_t/fν in total equivalent radiation before the switch. The switch at recombination gives 19.61, and <.1 requires a_t<4.673×10⁻⁶ for this idealization. These are imposed screens, without a light-element or CMB likelihood.

## Production controls and a failed energy budget

Write J=NE/ρb0. The predicted rest ratio is R=(8/15)JB. At fixed E and J, d ln R/d ln ℓ=2. Scaling ℓ by r and J by 1/r² leaves R unchanged. At the frozen J=10¹¹ the leading-order outputs are

| Eℓ | R | J fitted to 5.4 |
|---|---:|---:|
| 0 | 0 | impossible |
| .000005 | .106103 | 5.08938×10¹² |
| .000010 | .424413 | 1.27235×10¹² |
| .000020 | 1.69765 | 3.18086×10¹¹ |

**Exploratory stress audit.** Let ordinary decay energy and the light recoil redshift as radiation with fixed degrees of freedom, making all of today's bath. No missing energy sink is allowed. This requires

    J a* (1+B/3) = (1+3.044 fν)/900 .

At the central Eℓ and frozen a*, the initial and fitted J overspend this budget by factors 53.21 and 677.05. Enforcing the budget gives R=.007975736. Keeping Eℓ unchanged and moving a* to 1.476988×10⁻¹⁵ accommodates 5.4 with w at recombination below 7.42×10⁻²⁵. That epoch is a fit under an ideal bath redshift law. Entropy release and changes in thermal species would alter it. The joint information fixes a combination of Eℓ and production epoch.

**Scope.** Lean checks the boost inequalities, integrand identity, pressure implication and scale degeneracy. SymPy integrates the polynomial moments exactly, Z3 checks the reduced signs and rivals, and Arb encloses results conditional on the stated production model. Analytical FLRW propagation and upper bounds are independent of any numerical cut discretization. Run bash replay.sh with the parent environment. The optional --skip-lean omits compilation.
