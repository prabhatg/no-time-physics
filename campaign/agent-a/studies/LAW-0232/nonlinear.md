# An exact trace relation and where linear universality breaks

[Parent action](../LAW-0230/gravity.md) · [Frozen tests](plan.md) · [Correction](amend.md) · [Exact witness](witness.log) · [Scan](evolve.log) · [Center](compact.md) · [Lean](Bridge.lean)

## One action

Use the three metrics of LAW-0230, with kinetic fractions p=.0086543123993 on each leaf and r=1−2p at the hub. M²=1/(8πG), s=13.1779289617 μ². Write g for a leaf, f for the hub and S=√(g⁻¹f) with positive eigenvalues in the examples. The link term in the action is −M²ps√−g (tr S−3−det S). Each matter system couples to one metric only. The Einstein equations in mixed indices are

    G(g)+s[(tr S−3)I−S] = T(g)/(pM²)
    G(f)+(ps/r) Σ[S/det S−I] = T(f)/(rM²).

This is a specific [multimetric construction](https://arxiv.org/abs/1709.05128). [Trigravity cosmology](https://arxiv.org/abs/1604.04285) provides context for the lapse branch. We analyze a specified action. We make no claim of priority for these geometrical methods or of stability on all backgrounds.

Taking traces gives a useful exact sum. Put Vᵢ=√−gᵢ, and πᵢ=p,r,p. The sum over i includes the hub, while the sum over links uses each leaf volume.

    Σ Vᵢ(πᵢ Rᵢ + tr Tᵢ/M²) = 4ps Σ_links Vᵢ(tr Sᵢ−3−det Sᵢ).

The right side starts at quadratic order in S−I. This identity probes the interaction potential. No single observer has direct access to all three volume forms. Another important relation holds at a regular static center and on the homogeneous branch. Put a,b equal to the time and common space eigenvalues of S, and D_f equal to the hub Ricci contraction with its unit comoving timelike vector. Then

    R_g = b² R_f − 2b(a−b)D_f.

The two derivations are given below and in [the compact study](compact.md). This is restricted to those settings. In particular, the result does not justify substituting cosmological density into a static screening law.

## Expanding solution

Use spatially flat metrics on the same homogeneous slices. The hub proper time is the integration parameter, with hub scale B, H=d ln B/dt, and leaf scales B yᵢ and positive lapses Nᵢ. A prime means derivative in ln B. Separate fluid conservation and the time component of the link Bianchi equation give Nᵢ=yᵢ+yᵢ′ on the dynamical branch with H nonzero. Thus Hᵢ=H/yᵢ and Sᵢ has eigenvalues 1/Nᵢ and 1/yᵢ three times. Assume no hub matter. Each leaf fluid has P=(n/3−1)ρ and ρ/(M²s)=eᵢ yᵢ⁻ⁿ with eᵢ proportional to B⁻ⁿ. At B=1, E=Σeᵢ is a reference amount. The local measured densities differ from eᵢ. Let x=3H²/s. The independent time equations are

    x = (p/r) Σ(yᵢ³−1),
    x = eᵢ yᵢ^(2−n)/p + 3yᵢ − 3yᵢ².

**Correction.** I copied a factor of three into the first hub equation in the frozen design. In the hub time component S⁰₀/det S is just y³. The first independent trace check failed before any row scored. [witness.py](witness.py) reruns and rejects the original coefficient. The corrected calculation retains all target cases.

Implicit differentiation gives x′, yᵢ′ and the lapses. From R=6(2H²+dH/dτ) the curvatures satisfy

    R_f/s = 4x+x′,     D_f/s = −x−x′/2,
    Rᵢ/s = (4x+x′+2x yᵢ′/yᵢ)/(yᵢ Nᵢ).

Eliminating x′ gives the center relation above, checked by Lean. Independently the leaf trace is (4−n)eᵢ yᵢ⁻ⁿ/p + 3(1/Nᵢ+3/yᵢ−4), and the hub trace is (p/r)Σ(yᵢ³+3Nᵢyᵢ²−4), in units of s. Both traces and the time equations check every independent homogeneous component. The [72-digit evaluator](evolve.py) accepts 68 of 72 cases with residuals below 10⁻³⁰ and positive lapses. It deliberately skips four high-vacuum cases outside the small-deformation search, without claiming nonexistence. A separate equal-vacuum root has y≈158.76 and x≈70483.9. No controlled quantum regime is attached to that root.

## Exact counterexample

Set n=4, y_L=1 and y_R=1003/1000. Choose x from the hub constraint and eᵢ=p yᵢ²(x+3yᵢ²−3yᵢ). All inputs are rational, both densities positive and both stress traces zero. The differentiated constraints are nonsingular with positive lapse. [Fraction arithmetic](witness.py) checks the constraints, traces and signs without rounding. Smooth local continuation follows by the implicit function theorem. Quoted decimals are for readability.

| Quantity | Left | Right |
|---|---:|---:|
| Reference radiation amount eᵢ | 6.880068×10⁻⁷ | 7.928406×10⁻⁵ |
| Lapse | .99999938 | .99110673 |
| Rᵢ/s | +1.8670811×10⁻⁶ | −1.8273616×10⁻⁸ |

In single-metric Einstein gravity with only classical radiation and zero cosmological constant, the trace equation would give zero. Here the interaction carries trace. A single nonzero observation could instead reflect an unmodeled trace component, curvature coupling or quantum anomaly. Comparing signs across leaves would require access to both sectors.

## What one observer could measure

Use the dimensionless local ratio Cᵢ=Rᵢ/(3Hᵢ²). In this geometry 3Hᵢ²=Rᵢ/2+Ricᵢ(u,u). A local measurement of expansion or both Ricci contractions suffices in principle. No clock comparison across leaves is required. The reading needs nonzero expansion and a comoving frame.

Write e_R=f_H E and e_L=(1−f_H)E. To first order yᵢ=1+dᵢ+O(E²), dᵢ=(eᵢ/p−E)/3. Substituting back gives x=E+(2−n)Σeᵢdᵢ+O(E³). Differentiate at fixed fraction to obtain

    C_L = 4−n + n(2−n) f_H (1−2f_H) E/(3p) + O(E²).

The expansion holds at fixed p for E/p small. The right observer interchanges the fractions. [The coefficient checks](witness.log) agree at E=10⁻⁸. At E=.0001 and f_H=.84375 the local values are

| Fluid | C_L | C_R |
|---|---:|---:|
| Vacuum | 4 | 4 |
| Dust | 1.0065693 | .9987504 |
| Radiation | .01741296 | −.00330228 |

The asymmetric radiation and dust splits in dimensional R/s exceed the 10⁻¹⁰ test. Equal loading gives zero split by symmetry, even though the two equal traces can both differ from the Einstein value. Vacuum curvature depends on normalization but Cᵢ=4 on a constant-ratio expanding solution. The apparent 5.4 ratio in the scan is a chosen ratio of reference quantities. It is not a measured abundance.

At fixed E, fractions .1 and .4 have the same leading correction. Even a full local expansion H_L can be assigned an effective Einstein fluid with w_eff=(1−C_L)/3 for flat evolving slices. Thus the dimensionless ratio alone does not identify the sectors. A sharper test would track the evolution of C_L together with independently calibrated radiation temperature, pressure, matter growth and lensing on a stable background. Nonlinear perturbation stability, past completion and structure formation have not been established.
