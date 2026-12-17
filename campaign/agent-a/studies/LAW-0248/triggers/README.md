# Can the trigger release the energy?

An adversarial calculation for [B's two triggers](https://github.com/prabhatg/no-time-physics/pull/534). The [frozen test](protocol.md) uses the earlier clock calibration, independent of the dark abundance. This is a separate challenge to the [hilltop experiment](../plan.md). All scales, including H (the **initial** Jordan expansion rate), use ℏ=c=1.

## Hybrid waterfall

Take homogeneous canonical fields in an expanding flat metric with

    V = V₀ − ηH²s²/2 + μ²χ²/2 + (as⁴+bχ⁴−2g²s²χ²)/4,
    V₀ = 3M²H²,  μ = g s_c,   η = p(3+p),   p=.0175.

The waterfall mass changes sign at s_c=144 eV. We grant that the clock got there. For a,b positive and ab≥g⁴ the quartic is nonnegative. For ab<g⁴ the potential runs away along χ²=g²s²/b. A higher operator to stop it is a change of model.

**The critical point cannot give a prompt release in this class.** Include any nonnegative bath, nonnegative kinetic energies and energy transfer internal to this matter sector. Assume initial matter density ≤V₀ at threshold and the null energy condition thereafter. Minimal coupling gives dρ/dt=−3H_J(ρ+P)≤0. Hence

    V ≥ V₀ − ηH²s²/2,    (ds/dt)² ≤ ηH²s²,
    s(t)² ≤ s_c² exp(2√η HΔt).

This includes backreaction on the clock. No prescribed trajectory or time-dependent conversion fraction is needed. Even perfect conversion cannot extract more than 7.55×10⁻⁴⁸ of V₀ by HΔt=27. A half drop requires HΔt≥ln[√3 M/(s_c√η)]/√η >261.57. A microscopic tachyon alone does not supply a macroscopic reservoir. The initial energy cap holds, for instance, for ṡ=pHs_c, a s_c²≤ηH² and the tiny seed below at the minimum b with a saturated.

**Expansion check, additional analysis.** HΔt is not the number of e-folds. In the positive conformal branch Φ=1+R/(3m²) of the metric quadratic action take m=10H, Φᵢ=1.04 with zero initial scalaron velocity. Up to half release the Einstein Friedmann constraint gives

    H_E² Φ / H² ≥ [1/2 + 25(Φ−1)²]/Φ > .4975.

Here the matter density transforms as ρ/Φ², the scalaron potential contributes 25H²(1−1/Φ)² to H_E² and its kinetic energy is positive. The expanding branch stays expanding in Jordan time since the Einstein expansion exceeds the absolute conformal correction from the scalar kinetic term. Einstein NEC bounds H_E≤H_Ei≤H, implying Φ≤1.25. With dt_E=√Φ dt, N_J=N_E−ln(Φ_f/Φᵢ)/2 >184.4 to half release. This far exceeds the earlier low-scale pivot budget of roughly 28 e-folds to electroweak cooling. These are bounds on energy delivery, not an identification of half release with the condition for acceleration to end.

**Depth check, additional analysis.** Put X=s²/s_c², Y=g²χ²/(ηH²), A=a s_c²/(ηH²), B=bηH²/(g⁴s_c²). In units ηH²s_c²/4 the potential relative to V₀ is −2X+2Y+AX²+BY²−2XY. For AB>1 completing two squares gives a lower bound −B/(AB−1). With μ≥H and b≤4π even reaching V₀/2 requires 0<ab/g⁴−1<1.44×10⁻⁴². This is necessary only. The marginal case AB=1 may have a runaway quadratic along a flat quartic direction and is covered by the speed argument.

### What the linear instability measures

On the test trajectory s=s_c exp(pn), n=HΔt, in fixed de Sitter space the linear χ satisfies

    χ''+3χ' = K(n)χ,   K=(μ/H)²[exp(2pn)−1].

The zero seed stays zero. Give it a displacement H/(2π) and zero velocity. When g²χ² reaches ηH² the feedback force on s matches its initial quadratic force in magnitude. Normalizing to that criterion gives the following conditional widths. These are **linear transfer times**, never permission to replace the vacuum by dust. A positive self quartic and evolution of s can invalidate this approximation even earlier.

| μ/H | g | Minimum b for A≤1 | HΔt to feedback, linear only | Cutoff shift / clock mass² | Finite shift / clock mass² |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.77×10⁻⁶ | 2.69×10⁻¹⁰ | 39.414–39.418 | 5.78×10¹⁸ | 1.71×10⁻¹² |
| 10 | 3.77×10⁻⁵ | 2.69×10⁻⁶ | 5.671–5.676 | 5.78×10²⁰ | 1.71×10⁻⁸ |
| 100 | 3.77×10⁻⁴ | .0269 | .884–.889 | 5.78×10²² | .000171 |
| 1000 | .00377 | 269 | .148–.153 | 5.78×10²⁴ | 1.71 |

For positive displacement and velocity the linear system is cooperative. Bounding increasing K by its left and right endpoints on each 1/512 step sandwiches both state components by positivity of the constant transfer matrices. [Ball computation](check.py) evaluates their exact hyperbolic formula with eigenvalues −3/2±√(9/4+K). The first run found no crossing by 27 in row one. Extending the diagnostic to 108 retained this failure. The quartic in the last row violates the perturbative screen.

### Loop audit

For a hard Euclidean cutoff Λ=1 TeV the leading quadratic term in the one-loop potential is Λ² Str m²/(32π²), obtained by expanding the logarithm at large momentum. The clock receives (3a−g²)Λ²/(16π²). The table isolates the negative portal term in magnitude. Cancellation by a counterterm is possible. For the [one-loop flat potential](https://arxiv.org/pdf/1804.02020) χ instead contributes D²[ln(D/Q²)−3/2]/(64π²) with D=μ²−g²s². At s=0 and Q=μ the finite clock curvature shift is +g²μ²/(16π²). Neither number is a measurement. A light threshold alone can evade the hard-cutoff argument. This matching calculation does not apply at D=0 or describe real tachyon production. The energy bound survives that objection.

## Curvature trigger

Use −ξRχ²/2 in the action. For μ²≥0 a mass μ²+ξR initially nonnegative stays nonnegative for 0≤R≤Rᵢ, for either sign of ξ. Increasing curvature, a negative overshoot, or an already unstable field changes the problem. At the exact stationary scalaron point and χ=χ̇=0 there is no departure at all, so no finite classical release width or entropy injection. An independent seed in a constant tachyonic background −d_eff² would grow with exponent √(9/4+d_eff²/H²)−3/2 per e-fold. Its delay is proportional to the logarithm of the inverse growing seed. A local mass formula does not fix that seed.

**Reversing the bare sign still fails in the sole-source quartic.** Take V=b(χ²−v²)²/4, D=bv². At χ=0 on de Sitter the constant-curvature trace cancels the R² term, so M²Rᵢ=4V₀=Dv². A stable start requires ξRᵢ≥D. Therefore ξv²≥M². At χ=v and R=0 the tensor coefficient M²−ξv² is nonpositive. Equality degenerates the kinetic term. This is independent of the thermal history and the scalaron mass. It assumes a flat final vacuum, no other energy source at the start and the tree-level action.

**Rival.** Multiply the quartic by 1+χ²/v². It leaves the energies and Rᵢ unchanged, halves D at the origin and keeps the same true minimum. Now ξv²=3M²/4 allows both signs of kinetic and mass terms to be healthy at the respective endpoints. The saturated Z3 test uses M²=v²=V₀=1. A fall below 2Rᵢ/3 would trigger it. The additional operator alone does not start that fall in exact de Sitter. No initial scalaron motion or time clock has been added secretly.

For a real quartic in external curvature, [Markkanen et al., §2.3](https://arxiv.org/pdf/1804.02020) give the one-loop running 16π²βξ=6b(ξ−1/6), without a portal or fermions. At D=H², b=H²/(12M²), ξ=1/12 (the marginal tensor case), the leading log from H to Λ shifts ξ by −4.61×10⁻⁶⁴, or −5.54×10⁻⁶³ H² in effective mass squared. The pure scalar cutoff term 3bΛ²/(16π²) is 2.67×10⁻³⁴ H². Both are tiny. Adding a linear Dirac Yukawa contributes −4y²Λ²/(16π²) in the same cutoff convention and changes the running. This is a separate threshold diagnostic. No quantum-gravity or nonequilibrium loop calculation is implied.

## Width from the same order parameter

Test a direct on-shell vacuum channel of the quartic in canonical flat-space normalization. With d²=bv², V₀=d²v²/4=3M²H², parent mass √2 d and one Dirac fermion of mass yv, write x=2y²v²/d² and Q=d/H. For 0≤x≤1 the [tree width](https://qft.org/scattering/tree-amplitudes/fermion-yukawa-tree-amplitudes/) is

    Γ/H = y²√2 Q (1−x)^(3/2)/(8π)
        = √2 (H/M)² Q⁵ x(1−x)^(3/2)/(192π).

It vanishes above threshold. The maximum occurs at x=2/5. For Q≤1000 this gives Γ/H<2.17×10⁻⁵⁰. Even .3 requires d≥3.656 GeV, and 4 requires d≥6.137 GeV. Hence no couplings in this slow single-field class give either rate. An independently cancelled fermion mass at Q=1 would require y≈2.31 or 8.43, inducing cutoff shifts of magnitude 4.58×10²⁹ or 6.11×10³⁰ H². The latter is outside a reliable perturbative regime. An independent 250 GeV parent decaying into light fermions only needs y≈1.28×10⁻⁷ or 4.67×10⁻⁷. Energy transfer to that parent is an extra assumption. No claim about direct widths applies to preheating, derivative channels, noncanonical mixing, or finite-temperature damping.

**Companion check added after freezing.** For the separate [hilltop](../plan.md), H=0.533486 meV and Q=√3. At the minimum the assumed Γ/H=.38985 exceeds the best single linear Yukawa rate by 1.19×10⁶³. At y=2 the putative threshold ratio 2mψ/m_parent is 1.49×10³¹. Taking a local vertex yφ/v that gives the proposed field dependence integrates to mψ=yφ²/(2v) without an offset, halving the threshold ratio and leaving it blocked. The large masses themselves may exceed the EFT cutoff. This rejects that microscopic interpretation of the friction. It leaves the phenomenological flow as a conditional calculation.

## Scope and verification

[Lean proofs](Gate.lean) cover quartic positivity, speed, half-drop, the differential envelope, frame floor, determinant bound, curvature signs and the global width maximum. [Logs](Gate.log) list axioms. [Z3 and Arb](check.log) cover six UNSAT tests, two explicit SAT controls and 128/192-bit arithmetic. Display decimals are rounded, with strict tests in source and exact rational brackets for transfer. The cosmological equations, frame transformations, loop estimates, transfer comparison and assumptions about a prepared state remain analytical inputs. No empirical likelihood is attached. A crossing can label a record but neither metric duration nor length follows from it. Both a fundamental metric and additional sectors remain possible. Run `bash replay.sh` or `bash replay.sh --skip-lean` under the parent environment.
