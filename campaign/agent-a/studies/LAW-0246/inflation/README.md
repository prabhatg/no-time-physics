# Can a separate vacuum source leave the scalar near its minimum?

**No for the specified high-density start.** Starting at rest at Φ=1, 1.95 Jordan e-folds of constant vacuum release enough scalar motion to guarantee at least 199 further e-folds of accelerated expansion after conversion to radiation. The vacuum interval itself is decelerating. Agent B's large displacement survives the nonlinear constraint. The apparent plateau depends on when the conversion occurs, and the scalar keeps rolling.

[Design](design.md) · [Frozen hash](freeze.sha256) · [Lean](Inflation.lean) · [Axioms](Inflation.log) · [Arb and Z3](certify.py) · [Certificates](certify.log) · [Evolution](evolve.py) · [Numerical results](evolve.log) · [Stationary comparison](../../LAW-0245/iso/README.md)

## Conditional analytic result with certified bounds

Assume the parent metric action M²∫√−g (R+R²/(6m²))/2 with minimal Jordan coupling for all matter, reduced Planck mass M, four dimensions, signature −+++, flat expanding FLRW, ℏ=c=1 and negligible residual cosmological constant. Set Y=Φ−1=R/(3m²), N=ln(a_J/a_initial), B=(H_J/m)², p=dY/dN, r=ρ/(3M²m²) and F=(ρ−3P)/(3M²m²). Use Jordan matter excluding the scalar. The constraint, curvature definition and trace equation give

    B(1+Y+p) = r + Y²/4
    B_N = Y−4B
    B p_N = F−Y−(B+Y/2)p.

Here dY/d(mt_J)=√B p. Differentiating this relation gives the last equation from the parent damped oscillator. Conservation gives r_N=F−4r. Acceleration means Y>2B. Initially Y=p=0 and B=r=u², with 10⁵≤u≤10²⁶. A constant separate vacuum has F=4u² until D=1.95. Replace it by radiation at equal density with no surface impulse. This is a prescribed stress change. The inflaton microphysics, conversion time and primordial perturbations remain free.

**Vacuum interval.** Bootstrap 0≤Y≤500. At p=0 the trace equation points upwards, so p stays nonnegative. Integrating B_N gives u² exp(−4N)≤B≤u² exp(−4N)+125. With δ=.0001 the constraint then bounds (1+Y)_N+(1+Y) between exp(4N)/(1+δ) and (1+δ)exp(4N). For c equal to those two multiplicative coefficients the respective envelopes are

    Y_c(N) = exp(−N)−1+c [exp(4N)−exp(−N)]/5.

The upper envelope increases from zero and stays below 500, closing the bootstrap. Arb certifies the constants and **10.21<Y(1)<10.22, 487.18<Y(D)<487.29**. Throughout, 2B>500 so there is no Jordan acceleration yet. The limiting large-u law at fixed N has c=1. At D, 0≤p<2500.

**After release.** Put t=N−D in e-folds. At p=−2 the force gives B p_N=F+2B>0 even with arbitrary nonnegative trace. Hence p>−2 and Y>480−2t. Set z=B−Y/4. Then z_N=−4z−p/4≤−4z+1/2. Consequently

    z ≤ (10⁵²+125) exp(−4t)+1/8.

On 31≤t≤230 this gives z<1 and Y>20, sufficient for Y>2B. This part extends to smooth nonnegative-trace continuations wherever they exist, even if conversion is gradual after D. For pure radiation, F=0 implies p_N≤−p while Y≥0 and p≥−2. Thus p≤2500 exp(−t), and r=u² exp(−4t). The bounds keep Y and B finite through t=230 with B bounded below by B(D) exp(−4t), so this radiation solution continues throughout. On the stated 199 e-fold interval, |p|≤2 and r<1. The Einstein-frame kinetic plus radiation energy divided by the scalar potential is

    (B p²/(1+Y)+4r)/Y² < 1/50.

This follows from the canonical q=√(3/2) M ln Φ, dt_E=√Φ dt_J and U=3M²m²Y²/(4Φ²). More than 98% of the Einstein energy sits in U. Radiation alone at Y=p=0 instead has B=r and decelerates. The positive stationary vacuum control gives Y=4u², p=0, B=u² and accelerates.

**Proof boundary.** Lean proves the local transformation and inequalities, stationary check, trace sign and stationary Einstein bound. Z3 checks algebraic implications and controls. Arb certifies the exponential comparisons by real balls. The differential-equation comparison, conformal transformation and continuation argument above are analytic pen-and-paper steps. No solver has verified the physical action, all of cosmology or a full ODE integrator in Lean.

## Numerical challenge to the plateau

The fully nonlinear two-state solver uses Y and ln B and enforces the constraint. Entries below are numerical for u=10²⁶. The last two columns give e-folds since release. Both step ceilings and tolerance settings give mixed differences below 10⁻⁸ over the complete grid in the log.

| Release D | Y(D) | Y(D+31) | H_J/m at D+31 | Acceleration starts | First exit |
|---:|---:|---:|---:|---:|---:|
| 1 | 10.214 | 50.27 | 3.557 | 28.29 | 68.83 |
| 1.55 | 97.720 | 486.94 | 11.037 | 27.18 | 396.52 |
| 1.95 | 487.234 | 2433.73 | 24.668 | 26.38 | 1856.75 |

For large u and fixed t just after release, B still scales approximately as exp(−4N), so (1+Y)_N+(1+Y) tends to exp(4D). The field coasts toward Y≈exp(4D)−1 until curvature backreaction becomes important. This explains how Agent B's approximate 490 and 11m can occur. The exact inputs of that run are unspecified. No strictly frozen positive solution exists at F=0. With u=.01, D=1.95 the numerical values Y(D)=.000379 and Y(D+.5)=−.0000948 illustrate the strong scale dependence. Even this small release can be too large for dark matter, as the [stationary sudden exit](../../LAW-0245/iso/README.md) demonstrates.

## Which inflation sectors evade the conclusion?

* **Analytic within the same action.** Low-scale Jordan slow roll with u≪1, a long nearly stationary stage and a smooth exit avoids the large excursion. At fixed vacuum, linear perturbations about Y=4u² obey δY″+3uδY′+δY=0 in mt_J, so the equilibrium attracts. A sudden exit can still overproduce dark matter. A traceless fluid cannot itself provide ordinary accelerated expansion in the GR limit. Any positive-density source with ρ+3P<0 has ρ−3P>2ρ. Exact decoupling of an inflaton from the universal trace changes the all-matter coupling premise even if visible laboratory strength stays 1/3. A negative-trace stage can break the p barrier, though crossing at p=−2 needs F<−2B for a strictly negative slope. This condition alone supplies no successful solution.
* **Analytic rival with changed high-curvature action.** Maintain minimal Jordan coupling for every species. On R≥0 take f(0)=0 and f_R=1+d(1−exp(−R/R_c))+R/(3m_h²), R_c=3d/(m⁻²−m_h⁻²), d>0 and m_h>m. Then f_RR(0)=1/(3m²), preserving the unscreened weak-vacuum pole and strength 1/3. The derivative of 2f−R f_R is 1+d[1−(1+R/R_c)exp(−R/R_c)], between 1 and 1+d. Thus the stationary vacuum solves 2f−R f_R=12H_GR² uniquely with R≤12H_GR², where H_GR²=ρ/(3M²). Its scalar displacement is bounded by d+4H_GR²/m_h² and its linear mass squared (f_R−R f_RR)/(3 f_RR) is positive. For d=.01 and m_h≥100 H_GR the shift is ≤.0104 even for H_GR≫m. This evades large *stationary* displacement with a new curvature scale and predicts an increased high-curvature pole mass. The rest-start transient, exit, possible screening, negative-R continuation and thermal fit require new work. It is no counterexample to the fixed quadratic theorem.
* **Limits.** A constant vacuum supplied for 1.95 e-folds starting at rest differs from a generic rolling inflaton. Excluding all inflation or ruling out every entropy history would exceed these results. For the pure scalar plateau the inherited small primordial curvature amplitude remains a problem.

## CMB tests and the meaning of H

**Conditional numerical predictions.** For ε_J=−d ln H_J/dN≤.1 and |p|/Φ≤.1 one has Φ=1+2(2−ε_J)B and H_E=H_J(1+p/(2Φ))/√Φ<.54m. At exact stationarity H_E/m=u/√(1+4u²)<.5. The initial decelerating stage fails the slow evolution conditions. For ordinary Einstein vacuum tensors in slow roll at CMB horizon exit, r_tensor≈2(H_E/M)²/(π²A_s). With [Planck normalization](https://arxiv.org/abs/1807.06209) A_s≈2.1×10⁻⁹, this gives ceilings about 1.40×10⁻⁵² and 1.90×10⁻⁵¹ for 5.43 and 20 meV. Search for delensed primordial B-mode power with foreground separation. Sourced tensors, excited states and altered high-curvature gravity require separate interpretations.

**Empirical comparisons.** [BK18](https://arxiv.org/abs/2110.00483) gives r at .05 Mpc⁻¹ below .036 (95%). A [recent joint Planck, ACT, BICEP/Keck and SPT analysis](https://arxiv.org/abs/2612.16093) quotes .033 with varying tensor tilt, a scale gap of 2.36×10⁵⁰ and 1.74×10⁴⁹ respectively. [Combining with interferometer data under an extended spectrum assumption](https://arxiv.org/abs/2208.00188) gives .028, still about 2.0×10⁵⁰ above the first ceiling. These limits use differing spectral priors. They are sensitivity comparisons for nearly scale-invariant spectra. No combined likelihood is claimed. A credible inflationary vacuum signal at accessible r would exclude this slow quadratic branch.

**Conditional isocurvature.** [Shtanov, equations 5.31 and 5.41](https://arxiv.org/pdf/2207.00267#page=15) estimates H_inf≲10⁷ GeV in the near-minimum case and ≲3×10⁶(g_i/100)^(1/8)(eV/m)^(1/4) GeV for an initially displaced field. At g_i=106.75 the latter gives 1.11×10⁷ and 8.04×10⁶ GeV. This assumes a light fluctuating mode with the stated transfer to cold density. A standard canonical spectator has power (H_E/2π)². At stationary vacuum its mass squared is m²/Φ and mass-to-Hubble ratio 1/u. A heavy low-scale mode cannot inherit the light fluctuation prescription unchanged. In the high-scale stationary case H_E is tiny even when H_J is enormous. Neither substitution of H_J for H_E nor unit transfer through the large classical departure is justified. The [earlier independent phase and transfer audit](../../LAW-0245/iso/README.md) still applies under its own conditions.

**Emergence.** Proper duration and Hubble length both use the supplied metric and scales. Polarization and redshift records could test its consequences. A fundamental metric reproducing the same statistics survives.

## Replay

Run `bash replay.sh` with Mathlib 4.19.0 in MATHLIB_ROOT or `bash replay.sh --skip-lean` for Python alone. Reference run uses SciPy 1.17.0, python-flint 0.9.0, Z3 4.15.4 and Lean 4.19.0. Logs compare displayed values, with the numerical convergence requirement frozen separately.
